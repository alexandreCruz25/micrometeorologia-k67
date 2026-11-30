import sys
from pathlib import Path
import numpy as np
import pandas as pd

# Permite importar src.config ao rodar direto da raiz ou da pasta scripts/
sys.path.append(str(Path(__file__).resolve().parents[1]))
from src import config


def classificar_periodo(hora: int) -> str:
    if hora in config.DAY_HOURS:
        return "Diurno"
    if hora in config.NIGHT_HOURS:
        return "Noturno"
    return "Transicao"


def main():
    config.DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
    config.OUTPUT_TABLES.mkdir(parents=True, exist_ok=True)

    print("1. Lendo arquivo bruto (AMF_BR-Sa1_BASE_HH_6-5.csv)...")
    df = pd.read_csv(
        config.RAW_OBS_FILE,
        comment="#",
        na_values=-9999,
        usecols=config.COLS_SELECTED,
    )

    # 2. Padronização temporal e integridade
    df["Datetime"] = pd.to_datetime(df["TIMESTAMP_END"].astype(str), format="%Y%m%d%H%M")
    df = df.sort_values("Datetime").reset_index(drop=True)

    n_dup = df["Datetime"].duplicated().sum()
    if n_dup > 0:
        print(f"Aviso: removendo {n_dup} registros duplicados.")
        df = df.drop_duplicates(subset="Datetime", keep="first")

    # 3. Recorte do período comum (2002-2003)
    mask_periodo = (df["Datetime"] >= config.START_DATE) & (df["Datetime"] <= config.END_DATE)
    df = df.loc[mask_periodo].copy()
    df = df.set_index("Datetime")

    # Verifica continuidade da grade de 30 min
    passo = df.index.to_series().diff().value_counts()
    print(f"   Período recortado: {df.index.min()} até {df.index.max()} ({len(df)} registros)")
    print(f"   Passo temporal predominante: {passo.index[0]} ({passo.iloc[0]} intervalos)")

    # Colunas temporais auxiliares
    df["Year"] = df.index.year
    df["Month"] = df.index.month
    df["Hour"] = df.index.hour
    df["Periodo"] = df["Hour"].map(classificar_periodo)

    # 4. Controle de qualidade físico (QA/QC)
    print("\n2. Aplicando controles de qualidade (QA/QC)...")
    for col in config.COLS_WS:
        n_neg = (df[col] < 0).sum()
        n_zero = (df[col] == 0).sum()
        if n_neg > 0:
            print(f"   {col}: {n_neg} valor(es) negativo(s) convertido(s) para NaN.")
            df.loc[df[col] < 0, col] = np.nan
        if n_zero > 0:
            print(f"   {col}: {n_zero} valor(es) igual(is) a 0 (mantidos para análise de stall no Ex. 2).")

    n_ustar_neg = (df["USTAR"] < 0).sum()
    if n_ustar_neg > 0:
        print(f"   USTAR: {n_ustar_neg} valor(es) negativo(s) convertido(s) para NaN.")
        df.loc[df["USTAR"] < 0, "USTAR"] = np.nan

    # 5. Padronização de unidades (PA em Pa para cálculo de densidade no Ex. 6)
    df["PA_Pa"] = df["PA"] * 1000.0

    # 6. Tabela de resumo QA/QC (estatísticas e % válido em 2002-2003)
    vars_analise = config.COLS_FLUX + config.COLS_AUX + ["PA_Pa"] + config.COLS_WS + config.COLS_TA
    resumo = df[vars_analise].describe(percentiles=[0.01, 0.5, 0.99]).T
    resumo["valid_%"] = (df[vars_analise].notna().mean() * 100).round(2)
    resumo["null_count"] = df[vars_analise].isna().sum()
    resumo = resumo[["valid_%", "count", "null_count", "min", "1%", "50%", "mean", "99%", "max"]].round(3)
    resumo.to_csv(config.OUTPUT_TABLES / "qaqc_resumo_limpeza.csv")

    # 7. Exportação da base limpa
    df.to_parquet(config.CLEAN_PARQUET)
    df.to_csv(config.CLEAN_CSV)
    print(f"\n3. Base limpa salva em:\n   - {config.CLEAN_PARQUET}\n   - {config.CLEAN_CSV}")

    # 8. Filtro do Measurement Height apenas para BR-Sa1
    mh = pd.read_csv(config.RAW_MH_FILE)
    mh_sa1 = mh[mh["Site_ID"] == "BR-Sa1"].copy()
    mh_sa1.to_csv(config.MH_SA1_CSV, index=False)
    print(f"4. Metadados filtrados de Measurement Height salvos em:\n   - {config.MH_SA1_CSV}")
    print("\nLimpeza concluída com sucesso!")


if __name__ == "__main__":
    main()
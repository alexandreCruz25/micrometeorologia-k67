from pathlib import Path

# Diretórios do projeto
ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT_DIR / "data" / "raw"
DATA_PROCESSED = ROOT_DIR / "data" / "processed"
OUTPUT_FIGURES = ROOT_DIR / "outputs" / "figures"
OUTPUT_TABLES = ROOT_DIR / "outputs" / "tables"

# Arquivos brutos
RAW_OBS_FILE = DATA_RAW / "AMF_BR-Sa1_BASE_HH_6-5.csv"
RAW_MH_FILE = DATA_RAW / "BASE_MeasurementHeight_20260908.csv"
RAW_BADM_FILE = DATA_RAW / "AMF_BR-Sa1_BIF_20260527.xlsx"

# Arquivos processados
CLEAN_PARQUET = DATA_PROCESSED / "k67_2002_2003_clean.parquet"
CLEAN_CSV = DATA_PROCESSED / "k67_2002_2003_clean.csv"
MH_SA1_CSV = DATA_PROCESSED / "k67_measurement_height.csv"

# Período comum selecionado (Etapa 2)
START_DATE = "2002-01-01 00:00:00"
END_DATE = "2003-12-31 23:30:00"

# Janelas de horário local (UTC -4)
DAY_HOURS = list(range(8, 18))          # 08h às 17h
NIGHT_HOURS = [19, 20, 21, 22, 23, 0, 1, 2, 3, 4, 5]  # 19h às 05h

# Colunas de interesse na base bruta
COLS_FLUX = ["H", "LE", "FC", "USTAR"]
COLS_AUX = ["PA", "NETRAD", "PPFD_IN"]
COLS_WS = ["WS_1_1_1", "WS_1_2_1", "WS_1_3_1", "WS_1_4_1", "WS_1_5_1"]
COLS_TA = [
    "TA_1_1_1", "TA_1_2_2", "TA_1_2_3", "TA_1_3_1",
    "TA_1_4_1", "TA_1_5_1", "TA_1_6_1", "TA_1_7_1", "TA_1_8_1"
]
COLS_SELECTED = ["TIMESTAMP_START", "TIMESTAMP_END"] + COLS_FLUX + COLS_AUX + COLS_WS + COLS_TA

# Alturas dos sensores (m) — centralizado para fácil ajuste se necessário
WS_HEIGHTS = {
    "WS_1_1_1": 62.24,  # Anemômetro de copo (topo)
    "WS_1_2_1": 57.60,  # Anemômetro sônico CSAT-3 (confirmado no Measurement Height)
    "WS_1_3_1": 53.05,  # Anemômetro de copo
    "WS_1_4_1": 39.00,  # Anemômetro de copo (topo do dossel)
    "WS_1_5_1": 28.00,  # Anemômetro de copo (interior do dossel)
}

TA_HEIGHTS = {
    "TA_1_1_1": 62.24,  # Sensor superior (calibração suspeita - Ex. 5)
    "TA_1_2_3": 57.60,  # Nível do sônico (pareado com RH_1_2_3)
    "TA_1_2_2": 53.05,
    "TA_1_3_1": 39.00,
    "TA_1_4_1": 28.00,
    "TA_1_5_1": 18.00,
    "TA_1_6_1": 10.00,
    "TA_1_7_1": 3.00,
    "TA_1_8_1": 0.60,
}

# Constantes físicas (SI)
G = 9.81          # Aceleração da gravidade (m s^-2)
CP = 1005.0       # Calor específico do ar seco a pressão constante (J kg^-1 K^-1)
R_DRY = 287.05    # Constante dos gases para o ar seco (J kg^-1 K^-1)
GAMMA_D = 0.0098  # Taxa adiabática seca (K m^-1)

# Rótulos em português para gráficos e tabelas
LABELS_PT = {
    "H": "Fluxo de calor sensível (H) [W m⁻²]",
    "LE": "Fluxo de calor latente (LE) [W m⁻²]",
    "FC": "Fluxo de CO₂ (FC) [µmol m⁻² s⁻¹]",
    "USTAR": "Velocidade de fricção (u*) [m s⁻¹]",
    "PA": "Pressão atmosférica (PA) [kPa]",
    "PA_Pa": "Pressão atmosférica (PA) [Pa]",
    "NETRAD": "Saldo de radiação (Rn) [W m⁻²]",
    "PPFD_IN": "Radiação fotossinteticamente ativa (PPFD) [µmol m⁻² s⁻¹]",
    "WS_1_1_1": "Vento a 62,2 m (Copo) [m s⁻¹]",
    "WS_1_2_1": "Vento a 57,6 m (Sônico CSAT-3) [m s⁻¹]",
    "WS_1_3_1": "Vento a 53,1 m (Copo) [m s⁻¹]",
    "WS_1_4_1": "Vento a 39,0 m (Copo) [m s⁻¹]",
    "WS_1_5_1": "Vento a 28,0 m (Copo) [m s⁻¹]",
    "TA_1_1_1": "Temperatura do ar a 62,2 m [°C]",
    "TA_1_2_3": "Temperatura do ar a 57,6 m [°C]",
    "TA_1_2_2": "Temperatura do ar a 53,1 m [°C]",
    "TA_1_3_1": "Temperatura do ar a 39,0 m [°C]",
    "TA_1_4_1": "Temperatura do ar a 28,0 m [°C]",
    "TA_1_5_1": "Temperatura do ar a 18,0 m [°C]",
    "TA_1_6_1": "Temperatura do ar a 10,0 m [°C]",
    "TA_1_7_1": "Temperatura do ar a 3,0 m [°C]",
    "TA_1_8_1": "Temperatura do ar a 0,6 m [°C]",
}
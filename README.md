# Análise da Turbulência e Estabilidade Atmosférica na Amazônia (Torre K67 / BR-Sa1)

Atividade prática da disciplina de **Micrometeorologia** — Programa de Pós-Graduação em Clima e Ambiente (PPG-CLIAMB / UEA-INPA).

## Objetivo
Investigar fluxos turbulentos ($H$, $LE$, $FC$), perfis verticais de vento e temperatura, termos do balanço de Energia Cinética Turbulenta ($B$, $P_s$, $\varepsilon$) e estabilidade atmosférica ($Ri_B$) na floresta primária da FLONA Tapajós (Santarém/PA), utilizando observações meia-horárias da torre K67 (`BR-Sa1`) no período comum de **2002–2003** (`UTC -4`).

## Fonte e Citação dos Dados
* **Sítio:** BR-Sa1 (Santarem-Km67-Primary Forest) — Rede LBA / AmeriFlux
* **Produto:** AmeriFlux BASE (Versão 6-5)
* **Citação oficial dos dados:** Natalia Restrepo-Coupe, Scott Saleska (2025), *AmeriFlux BASE BR-Sa1 Santarem-Km67-Primary Forest*, Ver. 6-5, AmeriFlux AMP, (Dataset). https://doi.org/10.17190/AMF/1245994
* **Referência das alturas de instrumentação:** Tóta, J., D. R. Fitzjarrald, R. M. Staebler, R. K. Sakai, O. M. M. Moraes, O. C. Acevedo, S. C. Wofsy, and A. Manzi (2008), *Amazon rain forest subcanopy flow and the carbon budget: Santarém LBA-ECO site*, J. Geophys. Res., 113, G00B02, doi:10.1029/2007JG000597.

---

## Estrutura do Repositório

```text
micrometeorologia-k67/
├── data/
│   ├── raw/                  # Dados brutos originais do AmeriFlux (ignorados no Git)
│   └── processed/            # Base limpa 2002–2003 (.parquet e .csv) e metadados de altura
├── notebooks/                # Jupyter Notebooks comentados passo a passo (guia didático)
├── scripts/                  # Scripts Python executáveis das etapas de limpeza e análise
├── src/                      # Módulos compartilhados (config.py com caminhos, alturas e constantes)
└── outputs/
    ├── figures/              # Gráficos finais em alta resolução
    └── tables/               # Tabelas de resumo, inventário e resultados numéricos
```

---

## Dicionário de Dados e Tabelas Geradas

Após a execução da etapa de limpeza (`scripts/01_limpeza_dados.py`), o projeto gera três tabelas principais para facilitar a reprodutibilidade e a auditoria das análises.

### 1. Base Principal Limpa (`data/processed/k67_2002_2003_clean.csv` e `.parquet`)

Série temporal limpa que alimenta todos os cálculos e gráficos dos exercícios. Possui **35.040 linhas** (2 anos completos em intervalos contínuos de 30 minutos no horário local `UTC -4`) e **29 colunas** no CSV (`Datetime` + 28 colunas de dados). Todos os códigos de falha originais (`-9999`) e valores fisicamente impossíveis (`WS < 0` e `USTAR < 0`) foram convertidos para `NaN` (ausente).

#### A) Colunas Temporais e Auxiliares
| Coluna | Descrição |
| :--- | :--- |
| `Datetime` | Data e hora padronizadas (`AAAA-MM-DD HH:MM:SS`), alinhadas a `TIMESTAMP_END`. |
| `TIMESTAMP_START` / `TIMESTAMP_END` | Carimbos originais do AmeriFlux (`AAAAMMDDHHMM`) indicando início e fim de cada bloco de 30 min. |
| `Year`, `Month`, `Hour` | Ano (`2002`–`2003`), mês (`1`–`12`) e hora inteira (`0`–`23`) extraídos de `Datetime`. |
| `Periodo` | Classificação do período do dia: **`Diurno`** (08h–17h), **`Noturno`** (19h–05h) ou **`Transicao`** (06h, 07h e 18h). |

#### B) Variáveis Físicas (22 colunas)
> **Nota sobre a nomenclatura AmeriFlux:** os sufixos `_H_V_R` indicam posição **Horizontal**, **Vertical** (quanto maior o número, mais próximo do solo) e **Replicação** do sensor na torre.

**Fluxos Turbulentos e Auxiliares (*Eddy Covariance* a 57,8 m / 57,6 m no AmeriFlux MH e radiação/pressão)**
| Variável | Unidade | Significado Físico |
| :--- | :---: | :--- |
| `H` | $\text{W m}^{-2}$ | Fluxo de calor sensível (positivo: superfície aquece o ar; negativo: ar cede calor à superfície). |
| `LE` | $\text{W m}^{-2}$ | Fluxo de calor latente (energia associada à evapotranspiração da floresta). |
| `FC` | $\mu\text{mol m}^{-2}\text{ s}^{-1}$ | Fluxo turbulento de $\text{CO}_2$ (negativo: absorção/fotossíntese; positivo: emissão/respiração). |
| `USTAR` | $\text{m s}^{-1}$ | Velocidade de fricção ($u_*$); mede a intensidade da turbulência mecânica gerada pelo atrito com o dossel. |
| `PA` / `PA_Pa` | $\text{kPa}$ / $\text{Pa}$ | Pressão atmosférica original (`PA`) e convertida para Pascal (`PA_Pa`) para uso no SI ($\rho = P / R_d T$). |
| `NETRAD` | $\text{W m}^{-2}$ | Saldo de radiação ($R_n$) disponível na superfície. |
| `PPFD_IN` | $\mu\text{mol m}^{-2}\text{ s}^{-1}$ | Radiação fotossinteticamente ativa incidente (usada para validar o ciclo solar local). |

**Perfil Vertical de Velocidade do Vento (`WS`, $\text{m s}^{-1}$) — Fonte: Tóta et al. (2008), Tabela 1**
* `WS_1_1_1` (**64,1 m**) — Anemômetro de copo (topo da torre)
* `WS_1_2_1` (**57,8 m**) — Anemômetro sônico 3D (`CSAT-3`, nível do *Eddy Covariance*; registrado como `57,6 m` no AmeriFlux MH)
* `WS_1_3_1` (**52,0 m**) — Anemômetro de copo (logo acima do dossel)
* `WS_1_4_1` (**38,2 m**) — Anemômetro de copo (topo do dossel)
* `WS_1_5_1` (**30,7 m**) — Anemômetro de copo (interior do dossel)

**Perfil Vertical de Temperatura do Ar (`TA`, °C) — Fonte: Tóta et al. (2008), Tabela 1**
* `TA_1_1_1` (**61,9 m**) — Termopar aspirado *(sensor com suspeita de viés de calibração, avaliado no Ex. 5)*
* `TA_1_2_3` (**57,6 m**) — Nível do sônico *(pareado com `RH_1_2_3` no AmeriFlux MH)*
* `TA_1_2_2` (**49,8 m**) — Termopar aspirado (acima do dossel)
* `TA_1_3_1` (**39,1 m**) — Termopar aspirado (topo do dossel)
* `TA_1_4_1` (**28,4 m**) — Termopar aspirado (interior superior do dossel)
* `TA_1_5_1` (**18,3 m**) — Termopar aspirado (interior médio do dossel)
* `TA_1_6_1` (**10,1 m**) — Termopar aspirado (sub-bosque)
* `TA_1_7_1` (**2,8 m**) — Termopar aspirado (próximo ao solo)
* `TA_1_8_1` (**0,6 m**) — Termopar aspirado (rente ao solo)

---

### 2. Tabela de Auditoria QA/QC (`outputs/tables/qaqc_resumo_limpeza.csv`)

Resumo estatístico das 22 variáveis físicas no biênio 2002–2003, gerado automaticamente para verificar cobertura de dados, nulos e extremos antes dos cálculos físicos.

| Coluna | Significado |
| :--- | :--- |
| Índice (`Unnamed: 0`) | Código da variável analisada. |
| `valid_%` | Percentual de dados válidos em relação ao total de 35.040 registros. |
| `count` | Número absoluto de registros válidos. |
| `null_count` | Número absoluto de registros ausentes (`NaN`). |
| `min` / `max` | Menor e maior valor registrado na série limpa. |
| `1%` / `99%` | Percentis de 1% e 99% (delimitam 98% dos dados e ajudam a detectar *outliers* isolados). |
| `50%` | Mediana da série (menos sensível a valores extremos). |
| `mean` | Média aritmética dos registros válidos. |

---

### 3. Metadados de Altura e Instrumentação (`data/processed/k67_measurement_height.csv`)

Recorte exclusivo do sítio `BR-Sa1` (20 registros) extraído do arquivo global `BASE_MeasurementHeight` do AmeriFlux. Documenta a ficha técnica dos sensores instalados na torre.

| Coluna | Significado |
| :--- | :--- |
| `Site_ID` | Código oficial do sítio na rede AmeriFlux (`BR-Sa1`). |
| `Variable` | Variável medida pelo instrumento. |
| `Start_Date` | Ano de instalação, troca ou reposicionamento do sensor (vazio = configuração inicial da torre). |
| `Height` | Altura de instalação do sensor em metros acima do solo. |
| `Instrument_Model` | Modelo principal do equipamento (ex.: `SA-Campbell CSAT-3`, `RAD-Net radiometer`). |
| `Instrument_Model2` | Segundo sensor acoplado quando a medição depende de dois instrumentos (ex.: analisador de gás + sônico em `FC` e `LE`). |
| `Comment` | Observações dos pesquisadores (ano inicial, fabricante/modelo detalhado e lista de alturas de perfil). |
| `BASE_Version` | Versão do produto AmeriFlux BASE correspondente (`6-5`). |

---

## Como reproduzir o ambiente
1. Clone o repositório:
   ```bash
   git clone [https://github.com/alexandreCruz25/micrometeorologia-k67.git](https://github.com/alexandreCruz25/micrometeorologia-k67.git)
   cd micrometeorologia-k67
   ```
2. Crie e ative o ambiente Python:
   ```bash
   conda create -n micro-k67 python=3.11 -y
   conda activate micro-k67
   pip install -r requirements.txt
   ```
3. Baixe o pacote `BR-Sa1_BASE-BADM` (v6-5) e o `Measurement Height` no portal [AmeriFlux](https://ameriflux.lbl.gov/) e coloque-os em `data/raw/`.
4. Execute os scripts em ordem numérica dentro de `scripts/` (ex.: `python scripts/01_limpeza_dados.py`).
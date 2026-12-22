# dbt NYC Taxi Analytics

Projeto dbt que analisa dados de corridas de táxi de Nova York com DuckDB. Roda 100% localmente — sem conta em nuvem nem banco externo.

## O que este projeto faz

Transforma dados brutos de corridas de táxi de Nova York em um pipeline dbt de várias camadas e gera tabelas prontas para análise de receita, desempenho e demanda.

## Arquitetura

```
seeds/              ← Dados de referência estáticos (zonas de táxi)
      │
      ▼
models/staging/     ← Limpeza dos dados brutos (views)
      │
      ▼
models/intermediate/ ← Lógica de negócio, corridas unificadas (views)
      │
      ▼
models/marts/       ← Tabelas prontas para análise
  ├── dim_taxi_zones
  ├── fct_trips
  └── agg_daily_revenue
```

## Stack

- **dbt Core 1.8** com adapter DuckDB
- **DuckDB** — roda em um arquivo local, sem servidor
- **GitHub Actions** para CI (dbt run + dbt test a cada push)

## Pré-requisitos

```bash
python >= 3.11
pip install dbt-core dbt-duckdb
```

## Primeiros passos

### 1. Clonar e instalar

```bash
git clone https://github.com/joaofiorentin1/dbt-nyc-taxi-analytics
cd dbt-nyc-taxi-analytics
pip install -r requirements.txt
dbt deps
```

### 2. Carregar os dados de origem

Baixe os arquivos parquet do NYC Taxi e registre-os no DuckDB:

```bash
# Exemplo: baixa os dados de táxi amarelo de jan/2024
curl -O https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet
```

Depois, em uma sessão do DuckDB:
```sql
CREATE TABLE raw.yellow_tripdata AS SELECT * FROM 'yellow_tripdata_2024-01.parquet';
```

### 3. Executar o pipeline

```bash
dbt seed          # Carrega os dados de referência taxi_zones
dbt run           # Constrói todos os models
dbt test          # Executa os testes de qualidade de dados
dbt docs generate # Gera a documentação
dbt docs serve    # Abre a documentação no navegador (http://localhost:8080)
```

## Models

| Model | Tipo | Descrição |
|-------|------|-------------|
| `stg_yellow_taxi` | view | Corridas de táxi amarelo limpas |
| `stg_green_taxi` | view | Corridas de táxi verde limpas |
| `int_trips_unified` | view | Amarelo + verde unificados com métricas derivadas |
| `dim_taxi_zones` | table | Referência das zonas de táxi de Nova York |
| `fct_trips` | table | Uma linha por corrida com contexto completo |
| `agg_daily_revenue` | table | Receita diária agregada por tipo de táxi e distrito |

## Testes

- `assert_positive_fare.sql` — fare_amount deve ser sempre > 0
- `assert_valid_trip_duration.sql` — a duração deve ficar entre 1 e 180 minutos
- Testes de schema: not_null, unique, accepted_values nos models de staging

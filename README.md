# Pipeline ETL — Mercado de trabalho por curso superior

Pipeline ETL simples em **Python + SQL** que extrai dados públicos sobre
formação superior e mercado de trabalho, limpa e enriquece os dados,
carrega em um banco relacional (SQLite) e gera um relatório analítico
via SQL puro.

## Fonte dos dados

[FiveThirtyEight – "The Economic Guide To Picking A College Major"](https://github.com/fivethirtyeight/data/tree/master/college-majors)
— dados públicos do censo americano sobre 173 cursos de graduação,
salários, taxa de emprego e participação por gênero.

## Arquitetura

```
extract.py   → baixa os CSVs brutos (data/raw/), sem transformação
transform.py → limpeza, padronização e métricas derivadas (data/processed/)
load.py      → cria schema SQL (sql/schema.sql), carrega no SQLite,
               roda as queries analíticas (sql/queries.sql) e gera reports/report.md
pipeline.py  → orquestra as três etapas em sequência
```

## Decisões de limpeza (documentadas para auditoria)

- 1 registro sem contagem de pessoas (`Total`/`Men`/`Women` nulos) foi
  removido — sem esse dado não há como calcular nenhuma métrica de
  participação.
- Em vez de duplicar colunas ao unir as duas fontes, o cruzamento com
  `women-stem.csv` gera apenas a flag `is_stem` (join pela chave
  `major_code`).
- Métricas como `employment_rate`, `low_wage_share` e `share_women`
  são recalculadas a partir das contagens brutas, não copiadas de
  coluna pré-calculada — serve como checagem de consistência dos dados
  de origem.

## Como executar

```bash
pip install -r requirements.txt
python pipeline.py
```

Isso recria `data/raw/`, `data/processed/majors.db` e `reports/report.md`
do zero, a partir da fonte original.

## Resultado (última execução)

- **172 registros** processados após limpeza (de 173 brutos).
- Cursos de **Engenharia** têm a maior mediana salarial média entre
  categorias (US$ 57.383) e a segunda menor taxa média de desemprego
  (6,33%).
- Cursos classificados como **STEM** têm salário médio ~31% maior que
  os demais (US$ 46.118 vs. US$ 35.294), mas participação feminina
  média de apenas 43,7% contra 59% nos cursos não-STEM.
- Relatório completo com as 4 consultas analíticas em `reports/report.md`.

## Stack

Python (pandas), SQL (SQLite3), engenharia de dados aplicada (ETL).

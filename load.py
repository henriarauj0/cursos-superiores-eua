"""
load.py
Etapa L (Load) do pipeline.

Cria o schema relacional (sql/schema.sql), carrega o CSV limpo em SQLite
e executa as queries analíticas (sql/queries.sql), salvando os resultados
em reports/report.md com números reais (não estimados).
"""

import os
import sqlite3
import logging
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
log = logging.getLogger("load")

BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, "data", "processed", "majors.db")
CSV_PATH = os.path.join(BASE_DIR, "data", "processed", "majors_clean.csv")
SCHEMA_PATH = os.path.join(BASE_DIR, "sql", "schema.sql")
QUERIES_PATH = os.path.join(BASE_DIR, "sql", "queries.sql")
REPORT_PATH = os.path.join(BASE_DIR, "reports", "report.md")


def _split_statements(sql_text: str):
    return [s.strip() for s in sql_text.split(";") if s.strip() and not s.strip().startswith("--")]


def load():
    df = pd.read_csv(CSV_PATH)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    with open(SCHEMA_PATH, encoding="utf-8") as f:
        cur.executescript(f.read())
    log.info("Schema relacional criado (tabela majors + índices).")

    df.to_sql("majors", conn, if_exists="append", index=False)
    conn.commit()
    log.info(f"{len(df)} registros carregados na tabela 'majors' ({DB_PATH}).")

    with open(QUERIES_PATH, encoding="utf-8") as f:
        raw_sql = f.read()

    # separa blocos por comentário "-- N." para nomear cada resultado no relatório
    blocks = []
    current_title, current_sql = None, []
    for line in raw_sql.splitlines():
        if line.strip().startswith("--"):
            if current_title:
                blocks.append((current_title, "\n".join(current_sql)))
            current_title = line.strip("- ").strip()
            current_sql = []
        else:
            current_sql.append(line)
    if current_title:
        blocks.append((current_title, "\n".join(current_sql)))

    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as report:
        report.write("# Relatório — Pipeline ETL: Mercado de trabalho por curso superior (EUA)\n\n")
        report.write("Fonte: FiveThirtyEight — *The Economic Guide To Picking A College Major*.\n\n")
        report.write(f"Total de registros processados: **{len(df)}**\n\n")
        for title, sql in blocks:
            result = pd.read_sql_query(sql, conn)
            report.write(f"## {title}\n\n")
            report.write(result.to_markdown(index=False))
            report.write("\n\n")

    conn.close()
    log.info(f"Relatório gerado em {REPORT_PATH}")
    return REPORT_PATH


if __name__ == "__main__":
    load()

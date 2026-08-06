"""
pipeline.py
Orquestra as três etapas do pipeline ETL, na ordem correta, com log de cada fase.

Uso:
    python pipeline.py
"""

import logging
from extract import extract
from transform import transform
from load import load

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
log = logging.getLogger("pipeline")


def run():
    log.info("=== ETAPA 1/3: EXTRACT ===")
    extract()

    log.info("=== ETAPA 2/3: TRANSFORM ===")
    transform()

    log.info("=== ETAPA 3/3: LOAD ===")
    report_path = load()

    log.info(f"Pipeline concluído. Relatório final: {report_path}")


if __name__ == "__main__":
    run()

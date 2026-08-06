"""
extract.py
Etapa E (Extract) do pipeline.

Baixa os dois arquivos-fonte públicos do repositório de dados do FiveThirtyEight
("The Economic Guide To Picking A College Major") e salva sem nenhuma
transformação em data/raw/, preservando a fonte original para auditoria.
"""

import os
import urllib.request
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
log = logging.getLogger("extract")

BASE_URL = "https://raw.githubusercontent.com/fivethirtyeight/data/master/college-majors"

SOURCES = {
    "recent-grads.csv": f"{BASE_URL}/recent-grads.csv",   # emprego/salário por curso
    "women-stem.csv": f"{BASE_URL}/women-stem.csv",       # participação feminina por curso STEM
}

RAW_DIR = os.path.join(os.path.dirname(__file__), "data", "raw")


def extract():
    os.makedirs(RAW_DIR, exist_ok=True)
    for filename, url in SOURCES.items():
        dest = os.path.join(RAW_DIR, filename)
        log.info(f"Baixando {url}")
        urllib.request.urlretrieve(url, dest)
        size_kb = os.path.getsize(dest) / 1024
        log.info(f"Salvo em {dest} ({size_kb:.1f} KB)")
    return list(SOURCES.keys())


if __name__ == "__main__":
    extract()

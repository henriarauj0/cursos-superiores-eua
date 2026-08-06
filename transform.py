"""
transform.py
Etapa T (Transform) do pipeline.

Regras de limpeza aplicadas (documentadas para auditoria):
1. Remove registros sem contagem de pessoas (Total/Men/Women nulos) —
   sem esse dado não é possível calcular nenhuma métrica de participação.
2. Padroniza nomes de colunas para snake_case.
3. Cria a flag `is_stem` a partir do cruzamento com a base women-stem.csv
   (join pela chave Major_code), em vez de duplicar colunas já existentes
   em recent-grads.csv.
4. Deriva métricas de negócio: taxa de emprego, participação em vagas de
   baixo salário e proporção feminina, todas calculadas a partir dos dados
   brutos (não copiadas de coluna pré-calculada) para conferência de
   consistência.
"""

import os
import logging
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
log = logging.getLogger("transform")

RAW_DIR = os.path.join(os.path.dirname(__file__), "data", "raw")
PROCESSED_DIR = os.path.join(os.path.dirname(__file__), "data", "processed")


def transform():
    grads = pd.read_csv(os.path.join(RAW_DIR, "recent-grads.csv"))
    stem = pd.read_csv(os.path.join(RAW_DIR, "women-stem.csv"))

    n_before = len(grads)
    missing_mask = grads[["Total", "Men", "Women"]].isna().any(axis=1)
    n_missing = int(missing_mask.sum())
    grads = grads[~missing_mask].copy()
    log.info(f"Removidos {n_missing} registro(s) sem contagem de pessoas (de {n_before}).")

    grads.columns = [c.strip().lower() for c in grads.columns]
    stem_codes = set(stem["Major_code"])
    grads["is_stem"] = grads["major_code"].isin(stem_codes)

    # métricas derivadas a partir dos dados brutos, não copiadas
    grads["employment_rate"] = (grads["employed"] / grads["total"]).round(4)
    grads["low_wage_share"] = (grads["low_wage_jobs"] / grads["total"]).round(4)
    grads["share_women"] = (grads["women"] / grads["total"]).round(4)

    keep_cols = [
        "rank", "major_code", "major", "major_category", "is_stem",
        "total", "men", "women", "share_women",
        "employed", "employment_rate", "unemployment_rate",
        "median", "p25th", "p75th", "low_wage_share",
    ]
    clean = grads[keep_cols].sort_values("median", ascending=False).reset_index(drop=True)

    os.makedirs(PROCESSED_DIR, exist_ok=True)
    out_path = os.path.join(PROCESSED_DIR, "majors_clean.csv")
    clean.to_csv(out_path, index=False)
    log.info(f"{len(clean)} registros limpos salvos em {out_path}")
    return out_path


if __name__ == "__main__":
    transform()

#!/usr/bin/env python3
"""Cross-engine DuckDB x Polars sobre metricas.json."""

import json
from pathlib import Path

import duckdb
import polars as pl

RAIZ = Path(__file__).resolve().parents[1]
m = json.loads((RAIZ / "data/processed/metricas.json").read_text("utf-8"))
df = pl.DataFrame(m["simulacoes"])
con = duckdb.connect(":memory:")
con.register("sim", df.to_arrow())
top = con.execute(
    "SELECT rotulo, pct_renda_em_juros FROM sim ORDER BY pct_renda_em_juros DESC LIMIT 3"
).fetchall()
print("Maior peso de juros na renda (DuckDB):", top)
print("Mediana do peso (Polars):", df["pct_renda_em_juros"].median())
assert top[0][0] == m["agregados"]["cenario_maior_peso"]
print("cross-engine OK")

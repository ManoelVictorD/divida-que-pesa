#!/usr/bin/env python3
"""Comando único do pipeline: valida, simula e gera métricas + DuckDB."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from divida_que_pesa.build import build

if __name__ == "__main__":
    m = build()
    print("build OK:", m["agregados"])

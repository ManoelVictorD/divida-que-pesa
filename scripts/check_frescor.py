#!/usr/bin/env python3
"""Frescor: manifest >90 dias ou série vencida falha agendado."""

import csv
import json
import sys
from datetime import date
from pathlib import Path

dados = json.loads(Path("data/raw/manifest.json").read_text(encoding="utf-8"))
idade = (date.today() - date.fromisoformat(dados["gerado_em"])).days
print(f"gerado_em={dados['gerado_em']} idade={idade}d (limite 90d)")
if not 0 <= idade <= 90:
    print("FRESCOR VENCIDO: re-curar nas fontes oficiais.")
    sys.exit(1)
with Path("data/raw/series.csv").open(encoding="utf-8") as arquivo:
    for serie in csv.DictReader(arquivo):
        validade = date.fromisoformat(serie["validade_ate"])
        print(f"{serie['serie']}: validade {validade}")
        if validade < date.today():
            print(f"SERIE VENCIDA: {serie['serie']} — re-curar com fonte e data.")
            sys.exit(1)
print("OK: dados e series dentro da validade.")

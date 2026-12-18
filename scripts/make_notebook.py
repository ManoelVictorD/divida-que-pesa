#!/usr/bin/env python3
"""Gera notebooks/divida-que-pesa.ipynb executável (stdlib + pacote)."""

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def md(s):
    return {"cell_type": "markdown", "metadata": {}, "source": s}


def code(s):
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": s,
    }


nb = {
    "cells": [
        md(
            "# Dívida que Pesa — análise reproduzível\n\n81,8% das famílias endividadas em nov/2026 (Peic/CNC, projeção de 82% para dez/2026); juros em 11,01% da renda, recorde desde 2005, e inadimplência do crédito livre em 8,20% em out/2026, recorde desde 2011 (estudo de terceiros com séries BCB/PNAD, 06/12/2026, registrada). Taxa por modalidade sem fonte confirmada não entra como fato."
        ),
        code(
            "import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path.cwd().parent / 'src'))\nfrom divida_que_pesa.finance import juros_sobre_renda, peso_das_dividas, exportar_texto\nprint(juros_sobre_renda(3000))\nr = peso_das_dividas(3000, [\n    {'modalidade': 'cartao_rotativo', 'rotulo': 'Cartão (premissa)', 'saldo': 5000, 'taxa_mensal_pct': 10.0},\n    {'modalidade': 'consignado', 'rotulo': 'Consignado (premissa)', 'saldo': 12000, 'taxa_mensal_pct': 2.0},\n])\nprint(exportar_texto(r))"
        ),
        md(
            "## Troca de dívida cara por barata\n\nExemplo com premissas ilustrativas declaradas — não são taxas oficiais de modalidade."
        ),
        code(
            "from divida_que_pesa.finance import economia_da_troca, projecao_amortizacao\nprint(economia_da_troca(5000, 10.0, 2.0, 12))\nprint(projecao_amortizacao(5000, 10.0, 600))"
        ),
        md(
            "## Dataset completo (DuckDB + Polars)\n\nReconstrói séries, cenários sintéticos e métricas com cross-check entre as duas engines."
        ),
        code(
            "from divida_que_pesa.build import build\nm = build()\nprint(m['agregados'])\nprint(m['derivados']['exemplo_renda'])"
        ),
        md(
            "## Limites\n\nProjeção da Peic/CNC para dez/2026 não é fato realizado. Taxas por modalidade aguardam fonte oficial com data (data/raw/a_verificar.csv); até lá, simule com a taxa do seu contrato."
        ),
    ],
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.12"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}
(RAIZ / "notebooks/divida-que-pesa.ipynb").write_text(
    json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
)
print("notebook gerado")

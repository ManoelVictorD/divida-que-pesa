"""Regressao da auditoria especializada de 2026-12-19 (AUD-04).

scrollable-region-focusable na tabela rolavel em tela estreita.
"""

import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_scrollable_region_focusable_todas_as_tabelas():
    total = 0
    for nome in ("index.html", "fontes.html", "metodologia.html"):
        html = (RAIZ / "docs" / nome).read_text("utf-8")
        for regiao in re.findall(r'<div class="tabela-rolavel"[^>]*>', html):
            total += 1
            assert 'tabindex="0"' in regiao, (nome, regiao)
            assert 'role="region"' in regiao, (nome, regiao)
            assert 'aria-label="Tabela rolável:' in regiao, (nome, regiao)
    assert total == 3

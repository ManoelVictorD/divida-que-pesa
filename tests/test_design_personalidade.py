from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_identidade_editorial_sem_armadaine():
    css = (RAIZ / "docs/styles.css").read_text("utf-8")
    for token in ("--papel:#f7f1e3", "--tinta:#141210",
                  "--vermelho:#b91c1c", "Georgia", "double"):
        assert token in css
    for proibido in ("#0a1628", "#00d4b8", "#ffb020"):
        assert proibido not in css.lower()
    design = (RAIZ / "docs/DESIGN.md").read_text("utf-8")
    assert "matéria de dados editorial" in design


def test_rotulo_grafico_fora_da_barra():
    css = (RAIZ / "docs/styles.css").read_text("utf-8")
    assert ".barra-rotulo" in css  # rótulo acima, valor à direita
    js = (RAIZ / "docs/app.js").read_text("utf-8")
    assert "barra-rotulo" in js and "barra-nota" in js

"""Gate ESP-16 (2026-12-23): cores forcadas
com cores do sistema e foco visivel.
Remover o bloco ou uma secao reprova a suite e o CI."""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_forced_colors_esp16():
    css = (RAIZ / "docs/elevacao-a11y.css").read_text(encoding="utf-8")
    assert "@media (forced-colors: active)" in css
    bloco = css.split("@media (forced-colors: active)", 1)[1]
    for cor in (
        "Canvas",
        "CanvasText",
        "Highlight",
        "HighlightText",
        "ButtonFace",
        "ButtonText",
        "LinkText",
        "GrayText",
    ):
        assert cor in bloco, cor
    assert ":focus-visible" in bloco
    assert "outline: 3px solid Highlight" in bloco
    assert "forced-color-adjust: none" not in bloco

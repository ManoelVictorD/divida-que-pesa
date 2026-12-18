from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def _ler(rel):
    return (RAIZ / rel).read_text("utf-8")


def test_index_csp_sem_frame_ancestors():
    html = _ler("docs/index.html")
    assert "Content-Security-Policy" in html
    assert "frame-ancestors" not in html
    assert "http://" not in html
    assert 'lang="pt-BR"' in html


def test_index_manchete_com_fonte_e_data():
    html = _ler("docs/index.html")
    for trecho in (
        "81,8%",
        "82%",
        "11,01%",
        "8,20%",
        "Peic/CNC",
        "06/12/2026",
        "R$ 330,30/mês",
        "R$ 400,00/mês",
        "projeção, não fato",
        "lacuna",
    ):
        assert trecho in html, trecho


def test_app_sem_console_innerhtml_com_frame_buster():
    js = _ler("docs/app.js")
    assert "console." not in js
    assert "innerHTML" not in js
    assert "window.top !== window.self" in js
    assert "premissa" in js
    assert "não cobre" in js  # estado pagamento <= juros


def test_data_js_gerado():
    dados = _ler("docs/data.js")
    assert dados.startswith("window.DADOS = ")
    assert "81.8" in dados and "11.01" in dados


def test_relatorio_sem_script():
    relatorio = _ler("report/index.html")
    assert "<script" not in relatorio
    assert "http://" not in relatorio
    assert "frame-ancestors" not in relatorio
    assert "81,8%" in relatorio
    assert "R$ 330,30" in relatorio


def test_paginas_secundarias():
    for pagina in ("docs/metodologia.html", "docs/fontes.html"):
        html = _ler(pagina)
        assert "Content-Security-Policy" in html
        assert "frame-ancestors" not in html


def test_security_txt():
    txt = _ler("docs/.well-known/security.txt")
    assert "divida-que-pesa" in txt
    assert "Expires:" in txt

"""Piso de nascimento: snapshot visual estrutural, performance budget,
anti-innerHTML, frescor por série e mutantes nomeados."""
import json
import re
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_visual_regression_estrutura():
    html = (RAIZ / "docs/index.html").read_text(encoding="utf-8")
    snap = json.loads((RAIZ / "tests/visual-regression-snapshots/"
                       "index-estrutura.json").read_text(encoding="utf-8"))
    assert re.findall(r'id="([^"]+)"', html) == snap["ids"]
    assert re.findall(r"<h([1-6])[ >]", html) == snap["titulos"]
    assert len(re.findall(r"<h1[ >]", html)) == snap["h1"]
    assert 'lang="pt-BR"' in html


def test_performance_budget():
    cfg = json.loads((RAIZ / "scripts/perf-budget.json").read_text("utf-8"))
    total = sum((RAIZ / p).stat().st_size for p in cfg["paths"])
    assert total <= cfg["maxBytes"]


def test_sem_innerhtml_nem_eval():
    for arquivo in (RAIZ / "docs").glob("*.js"):
        if arquivo.name == "data.js":
            continue
        codigo = re.sub(r"/\*[\s\S]*?\*/", "",
                        arquivo.read_text(encoding="utf-8"))
        codigo = re.sub(r"//.*$", "", codigo, flags=re.M)
        assert ".innerHTML" not in codigo, arquivo
        assert "document.write" not in codigo, arquivo
        assert "eval(" not in codigo, arquivo


def test_frescor_manifest_e_series():
    dados = json.loads((RAIZ / "data/raw/manifest.json").read_text("utf-8"))
    idade = (date.today() - date.fromisoformat(dados["gerado_em"])).days
    assert 0 <= idade <= dados["validade_revisao_dias"]
    metricas = json.loads(
        (RAIZ / "data/processed/metricas.json").read_text("utf-8"))
    for serie in metricas["series"]:
        assert date.fromisoformat(serie["validade_ate"]) >= date.today()


def test_coverage_threshold_e_mutacao_break():
    pyproject = (RAIZ / "pyproject.toml").read_text(encoding="utf-8")
    assert "fail_under = 90" in pyproject
    mutacao = (RAIZ / "scripts/mutation_check.py").read_text(encoding="utf-8")
    assert '"break": 100' in mutacao


def test_mutantes_finance():
    import pytest
    from divida_que_pesa.finance import economia_da_troca, juros_sobre_renda
    r = juros_sobre_renda(3000)
    assert r["juros_mes"] == 330.30
    assert abs(r["juros_12_meses"] - r["juros_mes"] * 12) < 0.01
    assert economia_da_troca(5000, 10, 2)["economia_mes"] == 400.0
    with pytest.raises(ValueError):
        juros_sobre_renda(True)

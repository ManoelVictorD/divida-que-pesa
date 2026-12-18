"""Regressões das classes de auditoria (AUD-01..09) aplicáveis."""

import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def _ler(rel):
    return (RAIZ / rel).read_text("utf-8")


def test_workflows_sha_timeout_permissoes():
    for wf in (RAIZ / ".github/workflows").glob("*.yml"):
        texto = wf.read_text("utf-8")
        for uso in re.findall(r"^\s*-?\s*uses:\s*(\S+)", texto, flags=re.M):
            assert re.search(r"@[0-9a-f]{40}$", uso), (wf.name, uso)
        assert texto.count("timeout-minutes:") >= 1, wf.name
        assert "persist-credentials: false" in texto or "uptime" in wf.name, wf.name


def test_gitleaks_extend_e_trufflehog():
    assert "[extend]" in _ler(".gitleaks.toml")
    assert "useDefault = true" in _ler(".gitleaks.toml")
    segredo = _ler(".github/workflows/secret-scan.yml")
    assert "--results=verified,unknown" in segredo
    assert segredo.count("--fail") == 0


def test_dependabot_cooldown_e_codeowners():
    dep = _ler(".github/dependabot.yml")
    # pip + npm (tools-axe) + github-actions, todos com cooldown de 7 dias
    assert dep.count("cooldown:") == 3 and "default-days: 7" in dep
    assert "package-ecosystem: npm" in dep
    assert "@ManoelVictorD" in _ler(".github/CODEOWNERS")


def test_canary_trava_honesta_sem_url_inventada():
    trava = _ler(".github/workflows/canary-trava.yml")
    assert "canarytokens" in trava  # padrão da trava, não URL plantada
    readme = _ler("README.md")
    assert "canary" in readme.lower()


def test_sem_residuo_do_modelo():
    proibidos = ("aluguel", "igp-m", "ivar", "ir-duas-rendas", "ir_duas_rendas", "holerite")
    for caminho in RAIZ.rglob("*"):
        if (
            caminho.is_file()
            and caminho.name != "test_regressao_auditoria.py"
            and ".git" not in caminho.parts
            and "node_modules" not in caminho.parts
            and not any(parte.startswith(".venv") for parte in caminho.parts)
            and caminho.suffix
            in (".py", ".md", ".html", ".js", ".css", ".csv", ".json", ".yml", ".toml")
        ):
            texto = caminho.read_text("utf-8", errors="ignore").lower()
            for termo in proibidos:
                assert termo not in texto, (caminho, termo)

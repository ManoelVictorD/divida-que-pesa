"""Estados da UI (A95): carregando, vazio e erro desenhados e testados."""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def _ler(rel):
    return (RAIZ / rel).read_text("utf-8")


def test_carregando_skeleton_no_html_e_removido_pelo_app():
    html = _ler("docs/index.html")
    # Estado de carregamento real: skeleton visível antes de o app.js
    # montar gráficos/simulador, anunciado por role=status.
    assert "Carregando os números da manchete" in html
    assert "Carregando o simulador" in html
    assert 'class="carregando-skeleton"' in html
    assert 'role="status"' in html
    js = _ler("docs/app.js")
    # Ao montar, o app remove o skeleton (graficoManchete limpa o alvo e
    # calcular limpa o resultado) — carregando nunca fica preso na tela.
    assert "alvo.textContent = ''" in js
    assert "resultado.textContent = ''" in js
    css = _ler("docs/styles.css")
    assert ".carregando-skeleton" in css
    assert "prefers-reduced-motion" in css


def test_vazio_e_erro_continuam_desenhados():
    js = _ler("docs/app.js")
    # Vazio: nenhuma dívida com juros; erro: renda/taxa fora da faixa.
    assert "nenhuma dívida" in js
    assert "Informe uma renda mensal maior que zero" in js
    html = _ler("docs/index.html")
    assert 'id="erro-simulador"' in html

"""Relatório estático (report/index.html) gerado das métricas, sem JS.

Identidade editorial: papel jornal creme, tinta preta e
vermelho-editorial de manchete. CSP com hash do estilo inline.
"""

from __future__ import annotations

import base64
import hashlib
import html
import json
from pathlib import Path

from .finance import formatar_brl, formatar_pct

RAIZ = Path(__file__).resolve().parents[2]

ESTILO = """
body{font-family:Georgia,'Times New Roman',serif;background:#f7f1e3;color:#141210;margin:0;line-height:1.55}
header{border-bottom:6px double #141210;padding:2.5rem 1.25rem 1.5rem;text-align:center}
header .chapeu{letter-spacing:.18em;text-transform:uppercase;font-size:.8rem;color:#b91c1c;font-weight:bold}
header h1{margin:.2rem 0;font-size:2.6rem;line-height:1.05}
header h1 span{color:#b91c1c}
main{max-width:64rem;margin:0 auto;padding:1.5rem 1.25rem 3rem}
table{border-collapse:collapse;width:100%;font-size:.92rem;margin:1rem 0;background:#fffaf0}
th{border-top:3px solid #141210;border-bottom:1px solid #141210;text-align:left;padding:.5rem}
td{border-bottom:1px solid #d8cdb4;padding:.45rem .5rem}
.kpis{display:flex;gap:1rem;flex-wrap:wrap}
.kpi{border-top:4px solid #b91c1c;padding:.8rem 1rem;min-width:10rem;background:#fffaf0;flex:1}
.kpi b{font-size:1.9rem;display:block;color:#b91c1c}
.aviso{border-left:6px solid #b91c1c;background:#fdf3e7;padding:1rem}
""".strip()


def render() -> Path:
    m = json.loads((RAIZ / "data/processed/metricas.json").read_text("utf-8"))
    d = m["derivados"]
    ex = d["exemplo_renda"]
    troca = d["troca_exemplo"]
    linhas = "".join(
        "<tr>"
        f"<td>{html.escape(s['rotulo'])}</td>"
        f"<td>{formatar_brl(s['renda_mensal'])}</td>"
        f"<td>{formatar_brl(s['saldo_total'])}</td>"
        f"<td><strong>{formatar_brl(s['juros_mes_total'])}</strong></td>"
        f"<td>{formatar_pct(s['pct_renda_em_juros'])}</td>"
        f"<td>{html.escape(s['modalidade_que_mais_pesa'] or '—')}</td>"
        "</tr>"
        for s in m["simulacoes"]
    )
    series = "".join(
        "<tr>"
        f"<td>{html.escape(s['rotulo'])}</td>"
        f"<td>{html.escape(s['referencia'])}</td>"
        f"<td><strong>{formatar_pct(s['valor_pct'])}</strong></td>"
        f"<td>{html.escape(s['natureza'])}</td>"
        f"<td>{html.escape(s['fonte_id'])} · {html.escape(s['data_fonte'])}</td>"
        "</tr>"
        for s in m["series"]
    )
    lacunas = "".join(
        f"<li><strong>{html.escape(a['item'])}</strong> — "
        f"{html.escape(a['descricao'])}. {html.escape(a['impacto'])}.</li>"
        for a in m["a_verificar"]
    )
    hash_estilo = base64.b64encode(hashlib.sha256(ESTILO.encode("utf-8")).digest()).decode("ascii")
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'sha256-{hash_estilo}'; img-src 'self' data:; base-uri 'none'; form-action 'none'">
<title>Dívida que Pesa — relatório</title>
<style>{ESTILO}</style>
</head>
<body>
<header>
<p class="chapeu">Matéria de dados · endividamento das famílias</p>
<h1>Dívida que <span>Pesa</span></h1>
<p>{formatar_pct(m["fatos"]["peic_endividadas_nov2026_pct"], 1)} das famílias endividadas em novembro/2026 (Peic/CNC, fonte oficial), juros
em {formatar_pct(m["fatos"]["juros_sobre_renda_pct"])} da renda — recorde desde 2005 — e inadimplência do crédito
livre em {formatar_pct(m["fatos"]["inadimplencia_credito_livre_out2026_pct"])} em outubro/2026, recorde desde 2011 (estudo de terceiros com séries
do BCB e da PNAD, 06/12/2026 — natureza registrada). Foto de {html.escape(m["gerado_em"])}.</p>
</header>
<main>
<section class="kpis">
<div class="kpi"><b>{formatar_pct(m["fatos"]["peic_endividadas_nov2026_pct"], 1)}</b>famílias endividadas em nov/2026 (Peic/CNC);
projeção de {formatar_pct(m["fatos"]["peic_projecao_dez2026_pct"], 0)} para dez/2026</div>
<div class="kpi"><b>{formatar_brl(ex["juros_mes"])}</b>de juros por mês numa
renda de {formatar_brl(ex["renda_mensal"])} a {formatar_pct(m["fatos"]["juros_sobre_renda_pct"])} da renda</div>
<div class="kpi"><b>{formatar_brl(troca["economia_mes"])}</b>economia por mês
no exemplo de troca de {formatar_brl(troca["saldo"])} de
{formatar_pct(troca["taxa_atual_pct"])}/mês para
{formatar_pct(troca["taxa_nova_pct"])}/mês (premissas ilustrativas)</div>
<div class="kpi"><b>{m["agregados"]["modalidades_a_verificar"]}</b>modalidades
sem taxa oficial afirmada: lacuna declarada, nunca número inventado</div>
</section>
<h2>Séries registradas, com fonte e data</h2>
<table><thead><tr><th>Série</th><th>Referência</th><th>Valor</th>
<th>Natureza</th><th>Fonte · data</th></tr></thead>
<tbody>{series}</tbody></table>
<h2>Cenários sintéticos declarados: qual dívida pesa mais</h2>
<p>Taxas dos cenários são premissas ilustrativas, não taxas oficiais
por modalidade. O ranking mostra juros por mês e fatia da renda.</p>
<table><thead><tr><th>Cenário</th><th>Renda</th><th>Saldo total</th>
<th>Juros/mês</th><th>% da renda</th><th>Modalidade que mais pesa</th>
</tr></thead><tbody>{linhas}</tbody></table>
<div class="aviso"><h3>Leitura honesta — lacunas</h3>
<ul>{lacunas}</ul>
<p>Projeção não é fato realizado e taxa por modalidade sem fonte e
data não entra como fato neste dataset.</p></div>
<p>Dataset v{html.escape(m["versao"])} · gerado em
{html.escape(m["gerado_em"])} · reproduzível com
<code>python scripts/build_dataset.py</code>.</p>
</main>
</body>
</html>
"""
    destino = RAIZ / "report" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(doc, encoding="utf-8")
    return destino

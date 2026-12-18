import json
from pathlib import Path

from divida_que_pesa.build import build, cross_check, simular_cenarios

RAIZ = Path(__file__).resolve().parents[1]


def test_build_metricas_e_cross_check():
    m = build()
    assert m["fatos"]["juros_sobre_renda_pct"] == 11.01
    assert m["derivados"]["exemplo_renda"]["juros_mes"] == 330.30
    assert m["derivados"]["troca_exemplo"]["economia_mes"] == 400.0
    assert m["derivados"]["projecao_menos_realizado_pp"] == 0.2
    assert m["agregados"]["series_oficiais"] == 1
    assert m["agregados"]["series_registradas"] == 2
    assert m["agregados"]["fatos_conferidos"] == 4
    assert m["agregados"]["series_projecao"] == 1
    assert m["agregados"]["modalidades_a_verificar"] == 6
    assert m["agregados"]["mediana_pct_renda_em_juros"] == m["agregados"]["mediana_python_pct"]
    gravado = json.loads((RAIZ / "data/processed/metricas.json").read_text("utf-8"))
    assert gravado["agregados"] == m["agregados"]
    assert (RAIZ / "data/processed/divida.duckdb").exists()
    assert (RAIZ / "data/processed/simulacoes.csv").exists()


def test_cenarios_sinteticos_declarados():
    m = build()
    assert all("sintética" in s["rotulo"] for s in m["simulacoes"])
    sem_divida = [s for s in m["simulacoes"] if s["juros_mes_total"] == 0]
    assert len(sem_divida) == 1


def test_cross_check_direto():
    simulacoes = simular_cenarios(
        [
            {
                "rotulo": "Família sintética T",
                "renda_mensal": 3000,
                "saldo_cartao": 5000,
                "taxa_cartao_pct": 10.0,
                "saldo_consignado": 0,
                "taxa_consignado_pct": 0,
                "saldo_pessoal": 0,
                "taxa_pessoal_pct": 0,
            }
        ]
    )
    resultado = cross_check(simulacoes)
    assert resultado["maior_pct_renda_em_juros"] > 16


def test_relatorio_renderiza():
    from divida_que_pesa.report import render

    destino = render()
    texto = destino.read_text("utf-8")
    assert "Dívida que" in texto and "<script" not in texto

import pytest

from divida_que_pesa.finance import (
    FATOS,
    economia_da_troca,
    exportar_texto,
    familias_endividadas,
    formatar_brl,
    formatar_pct,
    juros_sobre_renda,
    peso_das_dividas,
    projecao_amortizacao,
    taxa_efetiva_anual,
)


def test_fatos_registrados():
    assert FATOS == {
        "peic_endividadas_nov2026_pct": 81.8,
        "peic_projecao_dez2026_pct": 82.0,
        "juros_sobre_renda_pct": 11.01,
        "inadimplencia_credito_livre_out2026_pct": 8.20,
    }


def test_juros_sobre_renda_exemplo_manchete():
    r = juros_sobre_renda(3000)
    assert r["juros_mes"] == 330.30
    assert r["juros_12_meses"] == 3963.60
    assert r["sobra_mes"] == 2669.70
    assert juros_sobre_renda(1000)["juros_mes"] == 110.10
    assert juros_sobre_renda(0)["juros_mes"] == 0


def test_familias_endividadas():
    r = familias_endividadas(1000)
    assert r["familias_endividadas"] == 818.0
    assert r["familias_sem_divida"] == 182.0


def test_peso_ranking_cartao_pesa_mais_que_consignado_maior():
    r = peso_das_dividas(
        3000,
        [
            {
                "modalidade": "consignado",
                "rotulo": "Consignado",
                "saldo": 12000,
                "taxa_mensal_pct": 2.0,
            },
            {
                "modalidade": "cartao_rotativo",
                "rotulo": "Cartão",
                "saldo": 5000,
                "taxa_mensal_pct": 10.0,
            },
        ],
    )
    assert r["modalidade_que_mais_pesa"] == "cartao_rotativo"
    assert r["ranking"][0]["juros_mes"] == 500.0
    assert r["ranking"][1]["juros_mes"] == 240.0
    assert r["juros_mes_total"] == 740.0
    assert r["pct_renda_em_juros"] == pytest.approx(24.6667, abs=1e-4)
    assert r["ranking"][0]["juros_por_1000_renda"] == 166.67


def test_peso_sem_divida_estado_vazio():
    r = peso_das_dividas(
        4000,
        [{"modalidade": "consignado", "rotulo": "Consignado", "saldo": 0, "taxa_mensal_pct": 0}],
    )
    assert r["juros_mes_total"] == 0
    assert r["modalidade_que_mais_pesa"] is None
    assert r["ranking"][0]["pct_dos_juros"] == 0.0


def test_economia_da_troca_exemplo():
    r = economia_da_troca(5000, 10.0, 2.0, 12)
    assert r["juros_atual_mes"] == 500.0
    assert r["juros_novo_mes"] == 100.0
    assert r["economia_mes"] == 400.0
    assert r["economia_no_horizonte"] == 4800.0
    assert r["troca_vale_a_pena"] is True
    assert economia_da_troca(5000, 2.0, 10.0)["troca_vale_a_pena"] is False


def test_amortizacao_quita_e_nao_quita():
    assert projecao_amortizacao(0, 10, 100)["meses"] == 0
    nao = projecao_amortizacao(5000, 10, 500)
    assert nao["quita"] is False  # pagamento == juros do mês
    sim = projecao_amortizacao(5000, 10, 600)
    assert sim["quita"] is True and sim["meses"] > 12
    assert projecao_amortizacao(1000, 0, 100)["meses"] == 10


def test_taxa_efetiva_anual():
    assert taxa_efetiva_anual(0) == 0
    assert taxa_efetiva_anual(10) == pytest.approx(213.8428, abs=1e-3)


def test_formatacao_pt_br():
    assert formatar_brl(330.3) == "R$ 330,30"
    assert formatar_brl(1234567.89) == "R$ 1.234.567,89"
    assert formatar_pct(11.01) == "11,01%"


def test_exportar_texto_rotula_premissa_e_fonte():
    r = peso_das_dividas(
        3000,
        [
            {
                "modalidade": "cartao_rotativo",
                "rotulo": "Cartão",
                "saldo": 5000,
                "taxa_mensal_pct": 10.0,
            }
        ],
    )
    texto = exportar_texto(r)
    assert "06/12/2026" in texto
    assert "premissa" in texto
    assert "R$ 500,00" in texto


@pytest.mark.parametrize(
    "chamada",
    [
        lambda: juros_sobre_renda(True),
        lambda: juros_sobre_renda(-1),
        lambda: juros_sobre_renda(float("nan")),
        lambda: peso_das_dividas(0, [{"modalidade": "x", "saldo": 1, "taxa_mensal_pct": 1}]),
        lambda: peso_das_dividas(3000, []),
        lambda: peso_das_dividas(
            3000,
            [
                {"modalidade": "a", "saldo": 1, "taxa_mensal_pct": 1},
                {"modalidade": "a", "saldo": 1, "taxa_mensal_pct": 1},
            ],
        ),
        lambda: economia_da_troca(100, 101, 1),
        lambda: economia_da_troca(100, 1, 1, 0),
        lambda: projecao_amortizacao(100, 1, -5),
    ],
)
def test_entradas_invalidas(chamada):
    with pytest.raises(ValueError):
        chamada()

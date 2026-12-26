"""ESP-14 (ISTQB 4.2.4): estados da projeção de amortização.

Estados: sem saldo, quitando mês a mês, quitado, pagamento que não
cobre os juros (a dívida não cai) e não quita no teto de meses.
Cobertura: 6 de 6 transições do modelo, incluindo a tentativa inválida
de quitar pagando menos que os juros do primeiro mês.
"""

from divida_que_pesa.finance import projecao_amortizacao


def test_sem_saldo_ja_nasce_quitado():
    resultado = projecao_amortizacao(0, 8.0, 100.0)
    assert resultado["quita"] is True
    assert resultado["meses"] == 0
    assert resultado["motivo"] == "sem saldo"


def test_pagamento_acima_dos_juros_atravessa_ate_quitar():
    resultado = projecao_amortizacao(1000.0, 1.0, 100.0)
    assert resultado["quita"] is True
    assert resultado["meses"] == 11
    assert resultado["total_pago"] > 1000.0
    assert resultado["juros_pagos"] > 0


def test_pagamento_que_nao_cobre_juros_e_estado_sem_saida():
    resultado = projecao_amortizacao(1000.0, 10.0, 50.0)
    assert resultado["quita"] is False
    assert resultado["meses"] is None
    assert "não cobre os juros" in resultado["motivo"]


def test_teto_de_meses_interrompe_a_transicao_para_quitado():
    resultado = projecao_amortizacao(100000.0, 1.0, 1100.0, max_meses=12)
    assert resultado["quita"] is False
    assert "não quita em 12 meses" in resultado["motivo"]


def test_taxa_zero_quita_em_divisao_exata():
    resultado = projecao_amortizacao(1200.0, 0.0, 100.0)
    assert resultado["quita"] is True
    assert resultado["meses"] == 12
    assert resultado["juros_pagos"] == 0

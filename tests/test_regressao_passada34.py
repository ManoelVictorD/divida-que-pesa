"""Regressão nomeada — auditoria quíntupla 17/12/2026, passadas 3/4 (5.1):
fonte oficial com URL primária, FATOS com cross-check contra as séries
(divergência reprova) e rótulo de fonte honesto (estudo de terceiros
não sustenta série "oficial").
"""

import copy
from datetime import date

import pytest

from divida_que_pesa.build import carregar
from divida_que_pesa.finance import FATOS, conferir_fatos
from divida_que_pesa.validate import ErroValidacao, validar_fontes, validar_series


def test_regressao_5_1_fontes_com_url_primaria_e_rotulo_honesto():
    dados = carregar()
    fontes = dados["fontes"]
    assert fontes["peic-cnc"]["tipo"] == "oficial"
    assert fontes["peic-cnc"]["url"].startswith("https://portaldocomercio.org.br/")
    # Estudo de terceiros: tipo e natureza rebaixados, nunca "oficial".
    assert fontes["estudo-bcb-pnad"]["tipo"] == "referencia_geral"
    assert fontes["estudo-bcb-pnad"]["url"].startswith("https://")
    naturezas = {s["serie"]: s["natureza"] for s in dados["series"]}
    assert naturezas["peic_endividadas"] == "oficial"
    assert naturezas["juros_sobre_renda"] == "registrada"
    assert naturezas["inadimplencia_credito_livre"] == "registrada"
    assert all(s["fonte_id"] and fontes[s["fonte_id"]]["url"] for s in dados["series"])


def test_regressao_5_1_fatos_cross_check_reprova_divergencia():
    dados = carregar()
    assert conferir_fatos(dados["series"])["divergencias"] == 0
    series = copy.deepcopy(dados["series"])
    series[0]["valor_pct"] = 50.0  # editar um lado só deriva: reprova
    with pytest.raises(ValueError, match="divergem"):
        conferir_fatos(series)
    fatos = dict(FATOS, juros_sobre_renda_pct=9.99)
    with pytest.raises(ValueError, match="divergem"):
        conferir_fatos(dados["series"], fatos)


def test_regressao_5_1_oficial_exige_fonte_oficial_com_url():
    with pytest.raises(ErroValidacao):
        validar_fontes(
            [
                {
                    "fonte_id": "fonte-x",
                    "nome": "n",
                    "tipo": "oficial",
                    "url": "",
                    "data_acesso": "2026-12-17",
                    "nota": "n",
                }
            ]
        )
    dados = carregar()
    serie = dict(dados["series"][2], natureza="oficial", valor_pct="11.01")  # estudo de terceiros
    with pytest.raises(ErroValidacao, match="oficial"):
        validar_series([serie], dados["fontes"], hoje=date(2026, 12, 17))


def test_regressao_5_1_referencia_e_validade_estritas():
    dados = carregar()
    base = dict(dados["series"][0], valor_pct="81.8")
    for mudanca in (
        {"referencia": "2026-13"},
        {"data_fonte": "2027-06-01"},
        {"validade_ate": "2030-01-31"},
        {"valor_pct": "1e2"},
        {"valor_pct": "8_1.8"},
    ):
        with pytest.raises(ErroValidacao):
            validar_series([{**base, **mudanca}], dados["fontes"], hoje=date(2026, 12, 17))

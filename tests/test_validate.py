from datetime import date

import pytest

from divida_que_pesa.build import COLUNAS, RAW, carregar
from divida_que_pesa.validate import ErroValidacao, ler_csv, validar_modalidades, validar_series

FONTES = {
    "peic-cnc": {"tipo": "oficial", "url": "https://portaldocomercio.org.br/peic"},
    "estudo-bcb-pnad": {
        "tipo": "referencia_geral",
        "url": "https://cnassociados.com.br/estudos-e-indicadores/",
    },
}
SERIE_OK = {
    "serie": "peic_endividadas",
    "rotulo": "x",
    "referencia": "2026-11",
    "valor_pct": "81.8",
    "natureza": "oficial",
    "fonte_id": "peic-cnc",
    "data_fonte": "2026-12-15",
    "validade_ate": "2027-01-31",
    "nota": "n",
}


def test_dataset_real_valido():
    dados = carregar()
    assert len(dados["series"]) == 4
    assert sum(1 for s in dados["series"] if s["natureza"] == "projecao") == 1
    assert all(m["taxa_mensal_pct"] is None for m in dados["modalidades"])
    assert len(dados["a_verificar"]) >= 5


def test_serie_oficial_sem_fonte_reprova():
    with pytest.raises(ErroValidacao):
        validar_series([{**SERIE_OK, "fonte_id": "inventada"}], FONTES)


def test_serie_sem_validade_ou_vencida_marcada():
    with pytest.raises(ErroValidacao):
        validar_series([{**SERIE_OK, "validade_ate": "2026-01-01"}], FONTES)
    saida = validar_series([SERIE_OK], FONTES, hoje=date(2027, 6, 1))
    assert saida[0]["vencida"] is True


def test_projecao_nunca_oficial():
    saida = validar_series([{**SERIE_OK, "natureza": "projecao", "valor_pct": "82.0"}], FONTES)
    assert saida[0]["natureza"] == "projecao"
    with pytest.raises(ErroValidacao):
        validar_series([{**SERIE_OK, "natureza": "chute"}], FONTES)


def _modalidades():
    return ler_csv(RAW / "modalidades.csv", COLUNAS["modalidades.csv"])


def test_modalidade_a_verificar_nao_afirma_taxa():
    linhas = _modalidades()
    linhas[0]["taxa_mensal_pct"] = "15.0"
    with pytest.raises(ErroValidacao):
        validar_modalidades(linhas, FONTES)


def test_modalidade_oficial_exige_fonte_e_data():
    linhas = _modalidades()
    linhas[0].update(status="oficial", taxa_mensal_pct="15.0")
    with pytest.raises(ErroValidacao):
        validar_modalidades(linhas, FONTES)
    linhas[0].update(fonte_id="peic-cnc", data_fonte="2026-12-09")
    saida = validar_modalidades(linhas, FONTES)
    assert saida[0]["taxa_mensal_pct"] == 15.0


def test_csv_formula_e_cabecalho(tmp_path):
    ruim = tmp_path / "x.csv"
    ruim.write_text("a,b\n=cmd,1\n", encoding="utf-8")
    with pytest.raises(ErroValidacao):
        ler_csv(ruim, ["a", "b"])
    with pytest.raises(ErroValidacao):
        ler_csv(ruim, ["a", "c"])


def test_frescor_por_serie():
    dados = carregar()
    for serie in dados["series"]:
        assert serie["validade_ate"] >= "2027-01-31"
        assert serie["data_fonte"] <= "2026-12-17"


def test_validacoes_extras():
    from divida_que_pesa.validate import (
        validar_a_verificar,
        validar_cenarios,
        validar_fontes,
        validar_parametros,
    )

    with pytest.raises(ErroValidacao):
        validar_fontes([])
    with pytest.raises(ErroValidacao):
        validar_fontes(
            [
                {
                    "fonte_id": "x",
                    "nome": "n",
                    "tipo": "oficial",
                    "url": "",
                    "data_acesso": "2026-12-17",
                    "nota": "n",
                }
            ]
        )
    with pytest.raises(ErroValidacao):
        validar_fontes(
            [
                {
                    "fonte_id": "fonte-ok",
                    "nome": "n",
                    "tipo": "oficial",
                    "url": "http://inseguro",
                    "data_acesso": "2026-12-17",
                    "nota": "n",
                }
            ]
        )
    with pytest.raises(ErroValidacao):
        validar_parametros([{"chave": "a", "valor": "1", "nota": "n"}])
    with pytest.raises(ErroValidacao):
        validar_a_verificar([])
    cenario = {
        "rotulo": "Família real",
        "renda_mensal": "3000",
        "saldo_cartao": "0",
        "taxa_cartao_pct": "0",
        "saldo_consignado": "0",
        "taxa_consignado_pct": "0",
        "saldo_pessoal": "0",
        "taxa_pessoal_pct": "0",
    }
    with pytest.raises(ErroValidacao):
        validar_cenarios([cenario] * 4)

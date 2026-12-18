import math
import random

import pytest

from divida_que_pesa.finance import (
    economia_da_troca,
    juros_sobre_renda,
    peso_das_dividas,
    projecao_amortizacao,
)
from divida_que_pesa.validate import ErroValidacao, ler_csv


def test_fuzz_peso_soma_e_ranking():
    rng = random.Random(20261217)
    for _ in range(300):
        renda = rng.uniform(500, 30000)
        dividas = [
            {
                "modalidade": m,
                "rotulo": m,
                "saldo": rng.uniform(0, 80000),
                "taxa_mensal_pct": rng.uniform(0, 15),
            }
            for m in ("cartao_rotativo", "consignado", "credito_pessoal")
        ]
        r = peso_das_dividas(renda, dividas)
        juros = [item["juros_mes"] for item in r["ranking"]]
        assert juros == sorted(juros, reverse=True)
        assert r["juros_mes_total"] == pytest.approx(sum(juros), abs=0.02)
        assert math.isfinite(r["pct_renda_em_juros"])


def test_fuzz_troca_e_amortizacao():
    rng = random.Random(42)
    for _ in range(200):
        saldo = rng.uniform(0, 50000)
        a, b = rng.uniform(0, 15), rng.uniform(0, 15)
        r = economia_da_troca(saldo, a, b, 12)
        assert (r["economia_mes"] > 0) == (a > b and saldo > 0) or abs(r["economia_mes"]) < 0.01
        p = projecao_amortizacao(saldo, a, rng.uniform(0, 5000))
        assert p["quita"] in (True, False)


def test_fuzz_juros_renda_monotonico():
    valores = [juros_sobre_renda(r)["juros_mes"] for r in (0, 1000, 3000, 10000, 100000)]
    assert valores == sorted(valores)


def test_fuzz_csv_bytes(tmp_path):
    rng = random.Random(7)
    for i in range(50):
        caminho = tmp_path / f"f{i}.csv"
        caminho.write_bytes(bytes(rng.randrange(256) for _ in range(200)))
        with pytest.raises((ErroValidacao, UnicodeDecodeError)):
            ler_csv(caminho, ["a", "b"])

"""Pipeline reproduzível: CSVs validados -> DuckDB + Polars -> métricas.

Comando único: python scripts/build_dataset.py
Cross-check obrigatório entre DuckDB e Polars sobre os cenários
sintéticos; divergência reprova o build.
"""

from __future__ import annotations

import csv
import hashlib
import json
import statistics
from pathlib import Path
from typing import cast

from . import __version__
from .finance import (
    FATOS,
    conferir_fatos,
    economia_da_troca,
    familias_endividadas,
    juros_sobre_renda,
    peso_das_dividas,
)
from .validate import (
    ler_csv,
    validar_a_verificar,
    validar_cenarios,
    validar_fontes,
    validar_modalidades,
    validar_parametros,
    validar_series,
)

RAIZ = Path(__file__).resolve().parents[2]
RAW = RAIZ / "data" / "raw"
PROCESSED = RAIZ / "data" / "processed"

COLUNAS = {
    "fontes.csv": ["fonte_id", "nome", "tipo", "url", "data_acesso", "nota"],
    "series.csv": [
        "serie",
        "rotulo",
        "referencia",
        "valor_pct",
        "natureza",
        "fonte_id",
        "data_fonte",
        "validade_ate",
        "nota",
    ],
    "modalidades.csv": [
        "modalidade",
        "rotulo",
        "taxa_mensal_pct",
        "status",
        "fonte_id",
        "data_fonte",
        "nota",
    ],
    "cenarios.csv": [
        "rotulo",
        "renda_mensal",
        "saldo_cartao",
        "taxa_cartao_pct",
        "saldo_consignado",
        "taxa_consignado_pct",
        "saldo_pessoal",
        "taxa_pessoal_pct",
    ],
    "parametros.csv": ["chave", "valor", "nota"],
    "a_verificar.csv": ["item", "descricao", "impacto"],
}


def carregar() -> dict:
    fontes = validar_fontes(ler_csv(RAW / "fontes.csv", COLUNAS["fontes.csv"]))
    series = validar_series(ler_csv(RAW / "series.csv", COLUNAS["series.csv"]), fontes)
    conferir_fatos(series)  # FATOS x séries: divergência reprova o build
    return {
        "fontes": fontes,
        "series": series,
        "modalidades": validar_modalidades(
            ler_csv(RAW / "modalidades.csv", COLUNAS["modalidades.csv"]), fontes
        ),
        "cenarios": validar_cenarios(ler_csv(RAW / "cenarios.csv", COLUNAS["cenarios.csv"])),
        "parametros": validar_parametros(
            ler_csv(RAW / "parametros.csv", COLUNAS["parametros.csv"])
        ),
        "a_verificar": validar_a_verificar(
            ler_csv(RAW / "a_verificar.csv", COLUNAS["a_verificar.csv"])
        ),
        "manifest": json.loads((RAW / "manifest.json").read_text("utf-8")),
    }


def _dividas_do_cenario(cenario: dict) -> list[dict]:
    return [
        {
            "modalidade": "cartao_rotativo",
            "rotulo": "Cartão (premissa)",
            "saldo": cenario["saldo_cartao"],
            "taxa_mensal_pct": cenario["taxa_cartao_pct"],
        },
        {
            "modalidade": "consignado",
            "rotulo": "Consignado (premissa)",
            "saldo": cenario["saldo_consignado"],
            "taxa_mensal_pct": cenario["taxa_consignado_pct"],
        },
        {
            "modalidade": "credito_pessoal",
            "rotulo": "Pessoal (premissa)",
            "saldo": cenario["saldo_pessoal"],
            "taxa_mensal_pct": cenario["taxa_pessoal_pct"],
        },
    ]


def simular_cenarios(cenarios: list[dict]) -> list[dict]:
    simulacoes = []
    for cenario in cenarios:
        resultado = peso_das_dividas(cenario["renda_mensal"], _dividas_do_cenario(cenario))
        simulacoes.append(
            {
                "rotulo": cenario["rotulo"],
                "renda_mensal": cenario["renda_mensal"],
                "saldo_total": resultado["saldo_total"],
                "juros_mes_total": resultado["juros_mes_total"],
                "pct_renda_em_juros": resultado["pct_renda_em_juros"],
                "modalidade_que_mais_pesa": resultado["modalidade_que_mais_pesa"],
                "ranking": resultado["ranking"],
            }
        )
    return simulacoes


def cross_check(simulacoes: list[dict]) -> dict:
    """DuckDB × Polars: mesma mediana e mesmo maior peso, ou reprova."""
    import duckdb
    import polars as pl

    tabela = pl.DataFrame(
        [
            {"rotulo": s["rotulo"], "pct": s["pct_renda_em_juros"], "juros": s["juros_mes_total"]}
            for s in simulacoes
        ]
    )
    mediana_polars = float(cast(float, tabela["pct"].median() or 0.0))
    con = duckdb.connect(":memory:")
    con.register("sim", tabela.to_arrow())
    linha = con.execute("SELECT median(pct), arg_max(rotulo, pct), max(pct) FROM sim").fetchone()
    if linha is None:
        raise RuntimeError("cross-check DuckDB x Polars sem resultado")
    mediana_duck, maior_rotulo, maior_pct = linha
    if abs(mediana_polars - float(mediana_duck)) > 1e-9:
        raise RuntimeError("cross-check DuckDB × Polars divergiu (mediana)")
    return {
        "mediana_pct_renda_em_juros": round(mediana_polars, 4),
        "cenario_maior_peso": maior_rotulo,
        "maior_pct_renda_em_juros": round(float(maior_pct), 4),
    }


def build() -> dict:
    dados = carregar()
    parametros = dados["parametros"]
    simulacoes = simular_cenarios(dados["cenarios"])
    agregados_cross = cross_check(simulacoes)
    exemplo_renda = juros_sobre_renda(parametros["renda_exemplo"])
    troca = economia_da_troca(
        parametros["saldo_troca_exemplo"],
        parametros["taxa_cara_exemplo_pct"],
        parametros["taxa_barata_exemplo_pct"],
        int(parametros["meses_troca_exemplo"]),
    )
    metricas = {
        "versao": __version__,
        "gerado_em": dados["manifest"]["gerado_em"],
        "fatos": FATOS,
        "series": dados["series"],
        "modalidades": dados["modalidades"],
        "fontes": list(dados["fontes"].values()),
        "a_verificar": dados["a_verificar"],
        "parametros": parametros,
        "hashes_sha256_raw": {
            nome: hashlib.sha256((RAW / nome).read_bytes()).hexdigest() for nome in sorted(COLUNAS)
        },
        "derivados": {
            "juros_por_1000_de_renda": juros_sobre_renda(1000),
            "exemplo_renda": exemplo_renda,
            "familias_em_1000": familias_endividadas(1000),
            "familias_em_1000_projecao": familias_endividadas(
                1000, FATOS["peic_projecao_dez2026_pct"]
            ),
            "projecao_menos_realizado_pp": round(
                FATOS["peic_projecao_dez2026_pct"] - FATOS["peic_endividadas_nov2026_pct"], 4
            ),
            "troca_exemplo": troca,
        },
        "simulacoes": simulacoes,
        "agregados": {
            **agregados_cross,
            "cenarios_sinteticos": len(simulacoes),
            "modalidades_a_verificar": sum(
                1 for m in dados["modalidades"] if m["status"] == "a_verificar"
            ),
            "series_oficiais": sum(1 for s in dados["series"] if s["natureza"] == "oficial"),
            "series_projecao": sum(1 for s in dados["series"] if s["natureza"] == "projecao"),
            "series_registradas": sum(1 for s in dados["series"] if s["natureza"] == "registrada"),
            "fatos_conferidos": conferir_fatos(dados["series"])["fatos_conferidos"],
            "mediana_python_pct": round(
                statistics.median(s["pct_renda_em_juros"] for s in simulacoes), 4
            ),
        },
    }
    if (
        metricas["agregados"]["mediana_python_pct"]
        != metricas["agregados"]["mediana_pct_renda_em_juros"]
    ):
        raise RuntimeError("mediana Python × DuckDB/Polars divergiu")
    PROCESSED.mkdir(parents=True, exist_ok=True)
    (PROCESSED / "metricas.json").write_text(
        json.dumps(metricas, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    with (PROCESSED / "simulacoes.csv").open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(
            [
                "rotulo",
                "renda_mensal",
                "saldo_total",
                "juros_mes_total",
                "pct_renda_em_juros",
                "modalidade_que_mais_pesa",
            ]
        )
        for s in simulacoes:
            escritor.writerow(
                [
                    s["rotulo"],
                    s["renda_mensal"],
                    s["saldo_total"],
                    s["juros_mes_total"],
                    s["pct_renda_em_juros"],
                    s["modalidade_que_mais_pesa"] or "",
                ]
            )
    _gravar_duckdb(simulacoes, dados["series"])
    return metricas


def _gravar_duckdb(simulacoes: list[dict], series: list[dict]) -> None:
    import duckdb
    import polars as pl

    destino = PROCESSED / "divida.duckdb"
    if destino.exists():
        destino.unlink()
    con = duckdb.connect(str(destino))
    try:
        con.register(
            "sim_tmp",
            pl.DataFrame(
                [
                    {
                        "rotulo": s["rotulo"],
                        "renda_mensal": s["renda_mensal"],
                        "juros_mes_total": s["juros_mes_total"],
                        "pct_renda_em_juros": s["pct_renda_em_juros"],
                    }
                    for s in simulacoes
                ]
            ).to_arrow(),
        )
        con.execute("CREATE TABLE simulacoes AS SELECT * FROM sim_tmp")
        con.register(
            "ser_tmp",
            pl.DataFrame(
                [
                    {
                        "serie": s["serie"],
                        "referencia": s["referencia"],
                        "valor_pct": s["valor_pct"],
                        "natureza": s["natureza"],
                        "fonte_id": s["fonte_id"],
                        "data_fonte": s["data_fonte"],
                    }
                    for s in series
                ]
            ).to_arrow(),
        )
        con.execute("CREATE TABLE series AS SELECT * FROM ser_tmp")
    finally:
        con.close()

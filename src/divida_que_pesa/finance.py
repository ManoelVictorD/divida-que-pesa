"""Núcleo financeiro do Dívida que Pesa.

Fatos registrados com fonte e data (curadoria de 17/12/2026):
- Peic/CNC: 81,8% das famílias endividadas em novembro/2026, com
  projeção de 82% para dezembro/2026 (projeção, nunca fato realizado).
- Estudo com séries do BCB e da PNAD, publicado em 06/12/2026: juros
  consumindo 11,01% da renda das famílias, recorde da série desde 2005.
- Inadimplência do crédito livre em 8,20% em outubro/2026, recorde
  desde 2011 (mesmo estudo).

Taxa por modalidade (cartão, consignado, pessoal...) NÃO entra como
fato neste dataset: sem fonte confirmada na curadoria, a modalidade
nasce "a verificar" e a taxa é premissa editável de quem simula.
"""

from __future__ import annotations

import math
from typing import Any

FATOS = {
    "peic_endividadas_nov2026_pct": 81.8,
    "peic_projecao_dez2026_pct": 82.0,
    "juros_sobre_renda_pct": 11.01,
    "inadimplencia_credito_livre_out2026_pct": 8.20,
}

# Cada fato aponta para a série (serie, referencia) que o sustenta.
# conferir_fatos reprova divergência FATOS x series.csv: editar um
# lado só nunca deriva em silêncio (auditoria 17/12, achado 5.1).
FATOS_SERIES = {
    "peic_endividadas_nov2026_pct": ("peic_endividadas", "2026-11"),
    "peic_projecao_dez2026_pct": ("peic_projecao", "2026-12"),
    "juros_sobre_renda_pct": ("juros_sobre_renda", "2026-09"),
    "inadimplencia_credito_livre_out2026_pct": ("inadimplencia_credito_livre", "2026-10"),
}


def conferir_fatos(series, fatos=None) -> dict:
    """Cross-check FATOS contra as séries validadas; divergência reprova."""
    fatos = FATOS if fatos is None else fatos
    por_chave = {(s["serie"], s["referencia"]): s["valor_pct"] for s in series}
    divergencias = []
    for fato, chave in FATOS_SERIES.items():
        if chave not in por_chave:
            divergencias.append(f"{fato}: série {chave} ausente")
        elif abs(float(fatos[fato]) - float(por_chave[chave])) > 1e-9:
            divergencias.append(f"{fato}={fatos[fato]} diverge da série {chave}={por_chave[chave]}")
    if divergencias:
        raise ValueError("FATOS x séries divergem: " + "; ".join(divergencias))
    return {"fatos_conferidos": len(FATOS_SERIES), "divergencias": 0}


MODALIDADES = (
    "cartao_rotativo",
    "cartao_parcelado",
    "cheque_especial",
    "credito_pessoal",
    "consignado",
    "financiamento",
)

MAX_VALOR = 100_000_000.0
MAX_TAXA_MENSAL_PCT = 100.0


def _numero(valor, nome: str, minimo: float = 0.0, maximo: float = MAX_VALOR) -> float:
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"{nome} deve ser número")
    numero = float(valor)
    if not math.isfinite(numero) or not minimo <= numero <= maximo:
        raise ValueError(f"{nome} fora de [{minimo}, {maximo}]: {valor!r}")
    return numero


def formatar_brl(valor) -> str:
    numero = _numero(valor, "valor", -MAX_VALOR, MAX_VALOR)
    sinal = "-" if numero < 0 else ""
    texto = f"{abs(numero):,.2f}".replace(",", "X").replace(".", ",")
    return f"{sinal}R$ " + texto.replace("X", ".")


def formatar_pct(valor, casas: int = 2) -> str:
    numero = _numero(valor, "percentual", -1000, 1000)
    return f"{numero:.{casas}f}".replace(".", ",") + "%"


def juros_sobre_renda(renda_mensal, pct: float = FATOS["juros_sobre_renda_pct"]):
    """Quanto os juros comem de uma renda, no percentual registrado."""
    renda = _numero(renda_mensal, "renda_mensal")
    percentual = _numero(pct, "pct", 0, 100)
    juros_mes = round(renda * percentual / 100, 2)
    return {
        "renda_mensal": renda,
        "pct_renda": percentual,
        "juros_mes": juros_mes,
        "juros_12_meses": round(juros_mes * 12, 2),
        "sobra_mes": round(renda - juros_mes, 2),
    }


def familias_endividadas(total_familias, pct: float = FATOS["peic_endividadas_nov2026_pct"]):
    total = _numero(total_familias, "total_familias")
    percentual = _numero(pct, "pct", 0, 100)
    return {
        "total_familias": total,
        "pct_endividadas": percentual,
        "familias_endividadas": round(total * percentual / 100, 2),
        "familias_sem_divida": round(total * (100 - percentual) / 100, 2),
    }


def taxa_efetiva_anual(taxa_mensal_pct) -> float:
    taxa = _numero(taxa_mensal_pct, "taxa_mensal_pct", 0, MAX_TAXA_MENSAL_PCT)
    return round(((1 + taxa / 100) ** 12 - 1) * 100, 4)


def peso_das_dividas(renda_mensal, dividas) -> dict:
    """Ranking de peso: juros por mês de cada dívida e fatia da renda.

    `dividas`: iterável de dicts {modalidade, rotulo, saldo,
    taxa_mensal_pct}. Saldo ou taxa zerados entram no ranking com
    juros zero (estado vazio honesto, sem sumir da tabela).
    """
    renda = _numero(renda_mensal, "renda_mensal")
    if renda <= 0:
        raise ValueError("renda_mensal deve ser maior que zero")
    linhas: list[dict[str, Any]] = []
    vistos: set[str] = set()
    for divida in dividas:
        if not isinstance(divida, dict):
            raise ValueError("cada dívida deve ser um dict")
        modalidade = str(divida.get("modalidade", "")).strip()
        rotulo = str(divida.get("rotulo", modalidade)).strip()[:80]
        if not modalidade or modalidade in vistos:
            raise ValueError(f"modalidade inválida ou duplicada: {modalidade!r}")
        vistos.add(modalidade)
        saldo = _numero(divida.get("saldo", 0), "saldo")
        taxa = _numero(divida.get("taxa_mensal_pct", 0), "taxa_mensal_pct", 0, MAX_TAXA_MENSAL_PCT)
        juros_mes = round(saldo * taxa / 100, 2)
        linhas.append(
            {
                "modalidade": modalidade,
                "rotulo": rotulo or modalidade,
                "saldo": saldo,
                "taxa_mensal_pct": taxa,
                "taxa_efetiva_anual_pct": taxa_efetiva_anual(taxa),
                "juros_mes": juros_mes,
                "juros_12_meses": round(juros_mes * 12, 2),
                "pct_da_renda": round(juros_mes / renda * 100, 4),
                "juros_por_1000_renda": round(juros_mes / renda * 1000, 2),
            }
        )
    if not linhas:
        raise ValueError("informe ao menos uma dívida")
    total_juros = round(sum(float(linha["juros_mes"]) for linha in linhas), 2)
    for linha in linhas:
        linha["pct_dos_juros"] = (
            round(float(linha["juros_mes"]) / total_juros * 100, 4) if total_juros > 0 else 0.0
        )
    ranking = sorted(
        linhas, key=lambda linha: (-float(linha["juros_mes"]), str(linha["modalidade"]))
    )
    return {
        "renda_mensal": renda,
        "saldo_total": round(sum(float(linha["saldo"]) for linha in linhas), 2),
        "juros_mes_total": total_juros,
        "juros_12_meses_total": round(total_juros * 12, 2),
        "pct_renda_em_juros": round(total_juros / renda * 100, 4),
        "referencia_juros_renda_pct": FATOS["juros_sobre_renda_pct"],
        "diferenca_para_referencia_pp": round(
            total_juros / renda * 100 - FATOS["juros_sobre_renda_pct"], 4
        ),
        "ranking": ranking,
        "modalidade_que_mais_pesa": ranking[0]["modalidade"] if total_juros > 0 else None,
    }


def economia_da_troca(saldo, taxa_atual_pct, taxa_nova_pct, meses=12) -> dict:
    """Trocar dívida cara por barata: economia de juros no horizonte.

    Modelo declarado: saldo constante no horizonte (sem amortização),
    juros simples mês a mês sobre o saldo — serve para comparar taxas,
    não é proposta de crédito nem promessa de portabilidade.
    """
    valor = _numero(saldo, "saldo")
    atual = _numero(taxa_atual_pct, "taxa_atual_pct", 0, MAX_TAXA_MENSAL_PCT)
    nova = _numero(taxa_nova_pct, "taxa_nova_pct", 0, MAX_TAXA_MENSAL_PCT)
    horizonte = _numero(meses, "meses", 1, 360)
    if horizonte != int(horizonte):
        raise ValueError("meses deve ser inteiro")
    juros_atual_mes = round(valor * atual / 100, 2)
    juros_novo_mes = round(valor * nova / 100, 2)
    economia_mes = round(juros_atual_mes - juros_novo_mes, 2)
    return {
        "saldo": valor,
        "taxa_atual_pct": atual,
        "taxa_nova_pct": nova,
        "meses": int(horizonte),
        "juros_atual_mes": juros_atual_mes,
        "juros_novo_mes": juros_novo_mes,
        "economia_mes": economia_mes,
        "economia_no_horizonte": round(economia_mes * int(horizonte), 2),
        "troca_vale_a_pena": economia_mes > 0,
    }


def projecao_amortizacao(saldo, taxa_mensal_pct, pagamento_mensal, max_meses: int = 600) -> dict:
    """Meses até quitar pagando um valor fixo (juros sobre o saldo)."""
    valor = _numero(saldo, "saldo")
    taxa = _numero(taxa_mensal_pct, "taxa_mensal_pct", 0, MAX_TAXA_MENSAL_PCT)
    pagamento = _numero(pagamento_mensal, "pagamento_mensal")
    teto = _numero(max_meses, "max_meses", 1, 1200)
    if valor == 0:
        return {
            "quita": True,
            "meses": 0,
            "juros_pagos": 0.0,
            "total_pago": 0.0,
            "motivo": "sem saldo",
        }
    juros_primeiro_mes = valor * taxa / 100
    if pagamento <= juros_primeiro_mes:
        return {
            "quita": False,
            "meses": None,
            "juros_pagos": None,
            "total_pago": None,
            "motivo": "pagamento não cobre os juros do mês: a dívida não cai",
        }
    saldo_atual, juros_pagos, meses = valor, 0.0, 0
    while saldo_atual > 0.005 and meses < int(teto):
        juros = saldo_atual * taxa / 100
        juros_pagos += juros
        saldo_atual = saldo_atual + juros - pagamento
        meses += 1
    if saldo_atual > 0.005:
        return {
            "quita": False,
            "meses": None,
            "juros_pagos": round(juros_pagos, 2),
            "total_pago": None,
            "motivo": f"não quita em {int(teto)} meses",
        }
    return {
        "quita": True,
        "meses": meses,
        "juros_pagos": round(juros_pagos, 2),
        "total_pago": round(valor + juros_pagos, 2),
        "motivo": "quita com pagamento fixo",
    }


def exportar_texto(resultado: dict) -> str:
    linhas = [
        "Dívida que Pesa — peso dos juros na renda",
        f"Renda mensal: {formatar_brl(resultado['renda_mensal'])}",
        f"Juros por mês: {formatar_brl(resultado['juros_mes_total'])} "
        f"({formatar_pct(resultado['pct_renda_em_juros'])} da renda; "
        f"referência registrada: "
        f"{formatar_pct(resultado['referencia_juros_renda_pct'])} — "
        "estudo Costa Nova Associados com séries BCB/PNAD, 06/12/2026)",
    ]
    for linha in resultado["ranking"]:
        linhas.append(
            f"- {linha['rotulo']}: saldo {formatar_brl(linha['saldo'])}, "
            f"taxa {formatar_pct(linha['taxa_mensal_pct'])}/mês "
            f"(premissa de quem simula), juros "
            f"{formatar_brl(linha['juros_mes'])}/mês = "
            f"{formatar_pct(linha['pct_da_renda'])} da renda"
        )
    linhas.append(
        "Taxas por modalidade são premissas editáveis: nenhuma taxa "
        "oficial por modalidade é afirmada sem fonte e data."
    )
    return "\n".join(linhas) + "\n"

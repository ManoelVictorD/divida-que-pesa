"""Validação estrita dos CSVs de entrada (fuzz-friendly).

Travas centrais:
- Série "oficial" exige valor, fonte do tipo oficial com URL https
  primária, data da fonte e validade (frescor). Estudo de terceiros
  sustenta no máximo natureza "registrada"; projeção é natureza
  própria, nunca oficial.
- Modalidade só afirma taxa com status oficial + fonte + data; sem
  fonte confirmada, taxa vazia e status "a_verificar" — proibido
  inventar taxa média de modalidade.
"""
from __future__ import annotations

import csv
import re
from datetime import date
from pathlib import Path

from .finance import MODALIDADES

MAX_LINHAS = 100_000
MAX_CAMPO = 2_000


class ErroValidacao(ValueError):
    pass


def ler_csv(caminho: Path, colunas: list[str]) -> list[dict]:
    if caminho.stat().st_size > 5_000_000:
        raise ErroValidacao(f"{caminho.name}: arquivo grande demais")
    with caminho.open("rb") as arquivo:
        texto = arquivo.read(5_000_001)
    if len(texto) > 5_000_000:
        raise ErroValidacao(f"{caminho.name}: arquivo grande demais")
    try:
        decodificado = texto.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ErroValidacao(f"{caminho.name}: não é UTF-8") from exc
    if "\x00" in decodificado:
        raise ErroValidacao(f"{caminho.name}: contém NUL")
    leitor = csv.DictReader(decodificado.splitlines())
    if leitor.fieldnames != colunas:
        raise ErroValidacao(
            f"{caminho.name}: cabeçalho {leitor.fieldnames} != {colunas}")
    linhas = []
    for i, linha in enumerate(leitor, start=2):
        if i > MAX_LINHAS:
            raise ErroValidacao(f"{caminho.name}: linhas demais")
        if None in linha:
            raise ErroValidacao(f"{caminho.name}:{i}: colunas excedentes")
        for valor in linha.values():
            if not isinstance(valor, str) or len(valor) > MAX_CAMPO:
                raise ErroValidacao(f"{caminho.name}:{i}: campo inválido")
            aparado = valor.strip()
            if aparado[:1] in ("=", "+", "@") or (
                    aparado[:1] == "-"
                    and not re.fullmatch(r"-\d+(\.\d+)?", aparado)):
                raise ErroValidacao(f"{caminho.name}:{i}: fórmula suspeita")
        linhas.append({k: v.strip() for k, v in linha.items()})
    return linhas


def _data(valor: str, ctx: str) -> date:
    try:
        return date.fromisoformat(valor)
    except ValueError as exc:
        raise ErroValidacao(f"{ctx}: data inválida {valor!r}") from exc


def _numero(valor: str, ctx: str, minimo: float, maximo: float) -> float:
    if not isinstance(valor, str) or not re.fullmatch(r"-?\d+(\.\d+)?", valor):
        raise ErroValidacao(f"{ctx}: não numérico {valor!r}")
    try:
        numero = float(valor)
    except (TypeError, ValueError) as exc:
        raise ErroValidacao(f"{ctx}: não numérico {valor!r}") from exc
    if not minimo <= numero <= maximo:
        raise ErroValidacao(f"{ctx}: fora de [{minimo}, {maximo}]: {numero}")
    return numero


def validar_fontes(linhas: list[dict]) -> dict[str, dict]:
    fontes = {}
    for linha in linhas:
        fid = linha["fonte_id"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,60}", fid):
            raise ErroValidacao(f"fonte_id inválido: {fid!r}")
        if fid in fontes:
            raise ErroValidacao(f"fonte duplicada: {fid}")
        if linha["url"] and not linha["url"].startswith("https://"):
            raise ErroValidacao(f"{fid}: URL não é https")
        if linha["tipo"] == "oficial" and not linha["url"].startswith("https://"):
            raise ErroValidacao(f"{fid}: fonte oficial exige URL primária https")
        _data(linha["data_acesso"], fid)
        if linha["tipo"] not in {"oficial", "premissa_aprovada",
                                 "referencia_geral"}:
            raise ErroValidacao(f"{fid}: tipo inválido {linha['tipo']!r}")
        if not linha["nome"] or not linha["nota"]:
            raise ErroValidacao(f"{fid}: nome/nota vazios")
        fontes[fid] = linha
    if not fontes:
        raise ErroValidacao("nenhuma fonte")
    return fontes


def validar_series(linhas: list[dict], fontes: dict,
                   hoje: date | None = None) -> list[dict]:
    hoje = hoje or date.today()
    vistos = set()
    saida = []
    for linha in linhas:
        chave = (linha["serie"], linha["referencia"])
        if chave in vistos:
            raise ErroValidacao(f"série duplicada: {chave}")
        vistos.add(chave)
        if not re.fullmatch(r"[a-z][a-z0-9_]{2,60}", linha["serie"]):
            raise ErroValidacao(f"série inválida: {linha['serie']!r}")
        if not re.fullmatch(r"\d{4}(-(0[1-9]|1[0-2]))?", linha["referencia"]):
            raise ErroValidacao(f"referência inválida: {linha['referencia']!r}")
        if linha["natureza"] not in {"oficial", "projecao", "registrada"}:
            raise ErroValidacao(f"{chave}: natureza inválida")
        valor = _numero(linha["valor_pct"], str(chave), 0, 100)
        if linha["fonte_id"] not in fontes:
            raise ErroValidacao(f"{chave}: sem fonte registrada")
        fonte = fontes[linha["fonte_id"]]
        if linha["natureza"] == "oficial" and (
                fonte.get("tipo") != "oficial"
                or not str(fonte.get("url", "")).startswith("https://")):
            raise ErroValidacao(
                f"{chave}: série oficial exige fonte oficial com URL primária")
        if linha["natureza"] in {"projecao", "registrada"} and not str(
                fonte.get("url", "")).startswith("https://"):
            raise ErroValidacao(f"{chave}: série sem URL de fonte registrada")
        data_fonte = _data(linha["data_fonte"], str(chave))
        validade = _data(linha["validade_ate"], str(chave))
        if data_fonte > hoje:
            raise ErroValidacao(f"{chave}: data_fonte no futuro")
        if validade < data_fonte:
            raise ErroValidacao(f"{chave}: validade antes da fonte")
        if (validade - data_fonte).days > 366:
            raise ErroValidacao(f"{chave}: validade longa demais (>366 dias)")
        if not linha["rotulo"] or not linha["nota"]:
            raise ErroValidacao(f"{chave}: rótulo/nota vazios")
        saida.append({**linha, "valor_pct": valor,
                      "vencida": validade < hoje})
    if not saida:
        raise ErroValidacao("nenhuma série")
    return saida


def validar_modalidades(linhas: list[dict], fontes: dict) -> list[dict]:
    vistos = set()
    saida = []
    for linha in linhas:
        modalidade = linha["modalidade"]
        if modalidade not in MODALIDADES or modalidade in vistos:
            raise ErroValidacao(f"modalidade inválida/duplicada: {modalidade!r}")
        vistos.add(modalidade)
        if not linha["rotulo"] or not linha["nota"]:
            raise ErroValidacao(f"{modalidade}: rótulo/nota vazios")
        if linha["status"] == "oficial":
            taxa = _numero(linha["taxa_mensal_pct"], modalidade, 0, 100)
            if linha["fonte_id"] not in fontes:
                raise ErroValidacao(f"{modalidade}: oficial sem fonte")
            fonte = fontes[linha["fonte_id"]]
            if fonte.get("tipo") != "oficial" or not str(
                    fonte.get("url", "")).startswith("https://"):
                raise ErroValidacao(
                    f"{modalidade}: oficial exige fonte oficial com URL primária")
            _data(linha["data_fonte"], modalidade)
        elif linha["status"] == "a_verificar":
            if linha["taxa_mensal_pct"] or linha["fonte_id"] or linha["data_fonte"]:
                raise ErroValidacao(
                    f"{modalidade}: a_verificar não pode afirmar taxa/fonte")
            taxa = None
        else:
            raise ErroValidacao(f"{modalidade}: status inválido")
        saida.append({**linha, "taxa_mensal_pct": taxa})
    if vistos != set(MODALIDADES):
        raise ErroValidacao(f"modalidades faltando: {set(MODALIDADES) - vistos}")
    return saida


def validar_cenarios(linhas: list[dict]) -> list[dict]:
    saida = []
    for linha in linhas:
        if "sintética" not in linha["rotulo"]:
            raise ErroValidacao("cenário deve se declarar sintético")
        item = {"rotulo": linha["rotulo"]}
        for campo in ("renda_mensal", "saldo_cartao", "saldo_consignado",
                      "saldo_pessoal"):
            item[campo] = _numero(linha[campo], campo, 0, 100_000_000)
        for campo in ("taxa_cartao_pct", "taxa_consignado_pct",
                      "taxa_pessoal_pct"):
            item[campo] = _numero(linha[campo], campo, 0, 100)
        if item["renda_mensal"] <= 0:
            raise ErroValidacao("cenário sem renda")
        saida.append(item)
    if len(saida) < 4:
        raise ErroValidacao("cenários sintéticos insuficientes")
    return saida


def validar_parametros(linhas: list[dict]) -> dict[str, float]:
    parametros = {}
    for linha in linhas:
        chave = linha["chave"]
        if not re.fullmatch(r"[a-z][a-z0-9_]{2,60}", chave) or chave in parametros:
            raise ErroValidacao(f"parâmetro inválido/duplicado: {chave!r}")
        parametros[chave] = _numero(linha["valor"], chave, 0, 100_000_000)
        if not linha["nota"]:
            raise ErroValidacao(f"{chave}: sem nota de premissa")
    return parametros


def validar_a_verificar(linhas: list[dict]) -> list[dict]:
    for linha in linhas:
        if not all(linha[c] for c in ("item", "descricao", "impacto")):
            raise ErroValidacao("item a verificar incompleto")
    if not linhas:
        raise ErroValidacao("lacunas devem ser declaradas, não escondidas")
    return linhas

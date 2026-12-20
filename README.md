# Dívida que Pesa

![Captura da matéria de dados do Dívida que Pesa: manchete com 81,8% das famílias endividadas, cartões de indicadores e tabela de séries com fonte e data.](docs/captura-interface.png)

Captura real da interface, gerada localmente em 20/12/2026 a partir do código deste repositório.


**81,8% das famílias estavam endividadas em novembro/2026
(Peic/CNC), com projeção de recorde de 82% em dezembro. Os juros
consomem 11,01% da renda das famílias — recorde desde 2005 — e a
inadimplência do crédito livre chegou a 8,20% em outubro/2026,
recorde desde 2011 (estudo de terceiros com séries do BCB e da PNAD, natureza registrada,
06/12/2026). Numa renda de R$ 3.000, os juros são R$ 330,30/mês.
Aqui você descobre qual dívida pesa mais por real de renda — com
fonte e data em cada número.**

Demo: https://manoelvictord.github.io/divida-que-pesa/

## A dor

A manchete mostra o recorde, mas não mostra onde o peso está: qual
modalidade (cartão, consignado, pessoal) come mais renda por real
devido, e quanto se economiza trocando a dívida cara pela barata.
Sem cruzar Peic/CNC com as séries do BCB de forma reproduzível, a
orientação vira opinião.

Este projeto cruza: séries registradas com fonte, data e validade;
ranking de peso por modalidade com as taxas do seu contrato;
simulador de troca e de quitação; notebook e exportação.

## O que tem aqui (foto de 17/12/2026)

- **Matéria de dados interativa** na demo: manchete anotada,
  simulador de peso por modalidade, troca de dívida cara por barata,
  projeção de quitação e exportação CSV/JSON/texto no navegador,
  sem coleta.
- **Séries honestas**: 3 oficiais + 1 projeção, cada uma com fonte,
  data e validade de curadoria em `data/raw/series.csv`. Projeção
  nunca é tratada como fato realizado.
- **6 modalidades sem taxa afirmada**: taxa média oficial por
  modalidade não foi confirmada nesta curadoria, então nenhuma é
  inventada — a validação proíbe taxa sem fonte e data. No
  simulador, a taxa é premissa rotulada de quem usa.
- **8 famílias sintéticas declaradas** exercitando o ranking, com
  taxas ilustrativas.
- **6 lacunas fora da vitrine** em `data/raw/a_verificar.csv`.

### Achados registrados

| Fato | Número |
|---|---|
| Famílias endividadas, nov/2026 (Peic/CNC) | 81,8% (818 em cada 1.000) |
| Projeção Peic/CNC para dez/2026 | 82% (projeção, +0,2 p.p.) |
| Juros sobre a renda (estudo com séries BCB/PNAD, 06/12/2026, registrada) | 11,01% — recorde desde 2005 |
| Juros numa renda de R$ 3.000 | R$ 330,30/mês · R$ 3.963,60/ano |
| Inadimplência do crédito livre, out/2026 | 8,20% — recorde desde 2011 |
| Exemplo de troca R$ 5.000: 10,00%/mês → 2,00%/mês (premissas) | economia de R$ 400,00/mês |

- **Saldo grande nem sempre é o maior peso**: nos cenários
  sintéticos, o cartão com saldo menor e taxa maior pesa mais que o
  consignado com saldo maior — é a taxa × saldo que manda.
- **Pagamento que não cobre os juros nunca quita**: o simulador
  mostra esse estado em vez de prometer prazo.

## Como reproduzir

```bash
pip install -r requirements-dev.txt
python scripts/reproduzir.py   # valida, simula, DuckDB × Polars, gera tudo
python -m pytest -q            # suíte completa
```

Pipeline: `data/raw/*.csv` → validação de proveniência → DuckDB +
Polars com cross-check → `data/processed/metricas.json`,
`divida.duckdb`, relatório sem JS e dados da demo. Notebook em
`notebooks/divida-que-pesa.ipynb`.

## Estrutura

- `src/divida_que_pesa/` — núcleo financeiro, validação, build, relatório
- `data/raw/` — séries, fontes, modalidades, cenários, lacunas (proveniência)
- `docs/` — demo editorial no GitHub Pages + `DESIGN.md`, metodologia, fontes
- `report/` — relatório estático gerado, sem JavaScript
- `tests/` — finanças, validação, build, dashboard, fuzz, elevação, design

## Limites

Taxas por modalidade aguardam fonte oficial com data (ver
`data/raw/a_verificar.csv`). Tarifas, seguros e IOF não entram nas
contas declaradas. Nada aqui é recomendação de instituição nem
promessa de portabilidade.

## Segurança

Ver `SECURITY.md`, `THREAT-MODEL.md` e `INCIDENT-RESPONSE.md`. CI
bloqueante com Gitleaks, TruffleHog, pip-audit, Trivy, CodeQL,
zizmor, SBOM, axe e orçamento de performance; actions fixadas por
SHA com `actions.lock`.

- **Canary token (A49) plantado em 17/12/2026:** https://nb2f0juabe508gw4p0l9eykw5.canarytokens.com/ —
  tripwire de detecção (web bug, memo conforme o repositório); se
  alguém acessar, o alerta chega ao e-mail do mantenedor. Nunca
  acessada por nós; a trava `canary-trava` confere a presença aqui e
  no THREAT-MODEL sem acessar a URL.

## Licença

MIT — ver `LICENSE`.

## Como usar

```bash
python3 -m pip install -r requirements.txt  # quando houver
```

Testes: rode a suíte do repositório antes de qualquer mudança (comando no `package.json`/CI). Contribuição: veja `CONTRIBUTING.md`.

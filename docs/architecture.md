# Arquitetura — Dívida que Pesa

```
data/raw/*.csv ──validate.py──► build.py (DuckDB + Polars, cross-check)
                                     │
              ┌──────────────────────┼──────────────────────┐
     data/processed/metricas.json   report/index.html   docs/data.js
     data/processed/divida.duckdb   (sem JS)            docs/ (Pages)
     data/processed/simulacoes.csv
```

- `src/divida_que_pesa/finance.py` — núcleo puro: juros sobre a
  renda, peso por modalidade, economia da troca, amortização.
- `src/divida_que_pesa/validate.py` — travas de proveniência:
  oficial exige fonte+data+validade; modalidade sem fonte não afirma
  taxa; CSV com teto de tamanho, sem fórmula, sem NUL.
- `src/divida_que_pesa/build.py` — pipeline reproduzível com
  cross-check DuckDB × Polars; divergência reprova.
- `docs/` — demo estática no GitHub Pages (CSP via meta, sem
  `frame-ancestors`, frame-buster, console silencioso, sem
  innerHTML). Sem backend, sem coleta: tudo no navegador.
- Comando único: `python scripts/reproduzir.py`.

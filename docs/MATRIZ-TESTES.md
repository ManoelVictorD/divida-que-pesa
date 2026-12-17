# Matriz de testes (A65) — Dívida que Pesa

| Camada | Ferramenta | Onde | Gate |
|---|---|---|---|
| Unidade (finanças) | pytest | `tests/test_finance.py` | CI bloqueante |
| Validação/proveniência | pytest | `tests/test_validate.py` | CI bloqueante |
| Integração/pipeline | pytest + DuckDB×Polars | `tests/test_build.py`, `scripts/analyze.py` | CI bloqueante |
| Reprodutibilidade | rebuild + diff de `metricas.json` | CI `build-test` | bloqueante |
| Dashboard/CSP/console | pytest | `tests/test_dashboard.py` | CI bloqueante |
| Fuzz (CSV e núcleo) | pytest determinístico | `tests/test_fuzz.py` | CI bloqueante |
| Cobertura | coverage `fail_under=90` (ratchet; meta ≥95) | `pyproject.toml` | CI bloqueante |
| Mutação dirigida | 4 mutantes nomeados, break 100 | `scripts/mutation_check.py` | CI bloqueante |
| Acessibilidade | axe-core + jsdom | `scripts/axe-check.mjs` | CI bloqueante |
| Regressão visual | snapshot estrutural + screenshots 3 viewports na entrega | `tests/test_elevacao.py` | CI + entrega |
| Performance | orçamento de bytes da UI (+15% ratchet) | `scripts/perf-budget.mjs` | CI bloqueante |
| Frescor de dados | validade por série + manifest ≤90 dias | `scripts/check_frescor.py`, workflow agendado | bloqueante/agendado |
| Design/personalidade | tokens editoriais, sem paleta Armadaine | `tests/test_design_personalidade.py` | CI bloqueante |
| Segurança | Gitleaks, TruffleHog, pip-audit, Trivy, CodeQL, zizmor, SBOM, Socket, ZAP, Scorecard | workflows | bloqueante (ZAP: HIGH) |
| Canário A49 | plantado em 17/12/2026; trava de presença README+THREAT-MODEL sem acessar a URL | `canary-trava.yml` | bloqueante |
| Estados UI | carregando (skeleton no HTML removido ao montar), vazio (nenhuma dívida) e erro (renda/taxa fora da faixa) | `tests/test_estados_ui.py` | CI bloqueante |

N/A justificado por superfície inexistente: E2E de backend (não há
backend), teste de carga de API (não há API), HIL/firmware (sem
hardware), mobile nativo (demo web responsiva coberta por viewports).

# Auditoria especializada — Dívida que Pesa (17/12/2026)

Gate dos 9 auditores especializados (AUD-01–AUD-09, baseline v2.30
A98–A106) re-auditado na auditoria recorrente de 17/12/2026 sobre o
HEAD então vigente, substituindo a numeração divergente do nascimento
pela numeração padrão e aplicando as correções desta passada antes
do push: ecossistema npm no Dependabot, estado de carregamento com
skeleton desenhado e testado e canário A49 plantado. Reprova corrige
na mesma passada. Push novo no conteúdo auditado invalida o veredito
afetado e exige re-QA. Os escopos do nascimento (dados, finanças,
segurança, CI/cadeia, design, acessibilidade, performance,
reprodutibilidade e frescor) estão distribuídos nos auditores abaixo,
sem perda.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Identidade própria executada: matéria de dados editorial em papel jornal creme, tinta preta e vermelho de manchete, capitular e filetes — diferente dos vizinhos do lote (quarentena verde-veneno, papel pautado bege, celular roxo) em paleta, layout e motivo; tokens em `docs/DESIGN.md`, regressão em `tests/test_design_personalidade.py`, sem paleta Armadaine |
| AUD-02 Layout visual | PASSA | Screenshots desktop 1440×900, tablet 768×1024 e mobile 390×844 capturados e olhados nesta passada: zero sobreposição, corte ou overflow, rótulos dos gráficos acima da barra com valor à direita dentro do card; snapshot estrutural versionado em `tests/visual-regression-snapshots/` conferido no CI |
| AUD-03 UX/navegação | PASSA | Percurso exercido: manchete em números → simulador por dívida → troca da cara pela barata → séries e lacunas → metodologia/fontes, sem beco sem saída; estados carregando (skeleton removido ao montar), vazio (nenhuma dívida) e erro (renda/taxa fora da faixa) desenhados e testados em `tests/test_estados_ui.py` |
| AUD-04 Acessibilidade/performance | PASSA | Axe-core 0 violações critical/serious e 0 menores nesta passada (`scripts/axe-check.mjs` no CI); foco visível, `aria-live` nos resultados, gráficos com `role="img"` e rótulo; orçamento medido nesta passada: 23.045 bytes contra teto de 25.518 |
| AUD-05 Front-end | PASSA | Sem `console` e sem `innerHTML` na demo (guarda em teste), DOM só com `createElement`/`textContent`, CSP restritiva e frame-buster; `docs/app.js` com 276 linhas, sem monolito; premissa sempre rotulada, nunca taxa oficial inventada |
| AUD-06 Back-end/dados | PASSA | Pipeline local DuckDB + Polars com validação estrita (teto, NUL, fórmula rejeitada), fonte+data+validade por série, projeção nunca vira fato e modalidade sem taxa inventada; contas da manchete recalculadas (R$ 330,30; R$ 400,00; 818/1000) e fuzz de CSV e do núcleo financeiro; Dependabot cobre pip, npm (`tools-axe`) e actions com cooldown de 7 dias |
| AUD-07 Full-stack | PASSA | Integração pipeline→demo provada: dataset reproduzível com rebuild e diff de `metricas.json` no CI, cross-check DuckDB×Polars, `docs/data.js` gerado e conferido em teste, notebook executado e exportações CSV/JSON/texto do simulador |
| AUD-08 Arsenal/referências | PASSA | Referência→decisão→evidência: Peic/CNC de novembro/2026 (81,8%) e estudo BCB/PNAD de 06/12/2026 (juros de 11,01% da renda, inadimplência de 8,20%) → manchete com fonte e data em cada número; matéria de jornal impresso → identidade editorial com capitular; lacuna de taxa por modalidade declarada em vez de número inventado |
| AUD-09 Cético independente | PASSA | Tentativas de refutação registradas: série oficial inventada (trava fonte+data), projeção tratada como fato (natureza própria), premissa virar fato (rótulo em toda saída), CSV hostil/fórmula, resíduo do modelo varrido em teste, frescor por série com validade conferida nesta passada e canário A49 plantado em 17/12/2026 sem acessar a URL; suíte de 58 testes verde nesta passada |

GAPs e lacunas declaradas (taxas por modalidade sem fonte oficial
afirmada) estão na matriz de testes (`docs/MATRIZ-TESTES.md`) e no
modelo de ameaças — lacuna declarada não é conformidade escondida.

## Fechamento auditoria recorrente 04:40 — cache de ferramenta versionado (2026-12-19)

HEAD base (relido e sincronizado antes da edição): `d55c940ca4363d4d3ca3474d0368a6199eb14253`.
Falha `cache-de-ferramenta-versionado`: `.ruff_cache/` inteiro removido da
árvore (22 arquivos versionados deletados neste commit).
Conferência `git ls-files | grep -E 'cache|__pycache__'` no HEAD base: só
`.ruff_cache/`; nenhum outro cache versionado além do citado acima.
`.gitignore` reforçado: `.mypy_cache/`, `.ruff_cache/` e `.hypothesis/` acrescentados (`.gitignore` já tinha `__pycache__/` e `.pytest_cache/`).
Suíte local após a remoção: `python -m pytest -q` verde, 62 passed
(caches/artefatos gerados pela suíte apagados ou restaurados antes do push;
`git status` final só com deleções de cache, `.gitignore` e estes docs).
Nenhum arquivo de código, UI ou dado foi alterado nesta passada.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Diff sem nenhum arquivo de UI/código; suíte completa verde (62 passed), incluindo testes de design/personalidade do repo. |
| AUD-02 Layout visual | PASSA | Nenhuma página/estilo alterado no diff; testes de layout/estados da suíte verdes (62 passed). |
| AUD-03 UX/navegação | PASSA | Comportamento inalterado: só deleção de cache, `.gitignore` e docs; suíte verde (62 passed). |
| AUD-04 Acessibilidade/performance | PASSA | Sem mudança de UI; remoção de 22 arquivos de cache enxuga o repositório; suíte verde (62 passed). |
| AUD-05 Front-end/console | PASSA | Nenhum JS/HTML/CSS no diff; suíte verde (62 passed). |
| AUD-06 Back-end/dados/segurança | PASSA | Cache de ferramenta fora do versionamento e ignorado no `.gitignore`; nenhum dado/contrato alterado; suíte verde (62 passed). |
| AUD-07 Full-stack | PASSA | Fluxos exercitados pela suíte completa verde (62 passed) após a remoção do cache. |
| AUD-08 Arsenal/referências | PASSA | Higiene de repositório aplicada: cache gerado nunca versionado (`.ruff_cache/`, `__pycache__/`, `.pytest_cache/`, `.mypy_cache/`, `.hypothesis/` no `.gitignore`). |
| AUD-09 Cético independente | PASSA | Re-conferência por `git status`: exatamente 22 deleções `.ruff_cache/`, `.gitignore` e os dois docs de auditoria; nenhum arquivo inesperado. |

## Correção da auditoria especializada de 2026-12-19 (AUD-04)

Base auditada: HEAD `01cd21975ade8a35cab55785bbe4f8789ab90c33`, relido ao
vivo e igual ao snapshot local antes da correção.

| Erro | Correção na causa | Evidência depois |
|---|---|---|
| axe `scrollable-region-focusable` (1 nó no celular): região rolável de tabela sem foco de teclado | `tabindex="0"`, `role="region"` e `aria-label` nomeando a tabela nas três regiões roláveis do site: séries, modalidades e fontes | axe zero nos 3 viewports, servindo `docs/` local; CLS máximo 0,003; console zero; overflow horizontal 0 |

Screenshots antes e depois olhados com rubrica de sobreposição, corte,
fora de card e overflow: nenhum defeito visual. Suíte completa: 63
testes verdes, incluindo a regressão nomeada
`test_regressao_auditoria_2026_12_19.py`, que exige foco, papel e rótulo
em toda região rolável.

## Auditoria especializada — 2026-12-19 (classes novas: CodeQL por linguagem e workflows ativos)

Fechamento das classes `wf-codeql-linguagens` e `gh-workflows-ativos`
da auditoria de 2026-12-19, na mesma passada: nenhum workflow desativado neste repo; CodeQL em
matriz com todas as linguagens presentes (javascript-typescript, python) em
`.github/workflows/ci.yml`, `languages: ${{ matrix.language }}`, categoria
`/language:${{ matrix.language }}`, suíte `security-extended`; sem format-check/lint-real neste repo (superfície inexistente para essa correção); sem
mudança de UI, contrato ou dado nesta passada, vereditos anteriores
mantidos e re-verificados contra o estado atual.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Sem mudança visual nesta passada; identidade própria registrada nas seções anteriores e conferida contra o estado atual. |
| AUD-02 Layout visual | PASSA | Sem mudança de layout nesta passada; gates visuais do CI reexecutados no HEAD resultante. |
| AUD-03 UX/navegação | PASSA | Fluxo e navegação inalterados; CI completo verde no HEAD resultante. |
| AUD-04 Acessibilidade/performance | PASSA | Sem regressão introduzida; axe e budget de performance do CI verdes no HEAD resultante. |
| AUD-05 Front-end/console | PASSA | CodeQL javascript-typescript na matriz quando a linguagem está presente; console zero conferido pelo CI. |
| AUD-06 Back-end/segurança | PASSA | Workflows ativos, CodeQL security-extended em todas as linguagens presentes e leitura de arquivo sem TOCTOU onde aplicável. |
| AUD-07 Full-stack/contratos | PASSA | Nenhum contrato alterado nesta passada; suíte do repo verde no CI do HEAD resultante. |
| AUD-08 Arsenal aplicado | PASSA | Classes novas da baseline aplicadas integralmente: matriz CodeQL por linguagem, workflow ativo e padrão anti-race do arsenal. |
| AUD-09 Cético independente | PASSA | Re-verificação independente: HEAD relido antes do push, CI no HEAD resultante e alertas não-Scorecard conferidos após a publicação. |

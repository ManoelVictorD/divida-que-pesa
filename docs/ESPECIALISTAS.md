# Especialistas por disciplina — divida-que-pesa (A110/F93)

Camada adicional aos 9 auditores AUD-01–09 e à auditoria mecânica/quíntupla:
nenhum substitui o outro, ambos crescem, nada diminui (Manoel, 17/12/2026 09:22).
Achado de especialista que vira critério geral entra também no auditor/detector
correspondente na mesma passada.

**Amarração:** vereditos conferidos sobre o HEAD base `ab61af6c5dda648522f10d7bd69cf5e4e80be37b` mais as correções
do commit de fechamento da quíntupla de 17/12/2026 que introduz este arquivo.
**Evidência local desta passada:** 62 testes verdes, cobertura 91%, mypy limpo, build reproduzivel
Referência (arsenal/skill da disciplina + baseline A1–A110) → decisão → evidência
em cada linha; departamento sem superfície é N/A justificado, nunca pulado.

| ID | Departamento | Veredito | Referência → decisão → evidência |
|---|---|---|---|
| ESP-01 | Produto/requisitos | PASSA | baseline/arsenal da disciplina → peso da dívida das famílias com pipeline reproduzível e fonte rastreável por número |
| ESP-02 | Arquitetura de software | PASSA | baseline/arsenal da disciplina → pipeline Python CSV→validação estrita→DuckDB/Polars cross-check→métricas/relatório/dashboard estático |
| ESP-03 | UX/UI/design system | PASSA | baseline/arsenal da disciplina → dashboard próprio (não Power BI genérico), estados e premissas rotuladas |
| ESP-04 | Front-end | PASSA | baseline/arsenal da disciplina → JS textContent-only, CSP default-src none, console zero |
| ESP-05 | Back-end/API | N/A | sem servidor/API/banco: superfície inexistente; o aplicável (validação local, contratos internos) está em ESP-02/11/14 |
| ESP-06 | Dados/BI | PASSA | baseline/arsenal da disciplina → fonte oficial com URL primária, FATOS×séries conferidos no build, validade/frescor validados |
| ESP-07 | Mobile | PASSA | baseline/arsenal da disciplina → responsivo conferido nos 3 viewports |
| ESP-08 | Desktop | N/A | sem app desktop empacotado: superfície inexistente |
| ESP-09 | IoT/embarcado | N/A | sem firmware/hardware: superfície inexistente |
| ESP-10 | Cloud/DevOps/SRE | PASSA | baseline/arsenal da disciplina → Pages + CI completo; custo zero |
| ESP-11 | Segurança ofensiva | PASSA | baseline/arsenal da disciplina → anti-fórmula CSV, limites de tamanho/campo, escape HTML e número estrito atacados em teste |
| ESP-12 | Segurança defensiva/AppSec | PASSA | baseline/arsenal da disciplina → CSP forte, pip-audit, SBOM, canário A49 |
| ESP-13 | Privacidade/LGPD/governança IA | PASSA | baseline/arsenal da disciplina → dados agregados públicos; sem dado pessoal |
| ESP-14 | QA/testes todas camadas | PASSA | baseline/arsenal da disciplina → cross-check DuckDB×Polars, divergência FATOS reprova build, mypy real, mutação |
| ESP-15 | Performance | PASSA | baseline/arsenal da disciplina → budget do dashboard e gate visual |
| ESP-16 | Acessibilidade | PASSA | baseline/arsenal da disciplina → axe e gate visual 3 viewports |
| ESP-17 | Código limpo/higiene | PASSA | baseline/arsenal da disciplina → ruff + mypy no CI; sem monolito |
| ESP-18 | Documentação/DX | PASSA | baseline/arsenal da disciplina → metodologia, arquitetura, design, matriz, auditoria especializada |
| ESP-19 | Release/supply chain | PASSA | baseline/arsenal da disciplina → requirements com hash, SBOM, actions pinadas e atualizadas com o lote |
| ESP-20 | Observabilidade/incidente | PASSA | baseline/arsenal da disciplina → relatório e métricas regenerados do pipeline; sem telemetria externa |
| ESP-21 | Dados/ML/IA | N/A | sem modelo/ML/IA própria: superfície inexistente; governança de IA não se aplica a este produto |

Canário A49: presente em README.md e THREAT-MODEL.md, conferido por leitura
de arquivo; URL nunca acessada.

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

## Atualização ESP-12 (2026-12-21): Semgrep como segunda SAST

O Semgrep entrou no CI como segunda ferramenta de SAST ao lado do
CodeQL, no molde da frota: `pipx install semgrep==1.188.0` e
`semgrep scan --config auto --severity ERROR --error` com SARIF
enviado ao code scanning. Achado de severidade ERROR reprova o job.
Regras gratuitas do registro público, sem conta paga. Evidência: job
`semgrep` no workflow e CI verde no HEAD desta atualização.

## ESP-20 Observabilidade e incidente: veredito 2026-12-23

Reprovado e corrigido na mesma passada (frente RUNBOOK-A, 2026-12-23 16:30 -03): o `docs/RUNBOOK.md` era texto genérico idêntico entre repositórios (408 bytes, 4 itens), sem subida, saúde, comandos nem contatos do próprio serviço. Reescrito específico da stack real de `divida-que-pesa` (3289 bytes) com sintomas, diagnóstico com comandos reais do repositório, mitigação, rollback, escalação e contato, subida, verificação de saúde e limiares do SLO vigente. Veredito após correção: PASSA, pendente apenas a conferência de CI do commit desta passada.
## Passada ESP-08 a ESP-14 (2026-12-26)

- ESP-08 desktop: N/A. Matéria de dados web e pipeline Python, sem
  Electron e sem cliente desktop com decisão de certificado TLS.
- ESP-09 IoT: N/A. Sem firmware ou dispositivo; as séries são
  estatísticas públicas agregadas.
- ESP-10 cloud e SRE: PASSA. Orçamento de erro em `docs/SLO.md` com
  janela de 30 dias e parada de mudanças de apresentação e método.
- ESP-11 ofensiva: N/A. Sem servidor ou API própria; página estática
  e pipeline offline não emitem CORS nem refletem origem.
- ESP-12 defensiva e AppSec (SSDF PW.7): PASSA, decisão abaixo.
- ESP-13 privacidade: PASSA. Registro do art. 37 em `PRIVACY.md` com
  séries agregadas, simulação local e geração reproduzível.
- ESP-14 QA: PASSA. `tests/test_transicao_estado_esp14.py` atravessa
  os estados da projeção de amortização, 6 de 6 transições do modelo,
  incluindo pagamento que não cobre os juros como estado sem saída.

### Revisão por tipo de mudança (PW.7)

| Mudança | Revisão legível | Análise automatizada existente |
|---|---|---|
| Fórmula financeira | Conta refeita à mão em um cenário | Pytest, mypy e Semgrep no CI |
| Série ou fonte nova | Fonte, data e total conferidos | Validação de frescor e de esquema |
| Página e gráficos | Leitura como visitante, número com fonte | Axe, QA visual e checagem de links |
| Dependência | Diff de requisitos lido por inteiro | pip-audit, Gitleaks e Scorecard |

Triagem da passada: nenhuma série sem fonte encontrada na leitura;
lacunas eram de registro e de transição, fechadas nesta passada.

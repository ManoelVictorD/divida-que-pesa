# Threat Model — divida-que-pesa

## Ativos

- Integridade dos números publicados (série oficial inventada é o
  pior dano: manchete falsa com cara de dado).
- Demo estática no GitHub Pages e pipeline de dados versionado.
- Reputação do mantenedor como fonte de análise reproduzível.

## Superfícies

Demo Pages (HTML/CSS/JS sem backend), CSVs de entrada do pipeline,
notebook do leitor, dependências Python, actions do CI e exportações
geradas no navegador (CSV/JSON/texto).

## Ameaças e mitigações (OWASP Top 10:2025)

| Categoria | Avaliação | Mitigação |
|---|---|---|
| A01 Broken Access Control | N/A — sem backend/contas | Demo somente leitura, cálculo local |
| A02 Cryptographic Failures | Baixo | HTTPS do Pages; nenhum dado sensível coletado |
| A03 Injection | CSV hostil / fórmula na exportação / XSS | Validação estrita (teto, NUL, fórmula rejeitada), DOM via textContent sem innerHTML, fuzzing |
| A04 Insecure Design | Premissa virar "fato oficial"; projeção virar fato | Trava estrutural: oficial só com fonte+data+validade; projeção é natureza própria; modalidade sem fonte não afirma taxa; premissa rotulada em toda saída |
| A05 Security Misconfiguration | Headers do Pages | CSP via meta (sem frame-ancestors, console silencioso), frame-buster, security.txt |
| A06 Vulnerable Components | Dependências/actions | pip-audit, Trivy, Dependabot com cooldown, Socket, SBOM, SHA pins + actions.lock, Scorecard |
| A07 Auth Failures | N/A | Sem autenticação |
| A08 Software/Data Integrity | Build adulterado | CI reconstrói e compara `metricas.json`; hashes SHA-256 dos CSVs brutos nas métricas; cross-check DuckDB × Polars |
| A49 canary | Plantado em 17/12/2026 (seção Canário abaixo); nunca acessado por nós | `canary-trava.yml` confere a presença no README e aqui sem acessar a URL |
| A10 SSRF | N/A | Nenhuma requisição a partir de entrada do usuário |

## Cobertura A57–A64

- **A57 — catálogo autoritativo:** superfícies contra OWASP Top
  10:2025 (tabela acima): injeção de CSV/fórmula, XSS na demo
  (textContent, sem innerHTML), série oficial inventada (trava
  fonte+data), projeção tratada como fato, dependência comprometida
  e action adulterada. Toda vulnerabilidade, mesmo improvável, entra
  com prevenção/detecção/teste ou N/A por superfície inexistente.
- **A58 — ASVS por risco:** demo estática sem dados pessoais:
  validação de entrada dos CSVs, codificação de saída e integridade
  do dataset são os controles centrais, todos com teste.
- **A59 — LLM/agente:** N/A por superfície inexistente — sem IA,
  modelo ou agente no produto; nenhum texto do dataset vira prompt.
- **A60 — KEV ∩ inventário:** runtime `duckdb==2.0.1`,
  `polars==2.2.0`, `pyarrow==26.0.1`; desenvolvimento pinado em
  `requirements-dev.txt`; actions em `actions.lock` (SHA +
  owner/repo). Varredura: pip-audit, Trivy CRITICAL/HIGH, Socket
  Firewall e Dependabot com cooldown.
- **A61 — SLSA/proveniência:** sem artefato binário; SBOM CycloneDX
  no CI a partir de `requirements.txt` e hashes SHA-256 dos CSVs
  brutos em `metricas.json`. Limite nomeado: SBOM cobre o runtime;
  dev entra em pip-audit/Trivy.
- **A62 — superfícies:** demo, CSVs, notebook, dependências e
  actions, cada uma com trava no CI.
- **A63 — humano:** quem está endividado decide sob pressão; o
  desenho rotula premissa, separa projeção de fato e mostra o
  estado "pagamento não cobre os juros" sem promessa de crédito.
- **A64 — resposta exercitada:** `INCIDENT-RESPONSE.md` com trava de
  regressão obrigatória; dataset reproduzível republica corrigido.

## Riscos residuais aceitos e registrados

- **Taxas por modalidade ausentes**: lacuna de dado declarada, não
  exceção de segurança; simulador usa premissa rotulada.
- **Headers no Pages**: CSP via meta + frame-buster; ZAP MEDIUM/LOW
  de header não falham o gate (HIGH falha).
- **Canário A49 plantado em 17/12/2026**: tripwire ativo, trava verde; URL nunca acessada por nós.

## Matriz de testes (A65)

Camadas com teste/evidência, N/A por superfície inexistente ou GAP
nomeado — detalhe em `docs/MATRIZ-TESTES.md`: unidade de finanças,
validação/proveniência, integração DuckDB×Polars, reprodutibilidade
(rebuild + diff de `metricas.json`), dashboard/CSP/console, fuzz de CSV
e do núcleo, cobertura com `fail_under=90`, mutação dirigida com break
100, axe-core, regressão visual estrutural, orçamento de performance,
frescor por série, estados da UI (carregando com skeleton removido ao
montar, vazio e erro em `tests/test_estados_ui.py`) e segurança de CI
completa. N/A justificado: E2E de backend, carga de API e HIL/firmware
— superfície inexistente (demo estática + pipeline local, sem
servidor).

## Canário (A49)

- **Canary token (A49) plantado em 17/12/2026:** https://canarytokens.com/stuff/nb2f0juabe508gw4p0l9eykw5/payments.js —
  tripwire de detecção (web bug, memo conforme o repositório); se
  alguém acessar, o alerta chega ao e-mail do mantenedor. Nunca
  acessada por nós; a trava `canary-trava` confere a presença aqui e
  no README sem acessar a URL.

## Auditoria adversarial (A54)

Caça por categoria (auth N/A, dados, injeção de CSV/fórmula, XSS) e
validação cética de cada achado. Fuzzing cobre bytes aleatórios,
NUL, UTF-8 inválido, fórmulas e núcleo financeiro.

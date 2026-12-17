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

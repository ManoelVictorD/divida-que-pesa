# Auditoria especializada — Dívida que Pesa (17/12/2026)

Auditorias AUD-01..09 aplicadas no nascimento; reprova = corrige na
mesma passada.

| Auditor | Escopo | Resultado |
|---|---|---|
| AUD-01 dados | fonte+data+validade por série; projeção ≠ fato; modalidade sem taxa inventada | aprovado com lacunas declaradas |
| AUD-02 finanças | contas da manchete recalculadas (330,30; 400,00; 818/1000) | aprovado |
| AUD-03 segurança | CSP, sem innerHTML/console, CSV endurecido, segredos | aprovado |
| AUD-04 CI/cadeia | actions por SHA + actions.lock, timeout, permissões mínimas | aprovado |
| AUD-05 design | identidade editorial própria, rótulo fora da barra, 3 viewports | aprovado |
| AUD-06 acessibilidade | axe-core, foco visível, aria-live | aprovado |
| AUD-07 performance | orçamento de bytes medido + ratchet | aprovado |
| AUD-08 reprodutibilidade | comando único, cross-check DuckDB×Polars, notebook executado | aprovado |
| AUD-09 frescor | validade por série + workflow agendado | aprovado |
| A49 canário | criação tentada, rota sem token | ressalva honesta, trava vermelha |

# Changelog

## Não publicado

- Rótulos e notas dos CSV brutos com um espaço só após a vírgula, como
  no metricas.json versionado, para a reprodutibilidade do CI fechar.

## Fechamento da quíntupla — 2026-12-17

- Documentação (20/12/2026): captura real da matéria de dados no README, gerada localmente do código do repositório; a política de segurança da página passou a permitir a folha de estilos de acessibilidade da própria origem, que estava bloqueada e deixava o link de pular visível.
- mypy real no CI com tipos corrigidos, actions alinhadas ao lote (checkout v7, setup-python v6, CodeQL v4, gitleaks v3) com actions.lock atualizado.
- `docs/ESPECIALISTAS.md` ESP-01–21 e `docs/ARSENAL-2026-12-17.md`.

## 1.0.1 — 2026-12-17

- Correção da auditoria quíntupla (passadas 3/4, 5.1): Peic/CNC com URL primária oficial da CNC (divulgação de 09/12/2026); estudo de juros/inadimplência identificado como Costa Nova Associados (terceiros, séries BCB/PNAD) com URL e natureza rebaixada para "registrada" — série "oficial" agora exige fonte oficial com URL https na validação; FATOS com cross-check contra series.csv no build (divergência reprova) e dashboard/relatório derivados dos fatos do pipeline, sem número duplicado à mão; referência/validade estritas (mês válido, sem data futura, validade ≤366 dias).

## 1.0.0 — 2026-12-17

- Nascimento do projeto (lote GitHub de 17/12/2026, Análise de Dados):
  séries Peic/CNC e BCB/PNAD com fonte, data e validade; modalidades
  sem taxa oficial afirmada (lacuna declarada); ranking de peso por
  modalidade, troca de dívida cara por barata e projeção de quitação.
- Pipeline reproduzível DuckDB + Polars com cross-check, notebook,
  relatório sem JS e demo editorial no GitHub Pages.
- CI bloqueante completo, axe, orçamento de performance, mutação
  dirigida com break 100 e frescor de dados agendado.
- Ressalva A49: canário ainda não plantado (rota não retornou token
  em 17/12/2026); trava vermelha honesta até o plantio.

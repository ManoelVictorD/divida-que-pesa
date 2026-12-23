# Runbook: divida-que-pesa

## Serviço
Matéria de dados em Python sobre endividamento das famílias brasileiras
(Peic/CNC, séries do BCB e PNAD), com pipeline reproduzível em `scripts/`,
núcleo em `src/divida_que_pesa/` e site estático em `docs/` publicado em
https://manoelvictord.github.io/divida-que-pesa/ . Cada número exibido tem
fonte e data; dado de terceiro é registrado com a natureza da fonte, nunca
apresentado como medição própria.

## Subida
1. `python3 scripts/reproduzir.py` roda o pipeline completo: dataset,
   análise, relatório e dados da demo (`docs/data.js`).
2. Conferir `python3 scripts/check_frescor.py` antes de publicar: manifest
   com mais de 90 dias ou série vencida reprova por desenho.
3. Rodar a suíte Python do repositório e o lint do workflow
   `lint-python.yml`.
4. Publicação do site pelo workflow `pages.yml`; release pelo
   `release.yml`. Número novo só entra com fonte, data e validade
   registrados em `data/raw/manifest.json` e nas séries.

## Verificação de saúde
- `uptime.yml` verde, página abrindo com console silencioso e tabela de
  séries exibindo fonte e data de cada indicador.
- `frescor-dados.yml` verde: nenhuma série vencida no ar.
- Manchete e cartões batem com `docs/data.js` gerado pelo pipeline, sem
  número editado à mão no HTML.
- Limiar do SLO (`docs/SLO.md`) para matéria de dados do endividamento: orçamento de erro mensal de 1% das
  verificações de uptime de `divida-que-pesa`.

## Sintomas e diagnóstico
- Número da página diverge da fonte: rodar `python3 scripts/build_dataset.py`
  e comparar agregados com `data/processed/`; inspecionar
  `src/divida_que_pesa/validate.py` e `finance.py` antes de tocar no HTML.
- Frescor vencido: `python3 scripts/check_frescor.py` nomeia a série e a
  validade; re-curar na fonte oficial com data nova, nunca só prorrogar a
  validade no arquivo.
- Pipeline quebra no meio: rodar etapa por etapa (`build_dataset.py`,
  `analyze.py`, `render_report.py`, `render_dashboard.py`) e corrigir a
  primeira que falhar; `reproduzir.py` para no primeiro erro por desenho.
- Gráfico ou tabela vazia na página: conferir `docs/data.js` gerado e o
  console; dado ausente deve aparecer como lacuna registrada, não como
  zero inventado.

## Mitigação
- Número errado ou vencido no ar: corrigir pela pipeline ou retirar a
  página do ar republicando a última versão boa pelo `pages.yml`, com
  registro no `CHANGELOG.md`; nunca corrigir número direto no HTML.
- Projeção nunca pode ser exibida como dado realizado: conferir o rótulo
  de natureza em cada cartão antes de republicar.

## Rollback
Seguir `docs/ROLLBACK.md` de `divida-que-pesa`: redeploy do commit da última tag boa no Pages,
verificar página, console e frescor no commit restaurado, registrar causa
no `CHANGELOG.md`.

## Escalação e contato
Responsável por `divida-que-pesa`: Manoel Victor Duarte. Segurança: relato privado conforme
`SECURITY.md`. Contestação de número: issue com template citando fonte,
data e o valor esperado, para conferência contra a fonte oficial.

## Pós-incidente
Causa, impacto, correção e trava nova na mesma passada em `divida-que-pesa`; incidente de dado
registra fonte, série e validade afetadas e o teste que impede repetição.

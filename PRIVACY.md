# Privacidade — Dívida que Pesa

- **Telemetria de terceiros: nenhuma.** Sem analytics, pixel ou fonte
  externa rastreável na demonstração.
- **Dado local fica local.** O que a interface guarda no navegador
  (localStorage/IndexedDB, quando usa) serve só ao funcionamento no
  próprio dispositivo, com expiração e caminho de apagar/exportar na
  própria interface quando há dado do usuário.
- **Minimização:** só o campo necessário à tarefa; nada de CPF, senha
  ou dado sensível em log, URL ou armazenamento em claro.
- **Base legal e finalidade:** execução da tarefa pedida pelo usuário;
  nenhum compartilhamento com terceiros além do serviço que o próprio
  usuário configurar explicitamente.
- **Direitos:** apagar os dados locais do navegador encerra o
  tratamento local; dúvidas pelo canal do SECURITY.md.
## Registro das operações (art. 37, ESP-13, 2026-12-26)

Conferido em `src/divida_que_pesa/` e nos dados em `data/`: a matéria
usa séries públicas agregadas (famílias endividadas, taxas e renda) e a
simulação roda com números digitados na própria página.

| Operação | Dados | Finalidade | Base legal | Compartilhamento | Retenção e medidas |
|---|---|---|---|---|---|
| Publicar séries agregadas | Percentuais e taxas de fonte pública, com data | Mostrar o peso da dívida nas famílias | Dado público agregado, sem titular | Página pública no GitHub Pages | Arquivos versionados com fonte; validação rejeita série sem procedência |
| Simular no navegador | Renda, saldos e taxas digitados pela pessoa | Estimar juros e troca de dívida | Tarefa pedida pela pessoa (art. 7º, V) | Nenhum envio; cálculo local | Some ao fechar a aba; exportação em texto gerada no aparelho |
| Gerar o conjunto de dados | CSV de fontes, séries, modalidades e cenários do repo | Reproduzir a matéria | Dado público agregado | Repositório público | Manifesto e validação de frescor no CI |

Não há dado pessoal identificável nas séries nem coleta da simulação;
se uma fonte futura trouxer microdado, o registro muda antes de usar.

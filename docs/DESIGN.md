# Design — Dívida que Pesa

Identidade atribuída: **matéria de dados editorial** — papel jornal
creme, tinta preta e vermelho-editorial de manchete. Nunca a paleta
Armadaine (#0A1628 / #00D4B8 / #FFB020), nunca visual genérico de
dashboard.

## Tokens (`docs/styles.css`)

| Token | Valor | Uso |
|---|---|---|
| `--papel` | `#f7f1e3` | fundo papel jornal creme |
| `--papel-claro` | `#fffaf0` | cartões e tabelas |
| `--tinta` | `#141210` | texto e filetes |
| `--vermelho` | `#b91c1c` | manchete, barras, números |
| `--vermelho-escuro` | `#7f1d1d` | links e erro |
| `--linha` | `#d8cdb4` | divisórias |

Tipografia serifada (Georgia) de jornal; chapéu em caixa alta com
tracking; filete duplo de cabeçalho; capitular na abertura da lide;
números da manchete em vermelho grande; gráficos anotados com rótulo
acima da barra e valor à direita — rótulo nunca sobrepõe nem corta
(provado em screenshots de 3 viewports na entrega).

## Estados

- Vazio: sem dívida com saldo/taxa, o veredito diz isso em texto.
- Erro: renda ou taxa fora da faixa mostra mensagem específica e
  limpa o resultado anterior.
- Extremo: saldos até R$ 100 milhões e taxas até 100%/mês validados
  no cliente e no núcleo Python; barra limitada a 100% da trilha.
- Acessibilidade: foco visível vermelho, `aria-live` nos resultados,
  gráficos com `role="img"` e rótulo, axe-core no CI.

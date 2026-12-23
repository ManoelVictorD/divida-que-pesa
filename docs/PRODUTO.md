# Produto - Dívida que Pesa



## Persona
Quem sente a dor que este projeto resolve, no contexto de uso real
descrito no README. Sem persona inventada além do uso documentado.

## Métrica de sucesso
A tarefa principal conclui sem erro e sem vazamento: suíte verde,
console limpo, demonstração abrindo e fluxo principal executável de
ponta a ponta por um usuário novo seguindo o "Como usar".

## Critérios de aceite
- Fluxo principal funciona como documentado, com estados de erro claros.
- Nenhum dado sai do dispositivo/serviço sem necessidade declarada
  (ver PRIVACY.md quando aplicável).
- Acessível por teclado, com foco visível e movimento reduzido.
- Regressão coberta por teste automatizado no CI.

## Árvore de oportunidade e solução (OST)

- **Resultado:** quem tem mais de uma dívida enxerga, em minutos, qual
  modalidade consome mais renda por real devido e quanto economiza ao
  trocar a dívida cara pela barata, sem número sem fonte.
- **North Star (registrada nesta passada, sem telemetria afirmada):**
  simulações concluídas em que a pessoa identifica a modalidade de maior
  peso e sai com um plano de troca ou quitação calculado. É definição
  registrada a partir da métrica de sucesso acima; nenhum valor é
  afirmado enquanto não houver medição correspondente.
- **Oportunidades (dor real):**
  1. A manchete do endividamento recorde não diz onde o peso está na
     renda de cada família.
  2. Saldo grande nem sempre é o maior peso: taxa alta com saldo menor
     pode comer mais renda que consignado grande.
  3. Pagamento que não cobre os juros nunca quita, e muita gente só
     descobre isso meses depois.
  4. Taxa média oficial por modalidade nem sempre tem fonte confirmada,
     e número inventado vira orientação errada.
- **Soluções comparadas:**
  | Solução | Decisão | Motivo |
  |---|---|---|
  | Ranking de peso por modalidade com as taxas do contrato de quem usa | Adotada | Mostra o peso real sem afirmar taxa oficial não confirmada |
  | Simulador de troca e de quitação com premissas rotuladas | Adotada | Transforma o ranking em decisão com economia calculada |
  | Recomendação automática de banco ou crédito específico | Descartada | Viraria venda de crédito e exigiria dado pessoal e parceria |
  | Cadastro com histórico de dívidas na nuvem | Adiada | Coleta dado financeiro sensível sem ganho para a decisão imediata |
- **Teste de suposição:** hipótese de que, ao ver o ranking de peso, a
  pessoa escolhe atacar primeiro a modalidade de maior taxa vezes saldo,
  e não a de maior saldo. Limiar declarado como hipótese antes de medir:
  pelo menos 7 em cada 10 participantes de um teste moderado apontam a
  modalidade certa e explicam o porquê com as próprias palavras.

## Classificação de Kano

Origem: hipótese fundamentada no uso documentado neste repositório, sem
amostra de usuários. Nenhum coeficiente é afirmado; coeficiente só entra
com o par de perguntas funcional e disfuncional aplicado a amostra real.
Regra: funcionalidade Obrigatória incompleta reprova o lançamento.

| Funcionalidade | Classe | Justificativa |
|---|---|---|
| Fonte, data e validade em cada série publicada | Obrigatória | Sem proveniência, o número vira opinião e o produto perde a razão de existir |
| Projeção rotulada como projeção, nunca como fato | Obrigatória | Tratar projeção como realizado engana quem decide sobre a própria dívida |
| Nenhuma taxa afirmada sem fonte e data | Obrigatória | Taxa inventada gera plano de troca errado e dano financeiro |
| Ranking de peso por modalidade | Unidimensional | Quanto mais claro e rápido o ranking, maior a satisfação de quem compara dívidas |
| Simulador de troca com economia mensal calculada | Unidimensional | Precisão e clareza da economia aumentam a confiança na decisão |
| Estado explícito de pagamento que não cobre os juros | Atrativa | Revela um problema que a pessoa nem sabia nomear, sem ela pedir |
| Exportação CSV, JSON e texto no navegador | Atrativa | Levar o resultado para a planilha ou para o consultor surpreende positivamente |
| Notebook reproduzível do pipeline | Indiferente | Importa para quem audita dados, não muda a experiência de quem só quer decidir |
| Famílias sintéticas de exemplo | Indiferente | Ajudam a demonstrar, mas quem usa quer os próprios números |
| Cadastro com histórico de dívidas na nuvem | Reversa | Guardar dívida identificada fora do aparelho afasta quem mais precisa de privacidade |

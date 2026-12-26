# SLO e recuperação — Dívida que Pesa

- **Objetivo:** demonstração/serviço disponível e íntegro; orçamento
  de erro mensal de 1% das verificações de uptime (quando há uptime).
- **Detecção:** workflow de uptime/console do CI; falha abre alerta e
  só fecha com recuperação verificada, nunca por silêncio.
- **Recuperação:** rollback pela release anterior (docs/ROLLBACK.md);
  dado local do usuário não é tocado pela recuperação.
- **Revisão:** SLO e orçamento revistos a cada rotação de especialistas.
## Orçamento de erro da matéria de dados (ESP-10, 2026-12-26)

O serviço é a leitura confiável do endividamento: série velha sem aviso,
percentual sem fonte ou simulação que promete economia irreal quebram a
confiança igual a página fora do ar. SLO: 99% em janela móvel de 30
dias sobre disponibilidade do Pages, frescor das séries e suíte de
validação verde; orçamento de 1%. O mantenedor apura a cada atualização
de dado e registra o consumo com a data da série mais recente.

Estourado o orçamento, param as mudanças de apresentação e de método:
nenhum gráfico novo, nenhuma premissa nova de taxa e nenhuma troca de
fórmula até a janela se recuperar. Só entram correção urgente nomeada
(número errado, fonte quebrada, dado vencido apresentado como atual) e
correção de segurança. A retomada é do mantenedor, com apuração escrita.

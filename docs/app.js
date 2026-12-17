'use strict';
/* Dívida que Pesa — matéria de dados interativa.
   DOM seguro: todo nó nasce de createElement/textContent.
   Sem console: console silencioso (baseline A39). */
if (window.top !== window.self) {
  document.documentElement.textContent = '';
  window.top.location = window.self.location.href;
}

var DADOS = window.DADOS || {};
var DIVIDAS = [
  { id: 'cartao', rotulo: 'Cartão de crédito', saldo: 5000, taxa: 10 },
  { id: 'cheque', rotulo: 'Cheque especial', saldo: 0, taxa: 8 },
  { id: 'pessoal', rotulo: 'Crédito pessoal', saldo: 0, taxa: 4 },
  { id: 'consignado', rotulo: 'Consignado', saldo: 12000, taxa: 2 }
];

function el(tag, texto, classe) {
  var no = document.createElement(tag);
  if (texto != null) no.textContent = texto;
  if (classe) no.className = classe;
  return no;
}
function brl(v) {
  return v.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
}
function pct(v, casas) {
  return v.toFixed(casas == null ? 2 : casas).replace('.', ',') + '%';
}
function numero(id) {
  var campo = document.getElementById(id);
  var valor = Number(campo.value);
  return Number.isFinite(valor) ? valor : NaN;
}
function barra(container, rotulo, valorTexto, fracao, nota, tinta) {
  var linha = el('div', null, 'barra-linha');
  var cab = el('div', null, 'barra-rotulo');
  cab.appendChild(el('span', rotulo));
  cab.appendChild(el('b', valorTexto));
  var trilho = el('div', null, 'barra-trilho');
  var preenchimento = el('div', null, tinta ? 'barra tinta' : 'barra');
  var largura = Math.max(0, Math.min(100, fracao * 100));
  preenchimento.style.width = largura.toFixed(2) + '%';
  trilho.appendChild(preenchimento);
  linha.appendChild(cab);
  linha.appendChild(trilho);
  if (nota) linha.appendChild(el('p', nota, 'barra-nota'));
  container.appendChild(linha);
}

function graficoManchete() {
  var alvo = document.getElementById('grafico-manchete');
  if (!alvo) return;
  // Remove o skeleton de carregamento do HTML ao montar o gráfico real.
  alvo.textContent = '';
  // Valores derivados de window.DADOS (pipeline), nunca duplicados à
  // mão: divergência FATOS x séries reprova o build (auditoria 5.1).
  var fatos = DADOS.fatos || {};
  barra(alvo, 'Famílias endividadas — nov/2026 (Peic/CNC, oficial)',
    pct(fatos.peic_endividadas_nov2026_pct, 1),
    fatos.peic_endividadas_nov2026_pct / 100,
    'Projeção para dez/2026: ' + pct(fatos.peic_projecao_dez2026_pct, 0) +
    ' (projeção, não fato realizado).');
  barra(alvo, 'Juros sobre a renda — recorde desde 2005 (estudo com séries BCB/PNAD, 06/12/2026)',
    pct(fatos.juros_sobre_renda_pct), fatos.juros_sobre_renda_pct / 100,
    'De cada R$ 1.000 de renda, ' + brl(fatos.juros_sobre_renda_pct * 10) +
    ' vão para juros.', true);
  barra(alvo, 'Inadimplência do crédito livre — out/2026, recorde desde 2011 (registrada)',
    pct(fatos.inadimplencia_credito_livre_out2026_pct),
    fatos.inadimplencia_credito_livre_out2026_pct / 100,
    'O peso já virou atraso para parte das famílias.');
}

function montarDividas() {
  var grade = document.getElementById('grade-dividas');
  DIVIDAS.forEach(function (d) {
    var caixa = el('fieldset', null, 'divida');
    caixa.appendChild(el('legend', d.rotulo));
    [['saldo', 'Saldo (R$)', d.saldo, '100'],
     ['taxa', 'Taxa mensal (% — premissa do seu contrato)', d.taxa, '0.1']
    ].forEach(function (campo) {
      var rotulo = el('label', campo[1], 'campo');
      var input = document.createElement('input');
      input.type = 'number';
      input.id = d.id + '-' + campo[0];
      input.min = '0';
      input.max = campo[0] === 'taxa' ? '100' : '100000000';
      input.step = campo[3];
      input.value = String(campo[2]);
      rotulo.appendChild(input);
      caixa.appendChild(rotulo);
    });
    grade.appendChild(caixa);
  });
}

function calcular() {
  var renda = numero('renda');
  var erro = document.getElementById('erro-simulador');
  var resultado = document.getElementById('resultado');
  var grafico = document.getElementById('grafico-ranking');
  resultado.textContent = '';
  grafico.textContent = '';
  if (!(renda > 0) || renda > 100000000) {
    erro.textContent = 'Informe uma renda mensal maior que zero para simular.';
    return null;
  }
  var linhas = [];
  for (var i = 0; i < DIVIDAS.length; i++) {
    var d = DIVIDAS[i];
    var saldo = numero(d.id + '-saldo');
    var taxa = numero(d.id + '-taxa');
    if (!(saldo >= 0) || saldo > 100000000 || !(taxa >= 0) || taxa > 100) {
      erro.textContent = 'Confira saldo e taxa de ' + d.rotulo +
        ': saldo até R$ 100 milhões e taxa entre 0% e 100%/mês.';
      return null;
    }
    linhas.push({ rotulo: d.rotulo, saldo: saldo, taxa: taxa,
      juros: Math.round(saldo * taxa) / 100 });
  }
  erro.textContent = '';
  linhas.sort(function (a, b) { return b.juros - a.juros; });
  var total = linhas.reduce(function (s, l) { return s + l.juros; }, 0);
  var pctRenda = total / renda * 100;
  var veredito = el('p', null, 'veredito');
  if (total === 0) {
    veredito.textContent = 'Sem juros no cenário: nenhuma dívida com ' +
      'saldo e taxa informados. Preencha uma dívida para ver o ranking.';
  } else {
    veredito.textContent = 'Os juros somam ' + brl(total) + '/mês — ' +
      pct(pctRenda) + ' da renda de ' + brl(renda) + ' (' +
      brl(total * 12) + ' em 12 meses). A referência registrada é ' +
      pct((DADOS.fatos || {}).juros_sobre_renda_pct) + ' da renda (estudo com séries BCB/PNAD, 06/12/2026). Quem mais pesa: ' +
      linhas[0].rotulo + ', com ' + brl(linhas[0].juros) + '/mês (' +
      pct(linhas[0].juros / renda * 100) + ' da renda).';
  }
  resultado.appendChild(veredito);
  var maior = Math.max.apply(null, linhas.map(function (l) { return l.juros; }).concat([1]));
  linhas.forEach(function (l) {
    barra(grafico,
      l.rotulo + ' — saldo ' + brl(l.saldo) + ' a ' + pct(l.taxa) + '/mês (premissa)',
      brl(l.juros) + '/mês', l.juros / maior,
      pct(l.juros / renda * 100) + ' da renda · ' +
      brl(l.juros / renda * 1000) + ' de juros por R$ 1.000 de renda');
  });
  return { renda: renda, total: total, pctRenda: pctRenda, linhas: linhas };
}

function calcularTroca() {
  var saldo = numero('troca-saldo');
  var atual = numero('troca-atual');
  var nova = numero('troca-nova');
  var meses = numero('troca-meses');
  var pagamento = numero('troca-pagamento');
  var alvo = document.getElementById('resultado-troca');
  alvo.textContent = '';
  var valido = saldo >= 0 && saldo <= 100000000 && atual >= 0 && atual <= 100 &&
    nova >= 0 && nova <= 100 && meses >= 1 && meses <= 360 &&
    pagamento >= 0 && pagamento <= 100000000;
  if (!valido) {
    alvo.appendChild(el('p',
      'Confira os valores da troca: taxas entre 0% e 100%/mês e ' +
      'horizonte entre 1 e 360 meses.', 'erro'));
    return;
  }
  var jurosAtual = saldo * atual / 100;
  var jurosNovo = saldo * nova / 100;
  var economia = jurosAtual - jurosNovo;
  var texto = 'Juros atuais de ' + brl(jurosAtual) + '/mês contra ' +
    brl(jurosNovo) + '/mês na taxa nova: ';
  if (economia > 0) {
    texto += 'economia de ' + brl(economia) + '/mês, ' +
      brl(economia * meses) + ' em ' + meses + ' meses (saldo constante, ' +
      'premissas suas). ';
  } else if (economia < 0) {
    texto += 'a taxa nova é mais cara — custaria ' + brl(-economia) +
      '/mês a mais. Não troque por essa taxa. ';
  } else {
    texto += 'nenhuma economia: as taxas empatam. ';
  }
  if (saldo === 0) {
    texto += 'Sem saldo, não há o que quitar.';
  } else if (pagamento <= jurosAtual) {
    texto += 'Pagando ' + brl(pagamento) + '/mês, o pagamento não cobre ' +
      'os juros do mês (' + brl(jurosAtual) + '): a dívida não cai.';
  } else {
    var resto = saldo, mesesQuita = 0, jurosPagos = 0;
    while (resto > 0.005 && mesesQuita < 1200) {
      var j = resto * atual / 100;
      jurosPagos += j;
      resto = resto + j - pagamento;
      mesesQuita++;
    }
    texto += mesesQuita >= 1200
      ? 'Nesse pagamento, a quitação passa de 1.200 meses.'
      : 'Pagando ' + brl(pagamento) + '/mês na taxa atual, quita em ' +
        mesesQuita + ' meses, com ' + brl(jurosPagos) + ' de juros no caminho.';
  }
  alvo.appendChild(el('p', texto, 'veredito'));
}

function tabela(id, linhas) {
  var corpo = document.querySelector('#' + id + ' tbody');
  if (!corpo) return;
  linhas.forEach(function (celulas) {
    var tr = document.createElement('tr');
    celulas.forEach(function (texto) { tr.appendChild(el('td', texto)); });
    corpo.appendChild(tr);
  });
}

function montarTabelas() {
  tabela('tabela-series', (DADOS.series || []).map(function (s) {
    return [s.rotulo, s.referencia, pct(s.valor_pct), s.natureza,
      s.fonte_id + ' · ' + s.data_fonte, s.validade_ate];
  }));
  tabela('tabela-modalidades', (DADOS.modalidades || []).map(function (m) {
    return [m.rotulo, m.status === 'oficial' ? 'oficial' : 'a verificar',
      m.nota];
  }));
  var lista = document.getElementById('a-verificar');
  (DADOS.a_verificar || []).forEach(function (item) {
    var li = el('li');
    li.appendChild(el('strong', item.item + ' — '));
    li.appendChild(document.createTextNode(
      item.descricao + '. ' + item.impacto + '.'));
    lista.appendChild(li);
  });
}

function baixar(nome, conteudo, tipo) {
  var blob = new Blob([conteudo], { type: tipo });
  var url = URL.createObjectURL(blob);
  var a = document.createElement('a');
  a.href = url;
  a.download = nome;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

function exportar(formato) {
  var r = calcular();
  if (!r) return;
  if (formato === 'json') {
    baixar('divida-que-pesa.json', JSON.stringify(r, null, 2),
      'application/json');
  } else if (formato === 'csv') {
    var linhas = ['modalidade;saldo;taxa_mensal_pct_premissa;juros_mes;pct_da_renda'];
    r.linhas.forEach(function (l) {
      linhas.push([l.rotulo, l.saldo, l.taxa, l.juros.toFixed(2),
        (l.juros / r.renda * 100).toFixed(4)].join(';'));
    });
    baixar('divida-que-pesa.csv', linhas.join('\n') + '\n', 'text/csv');
  } else {
    var texto = 'Dívida que Pesa — juros de ' + brl(r.total) + '/mês = ' +
      pct(r.pctRenda) + ' da renda de ' + brl(r.renda) +
      ' (referência registrada — estudo com séries BCB/PNAD, 06/12/2026).\n' +
      r.linhas.map(function (l) {
        return '- ' + l.rotulo + ': ' + brl(l.juros) + '/mês (' +
          pct(l.juros / r.renda * 100) + ' da renda; taxa ' + pct(l.taxa) +
          '/mês é premissa de quem simula)';
      }).join('\n') + '\n';
    baixar('divida-que-pesa.txt', texto, 'text/plain');
  }
}

graficoManchete();
montarDividas();
montarTabelas();
calcular();
calcularTroca();
document.getElementById('renda').addEventListener('input', calcular);
DIVIDAS.forEach(function (d) {
  document.getElementById(d.id + '-saldo').addEventListener('input', calcular);
  document.getElementById(d.id + '-taxa').addEventListener('input', calcular);
});
['troca-saldo', 'troca-atual', 'troca-nova', 'troca-meses', 'troca-pagamento']
  .forEach(function (id) {
    document.getElementById(id).addEventListener('input', calcularTroca);
  });
document.getElementById('exportar-csv').addEventListener('click', function () { exportar('csv'); });
document.getElementById('exportar-json').addEventListener('click', function () { exportar('json'); });
document.getElementById('exportar-texto').addEventListener('click', function () { exportar('texto'); });

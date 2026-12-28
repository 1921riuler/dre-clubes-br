"""Gera dados/dre_padronizada.csv (conta x clube-ano) e dados/indicadores.csv a partir de dados/lancamentos.csv."""
import csv, pathlib
from collections import defaultdict

D = pathlib.Path(__file__).resolve().parents[1] / 'dados'
ORDEM = ['rec_tv_premios', 'rec_comercial', 'rec_jogos', 'rec_socios', 'rec_outras', 'deducoes', 'rec_atletas',
         'rec_extraordinaria', 'pessoal', 'jogos', 'geral', 'custo_atletas', 'amortizacao', 'equivalencia',
         'fin_receita', 'fin_despesa', 'fin_valor_justo', 'impostos_lucro', 'arredondamento']

v = defaultdict(float)
for r in csv.DictReader(open(D / 'lancamentos.csv', encoding='utf-8')):
    v[r['clube'], int(r['ano']), r['conta']] += float(r['valor_mil'])
chaves = sorted({(c, a) for c, a, _ in v})
assert not {k for _, _, k in v} - set(ORDEM), 'conta sem lugar no plano'

def grava(nome, campos, linhas):
    with open(D / nome, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(campos); w.writerows(linhas)

grava('dre_padronizada.csv', ['conta'] + [f'{c} {a}' for c, a in chaves],
      [[k] + [round(v.get((c, a, k), 0)) for c, a in chaves] for k in ORDEM]
      + [['RESULTADO'] + [round(sum(v.get((c, a, k), 0) for k in ORDEM)) for c, a in chaves]])

ind = []
for c, a in chaves:
    g = lambda *k: sum(v.get((c, a, x), 0) for x in k)
    recorrente = g('rec_tv_premios', 'rec_comercial', 'rec_jogos', 'rec_socios', 'rec_outras', 'deducoes')
    resultado = g(*ORDEM)
    financeiro = g('fin_receita', 'fin_despesa', 'fin_valor_justo')
    ebitda = resultado - financeiro - g('impostos_lucro', 'amortizacao', 'equivalencia')
    ebitda_rec = ebitda - g('rec_atletas', 'custo_atletas', 'rec_extraordinaria')
    mi = lambda x: round(x / 1000, 1)
    ind.append([c, a, mi(recorrente), mi(g('rec_atletas')), mi(g('rec_extraordinaria')), mi(-g('pessoal')),
                round(-g('pessoal') / recorrente * 100, 1), mi(g('rec_atletas', 'custo_atletas')), mi(ebitda_rec),
                mi(ebitda), mi(financeiro), mi(resultado)])
campos = ['clube', 'ano', 'receita_recorrente_mi', 'venda_atletas_mi', 'receita_extraordinaria_mi', 'pessoal_imagem_mi',
          'pessoal_sobre_recorrente_pct', 'resultado_atletas_mi', 'ebitda_recorrente_mi', 'ebitda_mi',
          'resultado_financeiro_mi', 'resultado_mi']
grava('indicadores.csv', campos, ind)
for l in [campos] + ind:
    print(';'.join(map(str, l)))

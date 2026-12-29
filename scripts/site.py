"""Gera docs/dados.json a partir de dados/lancamentos.csv e fontes/fontes.csv."""
import csv, json, pathlib

R = pathlib.Path(__file__).resolve().parents[1]
le = lambda p: list(csv.DictReader(open(R / p, encoding='utf-8')))
lanc = le('dados/lancamentos.csv')
natureza = {c: 'associativo' for c in sorted({x['clube'] for x in lanc})}
natureza.update({c: 'SAF' for c in ('Atlético-MG', 'Bahia', 'Botafogo', 'Coritiba', 'Cruzeiro', 'Vasco')})
natureza['Bragantino'] = 'empresa'

clubes = {}
for c in natureza:
    anos, linhas = {}, {}
    for r in (x for x in lanc if x['clube'] == c):
        conta, ano, v = r['conta'], r['ano'], float(r['valor_mil']) / 1000
        anos.setdefault(ano, {})
        anos[ano][conta] = anos[ano].get(conta, 0) + v
        l = linhas.setdefault((conta, r['descricao_original']), {'conta': conta, 'desc': r['descricao_original'], 'pag': r['pagina_pdf']})
        l[ano] = round(v, 3)
    clubes[c] = {'natureza': natureza[c], 'anos': {a: {k: round(v, 3) for k, v in d.items()} for a, d in anos.items()},
                 'linhas': list(linhas.values()),
                 'fontes': [{'doc': f['documento'], 'url': f['url']} for f in le('fontes/fontes.csv') if f['clube'] == c]}
(R / 'docs' / 'dados.json').write_text(json.dumps({'gerado_em': '2026-12-29', 'clubes': clubes}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print('docs/dados.json ok')

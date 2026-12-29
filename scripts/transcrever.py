"""Lê dados/transcricao/<clube>.txt (transcrição manual das DREs e notas, consolidado, R$ mil) e grava dados/lancamentos.csv.
1ª linha: resultado_publicado|2025|2024. Depois: conta|descrição original|2025|2024; linha sem "|" indica a página do PDF.
Receitas positivas, custos e despesas negativos. A soma de cada clube-ano precisa bater com o resultado publicado."""
import csv, pathlib, sys

raiz = pathlib.Path(__file__).resolve().parents[1]
linhas, erros = [], []
for arq in sorted((raiz / 'dados' / 'transcricao').glob('*.txt')):
    clube = arq.stem
    cab, *corpo = arq.read_text(encoding='utf-8').strip().split('\n')
    publicado = [None if x == '-' else int(x) for x in cab.split('|')[1:]]   # '-' = ano sem demonstração comparável
    soma, pag, novas = [0, 0], '', []
    for l in corpo:
        if '|' not in l:
            pag = l
            continue
        conta, desc, a, b = l.split('|')
        for i, (ano, v) in enumerate(((2025, a), (2024, b))):
            if publicado[i] is None:
                continue
            v = int(v)
            soma[i] += v
            novas.append([clube, ano, conta, desc, v, pag])
    for i, ano in enumerate((2025, 2024)):
        if publicado[i] is None:
            continue
        dif = soma[i] - publicado[i]
        if dif:
            print(f'{clube:14} {ano}: soma {soma[i]:>9} publicado {publicado[i]:>9} dif {dif}')
        if abs(dif) > 10:   # acima disso não é arredondamento
            erros.append((clube, ano, dif))
        elif dif:           # arredondamento em R$ mil da própria fonte: fica visível na base
            novas.append([clube, ano, 'arredondamento', 'Diferença de arredondamento da fonte', -dif, ''])
    linhas += novas
if erros:
    sys.exit(f'NÃO FECHOU: {erros}')
with open(raiz / 'dados' / 'lancamentos.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['clube', 'ano', 'conta', 'descricao_original', 'valor_mil', 'pagina_pdf'])
    w.writerows(linhas)
print(len({l[0] for l in linhas}), 'clubes,', len(linhas), 'linhas gravadas')

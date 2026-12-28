"""Gera os 3 cartões 1080x1350 em docs/publicacoes/ e insere o carrossel na página.
Reaproveita estilo.py e o bloco de publicar.py de base-futebol-br/analises/posts."""
import json, pathlib, re, sys
sys.path.insert(0, r'C:\Users\riule\base-futebol-br\analises\posts')
import estilo as E
import publicar as P

R = pathlib.Path(__file__).resolve().parents[1] / 'docs'
D = json.loads((R / 'dados.json').read_text(encoding='utf-8'))['clubes']
REC = ('rec_tv_premios', 'rec_comercial', 'rec_jogos', 'rec_socios', 'rec_outras', 'deducoes')
g = lambda a, *k: sum(a.get(x, 0) for x in k)

def ind(a):
    total = sum(a.values())
    ebitda = total - g(a, 'fin_receita', 'fin_despesa', 'fin_valor_justo', 'impostos_lucro', 'amortizacao', 'equivalencia')
    return {'op': ebitda - g(a, 'rec_atletas', 'custo_atletas', 'rec_extraordinaria'), 'folha': -g(a, 'pessoal') / g(a, *REC),
            'res': total, 'rec': g(a, *REC)}

I = {c: ind(v['anos']['2025']) for c, v in D.items()}
mi = lambda v: ('+' if v > 0 else '') + E.n(v)
SITE, FONTE = '1921riuler.github.io/dre-clubes-br', 'Fonte: demonstrações financeiras dos clubes, 2025.'

def cartao(i, titulo, sub, itens, nota, **kw):
    fig, ax = E.cartao(titulo, sub, SITE, FONTE, pag=i, total=3)
    E.ranking(ax, itens, y0=520, passo=108, altura=56, x_barra=330, larg=620, tam=26, **kw)
    E.nota(ax, nota, y=1090)
    E.salvar(fig, R / 'publicacoes' / f'{i}.png')

ordem = lambda k: sorted(I, key=lambda c: -I[c][k])
cartao(1, 'Quem se paga sem\nvender jogador?', 'Saldo da operação sem atletas e sem receitas extraordinárias, 2025, R$ milhões.',
       [(c, I[c]['op']) for c in ordem('op')], 'O Mundial de Clubes ajudou Flamengo e Palmeiras: não é receita de todo ano.', zero=True, fmt=mi)
cartao(2, 'Quanto vai para\nsalários e imagem', 'Parte da receita recorrente líquida, 2025.',
       [(c, I[c]['folha'], E.WARN) for c in ordem('folha')], 'Quanto maior a fatia, mais o clube depende de vender atletas ou de aporte.', fmt=E.pct)
cartao(3, 'E no fim das\ncontas?', 'Superávit ou prejuízo de 2025, R$ milhões.',
       [(c, I[c]['res']) for c in ordem('res')], 'No Atlético-MG, pesa o resultado financeiro: R$ 854 milhões negativos.', zero=True, fmt=mi)

legenda = ('Abri as DREs de cinco clubes, linha a linha. Sem vender jogador, Athletico e Atlético-MG não pagam a própria operação, '
           'em 2024 nem em 2025. O Flamengo é o único que se paga sem vender nos dois anos.')
tags = '#futebol #financas #dados #brasileirao'
(R / 'legenda.md').write_text(f'{legenda}\n\n{tags}\n', encoding='utf-8')
n = 3
imgs = ''.join(f'<img src="publicacoes/{i}.png" loading="{"eager" if i == 1 else "lazy"}" alt="Quadro {i} de {n} da publicação">' for i in range(1, n + 1))
block = (f'<!--publicacao-->\n{P.CSS}<section id="publicacao" aria-label="Publicação"><div class="pb"><div class="post"><div class="ph"><div class="av">R</div><b>@1921riuler</b><span>Publicação</span></div>'
         f'<div class="car"><div class="trk" tabindex="0">{imgs}</div><div class="ct">1/{n}</div><button class="nv pv" aria-label="Quadro anterior" hidden>‹</button><button class="nv nx" aria-label="Próximo quadro">›</button></div>'
         f'<div class="dots"><i class="on"></i><i></i><i></i></div></div><div class="side"><h2>A análise em uma publicação</h2><p class="leg">{legenda}</p><p class="tags">{tags}</p>'
         f'<p class="dica">Deslize ou use as setas para ver os quadros. Toque na imagem para ampliar.</p></div></div></section>\n<div id="lbx"><img alt=""></div>\n{P.JS}<!--/publicacao-->\n')
h = (R / 'index.html').read_text(encoding='utf-8')
h = re.sub(r'<!--publicacao-->.*?<!--/publicacao-->\n', '', h, flags=re.S).replace('</header>\n', '</header>\n' + block, 1)
(R / 'index.html').write_text(h, encoding='utf-8', newline='\n')
print('3 cartões e carrossel ok')

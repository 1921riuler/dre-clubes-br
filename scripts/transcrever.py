"""Transcrição manual das DREs e notas (consolidado, R$ mil). Formato: conta|descrição original|2025|2024.
Receitas positivas, custos e despesas negativos. Gera dados/lancamentos.csv."""
import csv, pathlib

FLA = """p.57
rec_tv_premios|Direitos de transmissão fixos|203368|141948
rec_tv_premios|Participação, exposição e performance|378797|132374
rec_tv_premios|Mídias digitais e on demand|29388|179221
rec_comercial|Licenciamento e royalties|131044|97720
rec_comercial|Patrocínio e publicidade|410252|322507
rec_jogos|Bilheteria|142490|118062
rec_jogos|Estádio|91787|66673
rec_socios|Sócio torcedor|87699|77766
rec_socios|Quadro social|35183|25298
rec_outras|Escolas esportivas|9020|7750
rec_outras|Visitação (Museu e Tour Maracanã)|26549|12126
rec_outras|Outros|25147|45595
deducoes|Impostos e contribuições|-56312|-47149
deducoes|Direito de arena|-14671|-21029
p.59
pessoal|Salários, encargos e benefícios (custo)|-525089|-386020
amortizacao|Amortização de direitos sobre atletas|-243716|-213309
jogos|Gastos com jogos e competições|-131195|-123229
pessoal|Direito de imagem|-171094|-138020
geral|Materiais|-25814|-28396
geral|Manutenção|-19486|-24607
geral|Luz, telefone e gás|-4278|-12253
geral|Serviços profissionais|-18402|-13547
amortizacao|Depreciação e amortização (custo)|-10195|-9731
geral|Água e esgoto|-12316|-9835
geral|Assessorias e consultorias (custo)|-6716|-6151
geral|Frete e transportes|-443|-207
geral|Outros custos|-25476|-23107
pessoal|Salários, encargos e benefícios (administrativo)|-89563|-61819
geral|Acordos e provisão para contingências|-10875|-15237
geral|Assessorias e consultorias (administrativo)|-19017|-19024
geral|Honorários de advogados|-4151|-6344
geral|Serviços de terceiros|-7733|-5574
geral|Outras despesas administrativas|-10946|-10492
geral|Despesas comerciais (nota 18)|-39610|-37759
p.60
amortizacao|Depreciação e amortização de outros ativos|-11371|-2210
geral|Perdas de crédito esperadas|-14647|-7336
rec_atletas|Vendas de direitos federativos|503811|102085
rec_atletas|Empréstimos de atletas|1440|1902
rec_atletas|Mecanismo de solidariedade|13490|3397
custo_atletas|Baixa do custo de atletas negociados|-184140|-29050
custo_atletas|Gastos com negociação de atletas|-67241|-31101
geral|Outras despesas operacionais|-14082|-5757
p.21
fin_receita|Receitas financeiras|53492|15370
fin_despesa|Despesas financeiras|-46501|-61556
impostos_lucro|IR e contribuição social|-14706|-2546"""

PAL = """p.30-31
rec_tv_premios|Direitos de transmissão (bruto)|200020|189708
rec_tv_premios|Premiações (bruto)|327110|69070
rec_comercial|Publicidade e patrocínio (bruto)|213653|150252
rec_comercial|Licenciamentos e franquias (bruto)|35219|38543
rec_jogos|Arrecadação de jogos (bruto)|96896|87230
rec_jogos|Contrato de superfícies - Arena|72000|81900
rec_socios|Sócio torcedor Avanti (bruto)|82015|82696
rec_socios|Arrecadação social (bruto)|79709|71411
rec_outras|Incentivos fiscais e outros|3125|1854
rec_outras|Departamentos amadores|899|792
rec_outras|Outras receitas diversas|2429|2844
rec_extraordinaria|Reversão de contingências (Real Arena)|0|71162
rec_atletas|Negociações de atletas|602208|440349
deducoes|Deduções da receita (soma das notas)|-86797|-80450
p.1 (balanço e DRE)
pessoal|Pessoal e encargos sociais|-525829|-391131
pessoal|Direito de imagem|-113843|-87293
jogos|Despesas com jogos|-53922|-30198
jogos|Despesas sócio torcedor Avanti|-6982|-5794
geral|Despesas gerais e administrativas|-191495|-203288
amortizacao|Depreciação e amortização|-19958|-18894
amortizacao|Amortização de direitos de atletas e comissão técnica|-228169|-107580
custo_atletas|Comissões, atletas e baixas|-106179|-88544
fin_receita|Receitas financeiras|154573|93932
fin_despesa|Despesas financeiras|-244287|-170388"""

CRU = """p.40
rec_jogos|Bilheteria|69430|51069
rec_socios|Programa sócio torcedor|51008|32439
rec_comercial|Patrocínio|280010|50716
rec_comercial|Publicidade|26403|7145
rec_comercial|Royalties e licenciamento|25470|15365
rec_tv_premios|Transmissão fixa e premiações|176486|138072
rec_atletas|Mecanismo de solidariedade|1855|7684
rec_atletas|Cessão temporária|1449|3182
rec_outras|Outros (solidariedade e outros)|3596|0
rec_outras|Outros|13137|1920
deducoes|Impostos, contribuições e cancelamentos|-49669|-24878
p.41
pessoal|Salários, imagem, encargos e benefícios (custo)|-362276|-200355
jogos|Custos diretos e indiretos com jogos|-28384|-20788
amortizacao|Amortizações do intangível|-186647|-82317
geral|Assessoria e consultoria|-2593|-331
custo_atletas|Baixa do ativo intangível|-5704|-8375
jogos|Viagens e hospedagens|-11290|-18939
jogos|Fretamentos e passagens|-18288|-28929
geral|Alimentação|-8053|-5707
amortizacao|Depreciação|-5459|-4601
jogos|Direito de arena|-8904|-6881
geral|Manutenção de campos|-1666|-2588
geral|Segurança e vigilância|-9249|-2050
geral|Manutenção geral|-26552|-11148
geral|Taxas de legalização de jogadores|-798|-874
geral|Outros custos|-4361|-1206
p.42
pessoal|Salários, encargos e benefícios (administrativo)|-4601|-13367
geral|Serviços de terceiros|-587|-12358
amortizacao|Amortizações (administrativo)|-1608|-26644
geral|Despesas comerciais|-367|0
geral|Outras despesas administrativas|-3061|-12549
custo_atletas|Baixa do custo de atletas vendidos|-7324|-32886
rec_outras|Outras receitas operacionais|360|7
rec_atletas|Transferência de atletas|28364|63978
geral|Outras despesas operacionais|-533|-228
geral|Baixa de imobilizado|0|-16
p.43
fin_receita|Receitas financeiras|8068|6568
fin_despesa|Despesas financeiras|-52563|-30037"""

CAP = """p.35
rec_tv_premios|Televisionamento|9810|30365
rec_tv_premios|Premiações e participações|13866|27193
rec_tv_premios|OTT - Rede Furacão|1090|23571
rec_jogos|Bilheteria|13356|21354
rec_jogos|Camarote|5543|4775
rec_jogos|Receitas Arena|23333|22875
rec_socios|Associados (Sócio Furacão)|48435|59330
rec_comercial|Publicidade|29265|15118
rec_comercial|Patrocínios|22727|20426
rec_outras|Loterias|2354|0
rec_outras|Loja oficial|18659|18974
rec_outras|E-commerce|3077|3366
rec_outras|Lanchonetes|26047|24374
rec_outras|Choperia|7569|1114
rec_outras|Escolas de futebol|1250|2353
rec_outras|Outras receitas operacionais|6103|12973
deducoes|Impostos e deduções|-19222|-26881
geral|Custo de mercadorias e camarotes|-23188|-21591
jogos|Operações de jogos|-16331|-16896
jogos|Operações de eventos|-10116|-3085
pessoal|Salários, encargos e benefícios (atletas)|-104972|-107629
pessoal|Direito de imagem|-37922|-28537
jogos|Viagens|-11582|-18838
geral|Gastos administrativos (custo)|-9295|-10048
amortizacao|Amortização de atletas|-45796|-44127
jogos|Custo de transmissão|-404|0
p.36
pessoal|Despesas com pessoal|-38649|-36942
amortizacao|Depreciação e amortização|-17362|-13650
geral|Despesas das atividades em geral|-61253|-76567
rec_atletas|Venda de atletas|180687|272268
rec_atletas|Transações com atletas|22614|12324
custo_atletas|Despesas com transações de atletas|-71334|-76316
custo_atletas|Baixa de direitos federativos|-29863|-19326
custo_atletas|Outras despesas com atletas|-927|-701
p.37
rec_extraordinaria|Receitas não operacionais (judiciais em 2025)|32415|2230
geral|Despesas não operacionais|310|-20932
p.38
fin_receita|Receitas financeiras|33359|13965
fin_despesa|Despesas financeiras|-54148|-53809
fin_receita|Variação cambial ativa|11096|20392
fin_despesa|Variação cambial passiva|-18730|-10032"""

CAM = """p.167-168
rec_jogos|Bilheteria|50868|80684
rec_jogos|Receitas patrimoniais|60591|59853
rec_tv_premios|Transmissão, imagem e premiação|183519|247742
rec_outras|Outras receitas de atividades esportivas|77064|11223
rec_socios|Sócio torcedor|36538|32193
rec_comercial|Patrocínios e marketing|47819|58463
rec_comercial|Venda do Manto|10393|1003
rec_outras|Receitas com projetos|0|196
rec_extraordinaria|Cessão de 10% de direitos futuros (2030-2074)|98056|0
deducoes|Impostos e contribuições|-54093|-45627
geral|Custo de mercadorias e produtos|-4487|-1103
deducoes|Diferença sem abertura na nota 26 (total impresso das deduções maior que a soma)|-1000|0
p.169
pessoal|Direito de imagem|-126064|-79720
pessoal|Salários e encargos (futebol)|-236374|-243646
amortizacao|Amortização dos direitos econômicos|-118554|-112578
custo_atletas|Custo com atletas negociados|-30979|-66898
jogos|Despesas com competições|-68725|-59514
geral|Demais custos do futebol (nota 28)|-52542|-57594
pessoal|Pessoal (patrimonial)|-5040|-3800
p.170
geral|Custos gerais (patrimonial)|-27788|-21198
geral|Custos com projetos|-852|-1159
geral|Despesas administrativas|-35831|-29551
amortizacao|Depreciação (administrativo)|-1110|-2730
pessoal|Pessoal (administrativo)|-13235|-12906
geral|Indenizações trabalhistas|-137|-429
geral|Despesas com contingências|-6281|-15613
p.169 e 122
rec_atletas|Empréstimos de atletas|2433|326
rec_atletas|Vendas de atletas|174046|146837
rec_atletas|Outras receitas com transferências|26486|35675
equivalencia|Resultado de equivalência patrimonial|-13129|0
p.170
fin_receita|Receitas financeiras|47809|38515
fin_despesa|Despesas financeiras (sem valor justo)|-329349|-257998
fin_valor_justo|Perda com valor justo|-572161|0"""

# resultado publicado na DRE consolidada: trava de conferência
PUBLICADO = {'Flamengo': (343171, -2600), 'Palmeiras': (292395, 198183), 'Cruzeiro': (-114900, -169908),
             'Athletico': (-58134, 23439), 'Atlético-MG': (-882109, -299354)}
# receita líquida/operacional publicada, para uma segunda trava
BLOCOS = dict(zip(PUBLICADO, (FLA, PAL, CRU, CAP, CAM)))

raiz = pathlib.Path(__file__).resolve().parents[1]
linhas, erros = [], []
for clube, bloco in BLOCOS.items():
    soma, pag = [0, 0], ''
    for l in bloco.split('\n'):
        if '|' not in l:
            pag = l
            continue
        conta, desc, a, b = l.split('|')
        for i, (ano, v) in enumerate(((2025, int(a)), (2024, int(b)))):
            soma[i] += v
            linhas.append([clube, ano, conta, desc, v, pag])
    for i, ano in enumerate((2025, 2024)):
        dif = soma[i] - PUBLICADO[clube][i]
        print(f'{clube:12} {ano}: soma {soma[i]:>9} publicado {PUBLICADO[clube][i]:>9} dif {dif}')
        if abs(dif) > 10:   # acima disso não é arredondamento
            erros.append((clube, ano, dif))
        elif dif:           # arredondamento em R$ mil da própria fonte: fica visível na base
            linhas.append([clube, ano, 'arredondamento', 'Diferença de arredondamento da fonte', -dif, ''])
if erros:
    raise SystemExit(f'NÃO FECHOU: {erros}')
with open(raiz / 'dados' / 'lancamentos.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['clube', 'ano', 'conta', 'descricao_original', 'valor_mil', 'pagina_pdf'])
    w.writerows(linhas)
print(len(linhas), 'linhas gravadas')

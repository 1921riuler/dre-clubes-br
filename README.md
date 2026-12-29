# DREs dos clubes brasileiros

Demonstrações de resultado dos clubes, linha a linha, em um plano de contas comum.
19 dos 20 clubes da Série A 2026, exercícios 2025 e 2024 (Mirassol só 2025).
Sem documento de 2025 até 29/12/2026: Remo (o site oficial vai até 2024).
Onde achar: sites dos clubes (abas Institucional, Transparência ou Governança) e página de finanças da Federação Paulista.

## Arquivos
- `dados/transcricao/<clube>.txt`: transcrição manual, um arquivo por clube (fonte dos demais).
- `dados/lancamentos.csv`: cada linha com a descrição original, o valor (R$ mil) e a página do PDF.
- `dados/dre_padronizada.csv`: conta x clube-ano (R$ mil).
- `dados/indicadores.csv`: indicadores comparáveis (R$ milhões).
- `fontes/fontes.csv`: documento e endereço de cada clube (os PDFs não são versionados).

## Como rodar
    python scripts/transcrever.py   # confere a soma contra o resultado publicado e grava os lançamentos
    python scripts/construir.py     # gera a DRE padronizada e os indicadores

## Plano de contas
| Conta | O que entra |
|---|---|
| rec_tv_premios | transmissão, premiações, mídia digital |
| rec_comercial | patrocínio, publicidade, licenciamento |
| rec_jogos | bilheteria, estádio e arena |
| rec_socios | sócio torcedor e quadro social |
| rec_outras | varejo, escolas, loterias, outros |
| deducoes | impostos, direito de arena e cancelamentos |
| rec_atletas | venda, empréstimo, solidariedade |
| rec_extraordinaria | itens que não se repetem (cessão de direitos futuros, reversões, ganhos judiciais) |
| pessoal | salários, encargos, benefícios e direito de imagem |
| jogos | operação de jogos, viagens, competições |
| geral | administrativo, comercial, manutenção, contingências |
| custo_atletas | baixa do valor do atleta vendido, comissões e repasses |
| amortizacao | amortização de atletas e depreciação |
| equivalencia, fin_*, impostos_lucro | abaixo da operação |
| arredondamento | diferença de até R$ 10 mil da própria fonte |

## Indicadores
- **Receita recorrente:** receitas menos deduções, sem atletas e sem extraordinários.
- **EBITDA:** resultado sem financeiro, IR, amortização/depreciação e equivalência.
- **EBITDA recorrente:** EBITDA sem venda de atletas, seus custos e extraordinários.

## Limites de comparação
- Valores **consolidados** e nominais. O Flamengo consolidado inclui a Fla-Flu (Maracanã).
- 2024 é a coluna comparativa do relatório de 2025 (em alguns clubes, reapresentada).
- 2025 inclui o Mundial de Clubes em premiações (Flamengo e Palmeiras): não é receita de todo ano.
- Cada clube classifica de um jeito. No Palmeiras, "despesas gerais" pode conter itens que outros abrem em jogos.
- Atlético-MG: as deduções impressas na nota 26 somam R$ 1.000 mil a mais que os itens; a linha está identificada.
- Atlético-MG: "outras receitas de atividades esportivas" (R$ 77 mi em 2025) não é detalhada e ficou em rec_outras.
- Botafogo: auditor se absteve de opinar. Internacional: opinião com ressalva. São Paulo: contas reprovadas no Conselho.
- Corinthians: o desconto de R$ 217 mi em parcelamento tributário (questionado pelo auditor) está em fin_receita.
- Santos: receita bruta com atletas reconstruída (saldo líquido + custos); há receita e despesa de voluntariado sem efeito caixa.
- Bahia: sócios e bilheteria publicados juntos, em rec_socios. Lido da publicação em jornal (imagem).
- Mirassol: R$ 9,4 mi de despesas operacionais sem detalhamento; o arquivo de 2024 não é comparável.
- Internacional: negociação de atletas publicada pelo líquido.
- Vasco: opinião com ressalva; efeitos da recuperação judicial em fin_receita e rec_extraordinaria. A nota imprime "Tour da Colina" mas não o soma.
- Grêmio: imagem somada a federações e material (em geral), fora do comparativo de salários; Arena em rec_extraordinaria.
- Bragantino: controlado pela Red Bull; patrocínio é 72% da receita bruta.
- Coritiba: R$ 23 mi de outras despesas operacionais sem detalhamento.
- A transcrição é manual. A trava confere o resultado final, não a classificação de cada linha.

## Página
Fica em `docs/` (GitHub Pages): https://1921riuler.github.io/dre-clubes-br/

    python scripts/site.py      # docs/dados.json
    python scripts/cartoes.py   # cartões, legenda e carrossel (usa base-futebol-br/analises/posts)
    python -m http.server --directory docs   # ver localmente

Ao mudar os dados, rever à mão as manchetes, o aviso do Mundial e as notas dos cartões, que são textos fixos.

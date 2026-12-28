# DREs dos clubes brasileiros

Demonstrações de resultado dos clubes, linha a linha, em um plano de contas comum.
Piloto: Flamengo, Palmeiras, Cruzeiro, Athletico e Atlético-MG, exercícios 2024 e 2025.

## Arquivos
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
- 2024 é a coluna comparativa do relatório de 2025 (no Palmeiras, reapresentada).
- 2025 inclui o Mundial de Clubes em premiações (Flamengo e Palmeiras): não é receita de todo ano.
- Cada clube classifica de um jeito. No Palmeiras, "despesas gerais" pode conter itens que outros abrem em jogos.
- Atlético-MG: as deduções impressas na nota 26 somam R$ 1.000 mil a mais que os itens; a linha está identificada.
- Atlético-MG: "outras receitas de atividades esportivas" (R$ 77 mi em 2025) não é detalhada e ficou em rec_outras.
- A transcrição é manual. A trava confere o resultado final, não a classificação de cada linha.

## Página
Fica em `docs/` (GitHub Pages): https://1921riuler.github.io/dre-clubes-br/

    python scripts/site.py      # docs/dados.json
    python scripts/cartoes.py   # cartões, legenda e carrossel (usa base-futebol-br/analises/posts)
    python -m http.server --directory docs   # ver localmente

Ao mudar os dados, rever à mão as manchetes, o aviso do Mundial e a legenda, que são textos fixos.

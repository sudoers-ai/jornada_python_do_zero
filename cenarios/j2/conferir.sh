# j2: cada dia soma a loja com o site, com estes dados e com os de outra semana
conferir_programa chamados/j2/vendas.py \
  --falta "chamados/j2/vendas.py sumiu: abra o chamado de novo com make cenario c=j2" \
  --linha 'Dia 01/12: R$ 200' \
  --linha 'Dia 02/12: R$ 245' \
  --linha 'Dia 03/12: R$ 245' \
  --linha 'Dia 04/12: R$ 400' \
  --linha 'Dia 05/12: R$ 200' \
  --linha 'Total da semana: R$ 1290' \
  --variante chamados/j2/vendas.csv=cenarios/j2/outros_dados/vendas.csv --hash 654e0007ded1f270

# s1: o caixa fecha quando bate e mostra a diferença quando não bate, mesmo de um centavo
conferir_programa chamados/s1/caixa.py \
  --falta "chamados/s1/caixa.py sumiu: abra o chamado de novo com make cenario c=s1" \
  --linha 'Pagamentos: 9' \
  --linha 'Total dos pagamentos: R$ 734.00' \
  --linha 'Extrato do banco: R$ 734.00' \
  --linha 'Caixa fechado: sem diferença.' \
  --variante chamados/s1/pagamentos.csv=cenarios/s1/outros_dados/pagamentos.csv --variante chamados/s1/extrato.txt=cenarios/s1/outros_dados/extrato.txt --hash 480c54076f8a6f40

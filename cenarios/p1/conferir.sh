# p1: o estado sem pedido aparece como "nenhum pedido hoje", seja qual for o estado
conferir_programa chamados/p1/ticket_medio.py \
  --falta "chamados/p1/ticket_medio.py sumiu: abra o chamado de novo com make cenario c=p1" \
  --linha 'SP: 3 pedidos, ticket médio R$ 85.13' \
  --linha 'MG: 2 pedidos, ticket médio R$ 137.45' \
  --linha 'RJ: nenhum pedido hoje' \
  --variante chamados/p1/pedidos_do_dia.csv=cenarios/p1/outros_dados/pedidos_do_dia.csv --hash e6bb3d1646be8836

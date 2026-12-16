# p2: todos os pedidos aparecem, e o do cliente sem cadastro diz isso
conferir_programa chamados/p2/pedidos_clientes.py \
  --falta "chamados/p2/pedidos_clientes.py sumiu: abra o chamado de novo com make cenario c=p2" \
  --linha 'Pedido 1021: Clara Dias' \
  --linha 'Pedido 1022: Helena Alves' \
  --linha 'Pedido 1023: cliente 16 sem cadastro' \
  --linha 'Pedido 1024: Ana Souza' \
  --linha 'Pedido 1025: Lara Martins' \
  --variante chamados/p2/pedidos_da_semana.csv=cenarios/p2/outros_dados/pedidos_da_semana.csv --hash ec9e286b0cd4ee74

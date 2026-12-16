# s2: cada cliente só com os produtos dele, e a função carrinho_de não acumula entre chamadas
conferir_programa chamados/s2/carrinho.py \
  --falta "chamados/s2/carrinho.py sumiu: abra o chamado de novo com make cenario c=s2" \
  --linha 'Ana (3): Camiseta Liga, Boné, Adesivos' \
  --linha 'Bruno (2): Caneca, Garrafa' \
  --linha 'Clara (1): Moletom' \
  --testa '[carrinho_de("Ana", [{"cliente": "Ana", "produto": "Caneca"}]) for vez in range(2)][1]' '["Caneca"]' 'chamar carrinho_de duas vezes não mistura: a segunda chamada devolve só o que é dela' \
  --testa 'carrinho_de("Ana", [{"cliente": "Ana", "produto": "Caneca"}], ["Boné"])' '["Boné", "Caneca"]' 'carrinho_de com um carrinho que já existe (itens) acrescenta nele' \
  --variante chamados/s2/itens.csv=cenarios/s2/outros_dados/itens.csv --hash 772a04220bef620f

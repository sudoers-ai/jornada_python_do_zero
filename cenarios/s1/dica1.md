**Dica 1: onde olhar.** No Python interativo (`python3`), teste `0.1 + 0.2 == 0.3`: dá `False`! E
`print(0.1 + 0.2)` mostra `0.30000000000000004`. O `float` guarda casas decimais de um jeito
aproximado. Somando muitos valores, sobra uma diferença minúscula, que o `:.2f` esconde na tela, mas
o `==` enxerga.

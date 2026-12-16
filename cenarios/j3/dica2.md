**Dica 2: o que está errado.** Com 7 dias, `range(1, 7)` dá 1, 2, 3, 4, 5 e 6: o 7 fica de fora. Para
o dia 7 entrar, o `range` precisa ir até `len(entregas) + 1`.

**Dica 2: o que está errado.** O valor padrão de um parâmetro (o `=[]` do `def`) é criado **uma vez
só**, quando o Python lê o `def`, e não a cada chamada. Toda chamada sem `itens` usa a mesma lista,
que vai crescendo. O jeito de sempre: o padrão é `None`, e a lista nova nasce dentro da função, com
`if itens is None:`.

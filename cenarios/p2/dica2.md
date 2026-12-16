**Dica 2: o que fazer.** Pergunte antes se a chave existe: `if linha["cliente"] in nomes:`. Se
existe, mostre o nome; se não (`else:`), a mensagem de sem cadastro. Outro jeito:
`nomes.get(chave)` devolve `None`, em vez de parar, quando a chave não existe.

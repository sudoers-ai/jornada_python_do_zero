**Dica 2: o que está errado.** Tudo o que o `csv.DictReader` lê vem como texto: `linha["loja"]` é
`"120"`, e não `120`. Converta cada valor com `int()` antes de somar.

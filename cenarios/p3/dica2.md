**Dica 2: o que está errado.** O arquivo está em **Latin-1** (ISO-8859-1), o padrão do Excel no
Windows, e não em UTF-8: no `open`, use `encoding="latin-1"`. E ele separa as colunas com ponto e
vírgula: o `csv.DictReader` precisa saber, com `delimiter=";"`. Sem isso, ele acha que a linha
inteira é uma coluna só, e `linha["quantidade"]` dá `KeyError`.

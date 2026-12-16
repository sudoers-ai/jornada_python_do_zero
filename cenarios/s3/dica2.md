**Dica 2: o que fazer.** Para ordenar por data, a `chave` precisa devolver uma data de verdade:
`datetime.strptime(linha["data"], "%d/%m/%Y")` (com `from datetime import datetime`) lê o texto no
formato dia/mês/ano. Outro jeito: devolver `(ano, mês, dia)`, nessa ordem. Só `(mês, dia)` não basta:
há dois anos no arquivo.

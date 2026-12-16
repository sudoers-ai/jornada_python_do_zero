**Dica 1: onde olhar.** O `linhas.sort(key=chave)` chama a função `chave` para cada linha e ordena
pelo que ela devolve. Ela devolve `linha["data"]`, um texto. E texto se ordena letra por letra, como
no dicionário: "02/01/2026" vem antes de "28/11/2025" porque o "0" vem antes do "2".

**Dica 1: onde olhar.** São dois problemas, um escondido atrás do outro. Comece pelo erro
(`UnicodeDecodeError`) e depois olhe o arquivo: `file chamados/p3/estoque_fornecedor.csv` diz que
tipo de texto ele é, e `head -3 chamados/p3/estoque_fornecedor.csv` mostra as primeiras linhas
(os acentos aparecem quebrados no terminal: é outra pista).

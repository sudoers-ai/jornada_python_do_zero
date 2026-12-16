# O carrinho de um cliente aparece no do outro

**De:** Hugo, do Site

> O relatório dos carrinhos mostra o que cada cliente pôs no carrinho. A Ana está certa, mas o
> carrinho do Bruno aparece com as coisas da Ana, e o da Clara com as dos dois. No arquivo
> (`itens.csv`) está tudo certo. Conserte a função `carrinho_de`, em `chamados/s2/carrinho.py`:
> ela tem que continuar aceitando um carrinho que já existe, no parâmetro `itens`.

**Está resolvido quando:** cada cliente aparece só com os produtos dele; chamar `carrinho_de` duas
vezes não mistura os resultados; e passar um carrinho em `itens` continua funcionando. A
conferência chama a função e roda o programa também com outros carrinhos.

## Como resolver

**1.** No terminal da disciplina, rode o programa e compare com o arquivo (`cat chamados/s2/itens.csv`):

```bash
make rodar c=s2
```

**2.** Abra `chamados/s2/carrinho.py` no editor, conserte a função (e não só a chamada dela). Rode de novo até a saída ficar certa.

**3.** Confira: `make conferir c=s2` (na Jornada, o botão **Conferir**).

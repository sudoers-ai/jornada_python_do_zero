# A planilha do fornecedor não abre

**De:** Paulo, da Logística

> Todo mês, o fornecedor manda o estoque numa planilha exportada do Excel,
> `chamados/p3/estoque_fornecedor.csv`, e o nosso programa mostra e soma. Este mês ele nem abre
> o arquivo: dá um erro de 'utf-8'. O arquivo do fornecedor é assim e vai continuar assim: quem
> muda é o programa. Conserte `chamados/p3/estoque.py`, com os acentos dos produtos certinhos.

**Está resolvido quando:** o programa mostra cada produto, com acento, e o total de unidades. A
conferência roda também com a planilha de outro mês, no mesmo formato.

## Como resolver

**1.** No terminal da disciplina, rode o programa e leia o erro:

```bash
make rodar c=p3
```

**2.** Abra `chamados/p3/estoque.py` no editor, ensine o programa a ler o arquivo do jeito que ele é. Rode de novo até a saída ficar certa.

**3.** Confira: `make conferir c=p3` (na Jornada, o botão **Conferir**).

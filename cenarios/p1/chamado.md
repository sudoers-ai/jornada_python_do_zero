# O ticket médio quebra quando um estado não vende

**De:** Eduardo, da Diretoria Comercial

> Todo dia, o programa do ticket médio mostra quanto vale, em média, um pedido de cada estado.
> Hoje o RJ não teve pedido, e o programa parou com um erro de divisão. Quando um estado não
> tiver pedido, quero a linha "RJ: nenhum pedido hoje" (com a sigla do estado), e os outros
> estados como sempre. Conserte `chamados/p1/ticket_medio.py`.

**Está resolvido quando:** aparecem os três estados, e o que não teve pedido diz "nenhum pedido
hoje". Vale para qualquer estado: a conferência roda também com outro dia, em que quem não vende é MG.

## Como resolver

**1.** No terminal da disciplina, rode o programa e leia o erro:

```bash
make rodar c=p1
```

**2.** Abra `chamados/p1/ticket_medio.py` no editor, trate o estado sem pedido antes da divisão. Rode de novo até a saída ficar certa.

**3.** Confira: `make conferir c=p1` (na Jornada, o botão **Conferir**).

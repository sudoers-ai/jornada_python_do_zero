# Um cliente sem cadastro derruba a lista de pedidos

**De:** Sônia, do Cadastro

> A lista de pedidos da semana mostra o nome de quem comprou. Hoje ela parou no meio, com um
> `KeyError`, e os pedidos depois do erro nem apareceram. É um cliente novo, que ainda não
> entrou no cadastro. Quando isso acontecer, quero a linha "Pedido 1023: cliente 16 sem cadastro"
> (com o número do pedido e o do cliente), e a lista segue até o fim. Conserte
> `chamados/p2/pedidos_clientes.py`. O cadastro (`clientes.csv`) fica como está.

**Está resolvido quando:** todos os pedidos aparecem, e o do cliente sem cadastro diz isso. A
conferência roda também com outra semana, com outros clientes novos.

## Como resolver

**1.** No terminal da disciplina, rode o programa e leia o erro:

```bash
make rodar c=p2
```

**2.** Abra `chamados/p2/pedidos_clientes.py` no editor, trate o cliente que não está no dicionário. Rode de novo até a saída ficar certa.

**3.** Confira: `make conferir c=p2` (na Jornada, o botão **Conferir**).

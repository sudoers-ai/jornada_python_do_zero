# 4 · Funções: def, parâmetros e return

> ⬅️ [Etapa 3](../03_repeticao/README.md) · [README principal](../../README.md) · Etapa 4 de 5

## Por que esta etapa

Uma regra que aparece em vários lugares, como a do frete, merece um nome. A **função** é um pedaço
de programa com nome: você escreve uma vez e usa quantas vezes quiser. Se a regra muda, muda num
lugar só.

## 📺 Vídeos desta etapa

- [Python (1.15) - Funções](https://www.youtube.com/watch?v=n_qDriajd1M&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=8) (10 min) — criar funções com `def` e `return`.
- [Python (1.16) - Funções parte 2](https://www.youtube.com/watch?v=o_pZgKb33O4&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=9) (7 min) — parâmetros e valor de retorno.
- [Python (1.17) Funções - parte 3](https://www.youtube.com/watch?v=ep43Y_KtHiY&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=10) (4 min) — uma função que usa outra.

## Passo a passo

**1. Crie o arquivo da etapa:**

```bash
touch meu/e4.py
```

Abra no editor (`code meu/e4.py` ou `nano meu/e4.py`).

**2. Uma função.** Um exemplo:

```python
def desconto(valor):
    return valor * 10 / 100

print(desconto(200))    # 20.0
print(desconto(50))     # 5.0
```

* `def desconto(valor):` cria a função `desconto`. O `valor` é o **parâmetro**: o que entra nela.
* O corpo da função tem recuo, como no `if` e no `for`.
* O `return` **devolve** o resultado para quem chamou, e a função termina ali.
* A função só roda quando alguém chama: `desconto(200)`.

**3. return não é print.**

```python
def dobro(n):
    print(n * 2)    # só mostra na tela

x = dobro(5)        # mostra 10
print(x)            # None: a função não devolveu nada
```

O `print` mostra; o `return` devolve um valor que o resto do programa pode usar. Sem `return`, a
função devolve `None` (nada).

**4. Vários parâmetros, e um if dentro da função.**

```python
def preco_final(preco, cupom):
    if cupom == "LIGA10":
        return preco - 10
    return preco

print(preco_final(50, "LIGA10"))    # 40
print(preco_final(50, ""))          # 50
```

Os valores entram na ordem dos parâmetros: `50` vai para `preco`, e `"LIGA10"` para `cupom`.

**5. Uma função pode usar outra.**

```python
def com_entrega(preco, cupom):
    return preco_final(preco, cupom) + 5
```

**6. Sua vez.** Em `meu/e4.py`, escreva duas funções:

* `frete(estado, valor)` devolve o frete de um pedido: grátis (`0`) a partir de R$ 200; abaixo
  disso, R$ 10 para SP, R$ 15 para MG e R$ 20 para RJ.
* `total(estado, valor)` devolve o valor do pedido mais o frete, usando a função `frete`.

Depois das funções, o programa usa as duas para imprimir exatamente:

```
SP, pedido de R$ 120: frete R$ 10, total R$ 130
MG, pedido de R$ 250: frete R$ 0, total R$ 250
RJ, pedido de R$ 90: frete R$ 20, total R$ 110
```

Pode chamar as funções três vezes, ou usar um `for` numa lista de pedidos, como preferir:
`pedidos = [["SP", 120], ["MG", 250], ["RJ", 90]]` é uma lista de listas, em que `pedido[0]` é o estado
e `pedido[1]` é o valor.

**O `make conferir` também chama as suas funções com outros valores**, como `frete("MG", 199)`: elas
precisam seguir a regra, e não só acertar estes três pedidos.

> **Se deu errado:** "devolveu None" quer dizer que falta o `return` (o `print` não devolve nada).
> `takes 1 positional argument but 2 were given` quer dizer que o `def` recebe menos valores do que a
> chamada manda.

## Antes de seguir

```bash
make conferir e=4
```

Saída esperada: **✅ Etapa 4 conferida**.

---

# ➡️ Continue em [trilha/05_relatorio_por_estado/README.md](../05_relatorio_por_estado/README.md)

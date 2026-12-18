# 3 · Repetição: for, somar e contar

> ⬅️ [Etapa 2](../02_decisoes_e_listas/README.md) · [README principal](../../README.md) · Etapa 3 de 5

## Por que esta etapa

Na etapa 2, para dois pedidos você escreveu o `if` duas vezes. E com 2 mil pedidos? O `for` repete
um pedaço do programa para cada item de uma lista. E, repetindo, dá para somar e contar: o total do
dia, quantos pedidos foram grandes, qual foi o maior.

## 📺 Vídeos desta etapa

- [Python (1.22) - Laços e repetições](https://www.youtube.com/watch?v=ef5vDFjsFkI&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=15) (15 min) — repetir com `for` para somar e contar.

## Passo a passo

**1. Crie o arquivo da etapa:**

```bash
touch meu/e3.py
```

Abra no editor (`code meu/e3.py` ou `nano meu/e3.py`).

**2. Repetir com for.** Um exemplo:

```python
produtos = ["Camiseta", "Caneca", "Boné"]
for produto in produtos:
    print("Temos:", produto)
print("Fim da lista.")
```

A cada volta, `produto` vale um item da lista: primeiro "Camiseta", depois "Caneca", depois "Boné".
O que tem recuo se repete; o `print("Fim da lista.")`, sem recuo, roda uma vez só, depois do `for`.

**3. Contar com range.**

```python
for numero in range(1, 4):
    print(numero)
```

Mostra 1, 2 e 3. O `range` para **antes** do segundo número: `range(1, 4)` vai de 1 a 3. Guarde isso:
muito defeito nasce aí.

**4. Somar e contar.** Uma variável começa em 0, **antes** do `for`, e cresce a cada volta:

```python
precos = [30, 45, 12]
total = 0
caros = 0
for preco in precos:
    total = total + preco
    if preco >= 40:
        caros = caros + 1
print("Total:", total)    # 87
print("Caros:", caros)    # 1
```

`total = total + preco` quer dizer: o novo total é o total de antes mais este preço. Dá para escrever
mais curto: `total += preco`.

**5. Numerar e achar o maior.**

```python
numero = 1
maior = precos[0]
for preco in precos:
    print(f"{numero}. R$ {preco}")
    numero = numero + 1
    if preco > maior:
        maior = preco
print("Maior:", maior)    # 45
```

O `maior` começa com o primeiro preço, e troca sempre que aparece um maior. (O Python também tem
`max(precos)`, que faz o mesmo. Pode usar.)

**6. Sua vez.** `meu/e3.py` começa com a lista dos pedidos do dia, em reais:
`valores = [120, 45, 300, 80, 210, 60]`. A saída tem que ser exatamente esta:

```
Pedido 1: R$ 120
Pedido 2: R$ 45
Pedido 3: R$ 300
Pedido 4: R$ 80
Pedido 5: R$ 210
Pedido 6: R$ 60
Total: R$ 815
Pedidos de R$ 100 ou mais: 3
Maior pedido: R$ 300
```

As regras: a lista se chama `valores`, e tudo sai dela com `for`: nada de 815 escrito à mão. **O
`make conferir` troca a lista por outra e roda de novo**: o programa tem que acertar com qualquer lista.

> **Se deu errado:** "Pedido 0" quer dizer que o contador começou do 0. Total igual ao último pedido
> quer dizer que o `total = 0` ficou dentro do `for` (com recuo) e zera a cada volta: ele vai antes,
> sem recuo.

## Antes de seguir

```bash
make conferir e=3
```

Saída esperada: **✅ Etapa 3 conferida**.

---

# ➡️ Continue em [trilha/04_funcoes/README.md](../04_funcoes/README.md)

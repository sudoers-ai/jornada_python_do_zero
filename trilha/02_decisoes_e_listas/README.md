# 2 · Decisões e listas: if e listas

> ⬅️ [Etapa 1](../01_primeiro_programa/README.md) · [README principal](../../README.md) · Etapa 2 de 5

## Por que esta etapa

Até aqui, o programa faz sempre a mesma coisa. Na vida real, ele decide: entrega ou não entrega,
cobra frete ou não. Para isso existe o `if`. E a loja não tem um estado só: tem vários, guardados
numa **lista**.

## 📺 Vídeos desta etapa

- [Python (1.13) - Operadores](https://www.youtube.com/watch?v=LVdG3_aZvIk&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=6) (7 min) — as comparações (`==`, `>=`, `!=`) e os operadores.
- [Python (1,14) - Listas, tuplas, sets e dicionários](https://www.youtube.com/watch?v=O2inXBvcvrQ&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=7) (21 min) — listas (a parte de dicionários volta na etapa 5).
- [Python (1.21) - Instruções e condicionais](https://www.youtube.com/watch?v=1tKtRBDBU04&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=14) (10 min) — decidir com `if`, `elif` e `else`.

## Passo a passo

**1. Crie o arquivo da etapa:**

```bash
touch meu/e2.py
```

Abra no editor (`code meu/e2.py` ou `nano meu/e2.py`). Nesta etapa, tudo vai em `meu/e2.py`: pode
testar os exemplos nele e apagar depois.

**2. Comparar.** O Python responde `True` (verdadeiro) ou `False` (falso):

```python
print(250 >= 200)    # True
print("SP" == "RJ")  # False
```

O que vem depois de `#` é um **comentário**: o Python ignora, é um recado para quem lê. Para comparar,
são **dois** iguais (`==`); um só (`=`) é guardar. Também tem `!=` (diferente), `>`, `<`, `>=` e `<=`.

**3. Decidir com if.** Um exemplo:

```python
temperatura = 31
if temperatura >= 30:
    print("Calor: destaque o boné na vitrine.")
elif temperatura >= 20:
    print("Clima bom: destaque a camiseta.")
else:
    print("Frio: destaque o moletom.")
```

* A linha do `if` termina com **dois-pontos** (`:`).
* O que o `if` manda fazer fica **4 espaços para dentro**. É o **recuo**: é por ele que o Python
  sabe o que está dentro do `if`.
* `elif` quer dizer "senão, se"; `else`, "senão". Só um dos caminhos roda.

Troque a temperatura para 15, rode de novo e veja a resposta mudar.

**4. Listas.** Vários valores, em ordem, num nome só:

```python
produtos = ["Camiseta", "Caneca", "Boné"]
print(len(produtos))     # 3: quantos itens a lista tem
print(produtos[0])       # Camiseta: a contagem começa no 0
print(produtos[-1])      # Boné: o -1 é o último
produtos.append("Adesivo")   # acrescenta no fim
print(produtos)          # ['Camiseta', 'Caneca', 'Boné', 'Adesivo']
if "Caneca" in produtos:
    print("Tem caneca.")
```

O `in` pergunta se um valor está na lista, e responde `True` ou `False`.

**5. Sua vez.** Apague os exemplos de `meu/e2.py`. Comece com a lista
`estados = ["SP", "MG", "RJ"]` e faça o programa imprimir exatamente:

```
A Liga entrega em 3 estados.
O primeiro é SP e o último é RJ.
Agora são 4 estados, com ES no fim da lista.
Pedido para BA: ainda não entregamos.
Pedido para MG: entregamos.
Pedido de R$ 250: frete grátis.
Pedido de R$ 80: frete de R$ 20.
```

As regras:

* o 3, o SP e o RJ saem da lista (com `len`, `[0]` e `[-1]`), e não escritos à mão;
* o ES entra na lista com `append`, e a linha 3 usa `len` e `[-1]` de novo;
* as linhas 4 e 5 decidem com `if`, `in` e `else`: use uma variável com o estado do pedido, e a
  mesma regra serve para qualquer estado (troque BA por SP e veja a resposta mudar);
* o frete: a partir de R$ 200, é grátis; abaixo disso, é R$ 20. Use uma variável para o valor de
  cada pedido (250 e 80) e um `if` para cada um.

> **Se deu errado:** `IndentationError` quer dizer que o recuo está errado: a linha logo abaixo de um
> `if` (ou `else`) precisa começar com 4 espaços. `SyntaxError` na linha do `if` costuma ser a falta
> dos dois-pontos no fim.

## Antes de seguir

```bash
make conferir e=2
```

Saída esperada: **✅ Etapa 2 conferida**.

---

# ➡️ Continue em [trilha/03_repeticao/README.md](../03_repeticao/README.md)

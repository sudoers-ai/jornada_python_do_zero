# 1 · O primeiro programa: print e variáveis

> ⬅️ [README principal](../../README.md) · Etapa 1 de 5

## Por que esta etapa

Um programa é uma lista de ordens para o computador, escritas num arquivo, uma por linha. O
Python lê o arquivo de cima para baixo e faz o que cada linha manda. Nesta etapa você escreve o
seu primeiro programa: ele mostra na tela o resumo do dia da loja da Liga Sudoers, com uma conta
que ele mesmo faz.

## 📺 Vídeos desta etapa

- [Do SQL ao Machine Learning: sua Jornada em Dados começa aqui](https://www.youtube.com/watch?v=aQd5_vcn18U&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=1) (2 min) — a visão geral da Jornada, para saber onde você está.
- [Python (1.10) - Comandos e funções importantes](https://www.youtube.com/watch?v=M9a9kLTjtw4&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=3) (21 min) — o `print` e os primeiros comandos do Python.
- [Python (1.11) - Comandos e funções importantes (parte 2)](https://www.youtube.com/watch?v=ejx9GIEYm7Y&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=4) (7 min) — mais comandos e funções do dia a dia.
- [Python (1.12) - Tipos de dados](https://www.youtube.com/watch?v=AXJEvDkK6EY&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=5) (23 min) — texto e número, e por que não se somam.

## Passo a passo

**1. Confira o terreno:**

```bash
make verificar
```

Saída esperada: ✅ para python3, make e bash, e no fim **Terreno pronto**.

> **Se deu errado:** "python3 não encontrado" quer dizer que falta instalar o Python. Veja os
> pré-requisitos no [README principal](../../README.md#-pré-requisitos).

**2. Converse com o Python.** Abra o Python interativo:

```bash
python3
```

Aparece `>>>`: o Python está esperando uma ordem. Digite cada linha abaixo e aperte Enter:

```python
2 + 3
12 * 45
print("Olá, Liga!")
```

Ele responde `5`, `540` e `Olá, Liga!`. O `print` mostra na tela o que está entre os parênteses.
Para sair, digite `exit()` e aperte Enter.

**3. Crie o seu primeiro arquivo.** Um programa de verdade fica num arquivo que termina em `.py`. Os
seus ficam na pasta `meu/`, que o git ignora: o que é seu nunca vai para o repositório do curso.
Crie a pasta e o arquivo com este bloco:

```bash
mkdir -p meu
echo 'print("Olá! Este é o meu primeiro programa.")' > meu/e1.py
```

**4. Rode o programa:**

```bash
make rodar e=1
```

Saída esperada: **Olá! Este é o meu primeiro programa.** e, no fim, **✅ O programa rodou até o fim**.
O `make rodar e=1` roda `python3 meu/e1.py` com duas ajudas: para o programa se ele passar de 10
segundos e explica os erros em português. Na Jornada, é o botão **rodar** da aba **Comandos**, com a
caixa **e**.

**5. Abra o arquivo no editor.** Daqui para a frente, você escreve os programas num editor:

* **VS Code** (recomendado): `code meu/e1.py`. No Windows, ele precisa da extensão **WSL** (veja os
  pré-requisitos).
* **nano**, no próprio terminal: `nano meu/e1.py`. Escreva, salve com **Ctrl+O** e Enter, e saia com
  **Ctrl+X**.

Escreva sempre em `meu/e1.py`, salve, e rode de novo com `make rodar e=1`.

**6. Variáveis: um nome para um valor.** Veja este exemplo, de uma loja de canecas (não é o exercício):

```python
produto = "Caneca"
preco = 30
quantidade = 4
total = preco * quantidade
print("Produto:", produto)
print(f"{quantidade} canecas custam R$ {total}")
```

Ele mostra:

```
Produto: Caneca
4 canecas custam R$ 120
```

* `produto = "Caneca"` guarda o texto "Caneca" com o nome `produto`. O `=` quer dizer "guarde".
* Texto vai entre aspas; número, sem aspas. `"30"` é um texto, e `30` é um número.
* As contas: `+` (mais), `-` (menos), `*` (vezes) e `/` (dividido).
* `print("Produto:", produto)` mostra os dois valores, separados por um espaço.
* `f"..."` é o **f-string**: o que está entre chaves, como `{total}`, vira o valor da variável.

**7. Erre de propósito.** No editor, apague a última aspa do `print` (a que vem antes do `)`), salve
e rode `make rodar e=1`. O Python mostra o erro em inglês, e a última linha explica em português:
**uma aspa abriu e não fechou**, com o número da linha. Ponha a aspa de volta e rode de novo. Errar
faz parte: o importante é ler a mensagem.

**8. Sua vez.** Agora `meu/e1.py` vai mostrar o resumo do dia da loja. Use três variáveis: `loja`, com o
texto `Liga Sudoers`; `pedidos`, com `12`; e `preco`, com `45` (o preço da camiseta). O faturamento é
**uma conta** do programa, `pedidos * preco`: não escreva 540 na mão. A saída tem que ser exatamente
esta, linha por linha:

```
Olá! Este é o meu primeiro programa.
Loja: Liga Sudoers
A Liga entrega em SP, MG e RJ.
Pedidos hoje: 12
Preço da camiseta: R$ 45
Faturamento do dia: R$ 540
```

Maiúsculas, acentos e espaços contam. Rode com `make rodar e=1` até ficar igual.

> **Se deu errado:** `NameError: name 'pedido' is not defined` quer dizer que um nome não bate: você
> criou `pedidos` e usou `pedido`. Os nomes precisam ser iguais, letra por letra.

## Antes de seguir

```bash
make conferir e=1
```

Saída esperada: **✅ Etapa 1 conferida**. Se não, a última linha diz o que está diferente (uma linha
que falta, um número errado, um erro do Python). Na Jornada, o **Conferir** da tela **Meu trabalho**
roda este mesmo comando, e só o clique nesse botão conta para a entrega.

---

# ➡️ Continue em [trilha/02_decisoes_e_listas/README.md](../02_decisoes_e_listas/README.md)

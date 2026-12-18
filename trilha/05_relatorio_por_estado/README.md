# 5 · O relatório por estado: CSV e dicionários

> ⬅️ [Etapa 4](../04_funcoes/README.md) · [README principal](../../README.md) · Etapa 5 de 5

## Por que esta etapa

Os pedidos de verdade não ficam escritos no programa: ficam num arquivo. O `dados/pedidos.csv` tem os
pedidos da semana, e a diretoria quer saber, por estado, quantos pedidos foram e quanto vendeu. Para
juntar os valores por estado, você usa um **dicionário**.

## 📺 Vídeos desta etapa

- [Python (1,14) - Listas, tuplas, sets e dicionários](https://www.youtube.com/watch?v=O2inXBvcvrQ&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=7) (21 min) — a parte de dicionários, para juntar os valores por estado.
- [Python (1.23) - Manipulação de Arquivos](https://www.youtube.com/watch?v=gC1aINXOHoo&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=16) (19 min) — abrir e ler arquivos, como o CSV de pedidos.
- [Python (1.25) - Módulos e Pacotes](https://www.youtube.com/watch?v=dd0xaaw7bW0&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=18) (7 min) — o `import`, que traz o módulo `csv`.

## Passo a passo

**1. Crie o arquivo da etapa e olhe os dados:**

```bash
touch meu/e5.py
head -5 dados/pedidos.csv
```

Abra `meu/e5.py` no editor. O `head -5` mostra as 5 primeiras linhas do arquivo. É um **CSV**: a
primeira linha tem os nomes das colunas (`pedido`, `data`, `cliente`, `estado`, `produto`,
`quantidade` e `valor`), e cada linha depois dela é um pedido, com as colunas separadas por vírgula.

**2. Dicionários.** Um dicionário guarda pares **chave → valor**:

```python
estoque = {"Camiseta": 40, "Caneca": 25}
print(estoque["Caneca"])            # 25: o valor da chave "Caneca"
estoque["Boné"] = 60                # uma chave nova
estoque["Caneca"] = estoque["Caneca"] - 1    # muda o valor: 24
print(estoque.get("Moletom", 0))    # 0: a chave não existe, devolve o padrão
for produto in sorted(estoque):     # as chaves, em ordem alfabética
    print(produto, estoque[produto])
```

**3. Ler o CSV.**

```python
import csv

with open("dados/pedidos.csv", encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        print(linha["pedido"], linha["estado"], linha["valor"])
```

* `import csv` traz o módulo que lê CSV (ele já vem com o Python).
* `with open(...) as arquivo:` abre o arquivo e fecha sozinho no fim do bloco. O caminho
  `dados/pedidos.csv` é a partir da pasta da disciplina, de onde o `make rodar` roda.
* O `csv.DictReader` entrega cada linha como um dicionário, com as colunas como chaves.
* Tudo vem como **texto**: `linha["valor"]` é `"119.80"`. Para somar, converta: `float(linha["valor"])`.

**4. Contar por chave.** Um exemplo que conta os pedidos de cada produto (não é o exercício):

```python
por_produto = {}
with open("dados/pedidos.csv", encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        produto = linha["produto"]
        por_produto[produto] = por_produto.get(produto, 0) + 1
for produto in sorted(por_produto):
    print(produto, por_produto[produto])
```

O `.get(produto, 0)` devolve o que já foi contado, ou 0 se o produto ainda não apareceu.

**5. Duas casas decimais.** No f-string, `:.2f` mostra o número com 2 casas: `f"{1234.5:.2f}"` dá
`1234.50`.

**6. Sua vez.** `meu/e5.py` lê `dados/pedidos.csv` e imprime exatamente:

```
Relatório de pedidos por estado
MG: 6 pedidos, R$ 629.30
RJ: 5 pedidos, R$ 424.30
SP: 9 pedidos, R$ 826.40
Total: 20 pedidos, R$ 1880.00
```

As regras: os estados em ordem alfabética; os valores com 2 casas; um dicionário (ou dois: um para
contar, outro para somar) junta os valores por estado; e o arquivo é lido pelo caminho
`dados/pedidos.csv`. **O `make conferir` roda o seu programa também com outro arquivo de pedidos**:
os números têm que sair do CSV.

> **Se deu errado:** `TypeError` numa soma quer dizer que faltou o `float()` (o valor veio como
> texto). `FileNotFoundError` quer dizer que o caminho está errado: rode com `make rodar e=5`, da
> pasta da disciplina.

## Antes de seguir

```bash
make conferir e=5
make status
```

O `make status` deve terminar com **🏁 Trilha concluída**.

---

# ➡️ Agora, os chamados: volte ao [README principal](../../README.md#-chamados-do-dia-a-dia) e abra o `j1`

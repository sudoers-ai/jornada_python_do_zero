**Dica 3: como resolver.** O `for` certo:

```python
for estado in ESTADOS:
    lista = valores[estado]
    if len(lista) == 0:
        print(f"{estado}: nenhum pedido hoje")
    else:
        media = sum(lista) / len(lista)
        print(f"{estado}: {len(lista)} pedidos, ticket médio R$ {media:.2f}")
```

Corrija no editor, ou cole no terminal da disciplina este bloco, que escreve o programa já consertado:

```bash
cd chamados/p1
cat > ticket_medio.py <<'FIM'
# Ticket médio do dia, por estado: quanto vale, em média, um pedido.
# Quem escreveu: o time Comercial. Para rodar: make rodar c=p1
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)
ESTADOS = ["SP", "MG", "RJ"]

valores = {"SP": [], "MG": [], "RJ": []}
with open(os.path.join(PASTA, "pedidos_do_dia.csv"), encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        valores[linha["estado"]].append(float(linha["valor"]))

for estado in ESTADOS:
    lista = valores[estado]
    if len(lista) == 0:
        print(f"{estado}: nenhum pedido hoje")
    else:
        media = sum(lista) / len(lista)
        print(f"{estado}: {len(lista)} pedidos, ticket médio R$ {media:.2f}")
FIM
python3 ticket_medio.py
cd ../..
```

Depois, `make conferir c=p1` (na Jornada, o botão **Conferir**).

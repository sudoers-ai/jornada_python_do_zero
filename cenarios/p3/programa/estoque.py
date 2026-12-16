# O estoque do fornecedor, produto por produto, e o total de unidades.
# Quem escreveu: o time de Compras. Para rodar: make rodar c=p3
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)

total = 0
with open(os.path.join(PASTA, "estoque_fornecedor.csv"), encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        quantidade = int(linha["quantidade"])
        print(f"{linha['produto']}: {quantidade} unidades")
        total = total + quantidade

print(f"Total: {total} unidades")

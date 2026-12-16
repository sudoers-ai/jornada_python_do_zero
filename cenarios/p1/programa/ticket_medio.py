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
    media = sum(lista) / len(lista)
    print(f"{estado}: {len(lista)} pedidos, ticket médio R$ {media:.2f}")

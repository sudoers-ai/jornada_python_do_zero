# Vendas da semana, dia a dia: a loja física mais o site.
# Quem escreveu: o time do Financeiro. Para rodar: make rodar c=j2
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)

total = 0
with open(os.path.join(PASTA, "vendas.csv"), encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        do_dia = linha["loja"] + linha["site"]
        print(f"Dia {linha['dia']}: R$ {do_dia}")
        total = total + int(do_dia)

print(f"Total da semana: R$ {total}")

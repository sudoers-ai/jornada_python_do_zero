# Entregas da semana, dia a dia, e o total.
# Quem escreveu: o time da Logística. Para rodar: make rodar c=j3
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)

datas = []
entregas = []
with open(os.path.join(PASTA, "entregas.csv"), encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        datas.append(linha["data"])
        entregas.append(int(linha["entregas"]))

total = 0
for dia in range(1, len(entregas)):
    print(f"Dia {dia} ({datas[dia - 1]}): {entregas[dia - 1]} entregas")
    total = total + entregas[dia - 1]

print(f"Total: {total} entregas em {len(entregas)} dias")

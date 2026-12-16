# Fechamento do caixa: a soma dos pagamentos do dia tem que bater com o extrato do banco.
# Quem escreveu: o time da Contabilidade. Para rodar: make rodar c=s1
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)

total = 0.0
quantos = 0
with open(os.path.join(PASTA, "pagamentos.csv"), encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        total = total + float(linha["valor"])
        quantos = quantos + 1

with open(os.path.join(PASTA, "extrato.txt"), encoding="utf-8") as arquivo:
    extrato = float(arquivo.read())

print(f"Pagamentos: {quantos}")
print(f"Total dos pagamentos: R$ {total:.2f}")
print(f"Extrato do banco: R$ {extrato:.2f}")
if total == extrato:
    print("Caixa fechado: sem diferença.")
else:
    print(f"Caixa aberto: diferença de R$ {total - extrato:.2f}")

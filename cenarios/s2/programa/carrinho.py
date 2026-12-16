# Os carrinhos do site: os produtos de cada cliente, juntos.
# Quem escreveu: o time do Site. Para rodar: make rodar c=s2
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)


def carrinho_de(cliente, linhas, itens=[]):
    """Junta os produtos de um cliente. Se ele já tem um carrinho, passe em itens."""
    for linha in linhas:
        if linha["cliente"] == cliente:
            itens.append(linha["produto"])
    return itens


with open(os.path.join(PASTA, "itens.csv"), encoding="utf-8") as arquivo:
    linhas = list(csv.DictReader(arquivo))

clientes = []
for linha in linhas:
    if linha["cliente"] not in clientes:
        clientes.append(linha["cliente"])

for cliente in clientes:
    itens = carrinho_de(cliente, linhas)
    print(f"{cliente} ({len(itens)}): {', '.join(itens)}")

# Quem fez cada pedido da semana: o número do pedido e o nome do cliente.
# Quem escreveu: o time de Cadastro. Para rodar: make rodar c=p2
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)

nomes = {}
with open(os.path.join(PASTA, "clientes.csv"), encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        nomes[linha["cliente_id"]] = linha["nome"]

with open(os.path.join(PASTA, "pedidos_da_semana.csv"), encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        nome = nomes[linha["cliente"]]
        print(f"Pedido {linha['pedido']}: {nome}")

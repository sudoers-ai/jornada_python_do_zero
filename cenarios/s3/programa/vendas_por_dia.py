# Vendas por dia, da mais antiga para a mais nova, para o relatório da diretoria.
# Quem escreveu: o time de Dados. Para rodar: make rodar c=s3
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)


def chave(linha):
    """Por onde ordenar: a data da venda."""
    return linha["data"]


with open(os.path.join(PASTA, "vendas_por_dia.csv"), encoding="utf-8") as arquivo:
    linhas = list(csv.DictReader(arquivo))

linhas.sort(key=chave)

print("Vendas por dia, da mais antiga para a mais nova:")
for linha in linhas:
    print(f"{linha['data']}: R$ {linha['valor']}")
print(f"Período: de {linhas[0]['data']} a {linhas[-1]['data']}")

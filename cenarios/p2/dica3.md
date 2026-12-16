**Dica 3: como resolver.** O `for` dos pedidos, certo:

```python
    for linha in csv.DictReader(arquivo):
        if linha["cliente"] in nomes:
            print(f"Pedido {linha['pedido']}: {nomes[linha['cliente']]}")
        else:
            print(f"Pedido {linha['pedido']}: cliente {linha['cliente']} sem cadastro")
```

Corrija no editor, ou cole no terminal da disciplina este bloco, que escreve o programa já consertado:

```bash
cd chamados/p2
cat > pedidos_clientes.py <<'FIM'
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
        if linha["cliente"] in nomes:
            print(f"Pedido {linha['pedido']}: {nomes[linha['cliente']]}")
        else:
            print(f"Pedido {linha['pedido']}: cliente {linha['cliente']} sem cadastro")
FIM
python3 pedidos_clientes.py
cd ../..
```

Depois, `make conferir c=p2` (na Jornada, o botão **Conferir**).

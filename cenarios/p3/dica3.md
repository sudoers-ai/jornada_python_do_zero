**Dica 3: como resolver.** As duas linhas certas:

```python
with open(os.path.join(PASTA, "estoque_fornecedor.csv"), encoding="latin-1") as arquivo:
    for linha in csv.DictReader(arquivo, delimiter=";"):
```

Corrija no editor, ou cole no terminal da disciplina este bloco, que escreve o programa já consertado:

```bash
cd chamados/p3
cat > estoque.py <<'FIM'
# O estoque do fornecedor, produto por produto, e o total de unidades.
# Quem escreveu: o time de Compras. Para rodar: make rodar c=p3
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)

total = 0
with open(os.path.join(PASTA, "estoque_fornecedor.csv"), encoding="latin-1") as arquivo:
    for linha in csv.DictReader(arquivo, delimiter=";"):
        quantidade = int(linha["quantidade"])
        print(f"{linha['produto']}: {quantidade} unidades")
        total = total + quantidade

print(f"Total: {total} unidades")
FIM
python3 estoque.py
cd ../..
```

Depois, `make conferir c=p3` (na Jornada, o botão **Conferir**).

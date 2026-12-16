**Dica 3: como resolver.** A função certa:

```python
def carrinho_de(cliente, linhas, itens=None):
    """Junta os produtos de um cliente. Se ele já tem um carrinho, passe em itens."""
    if itens is None:
        itens = []
    for linha in linhas:
        if linha["cliente"] == cliente:
            itens.append(linha["produto"])
    return itens
```

Corrija no editor, ou cole no terminal da disciplina este bloco, que escreve o programa já consertado:

```bash
cd chamados/s2
cat > carrinho.py <<'FIM'
# Os carrinhos do site: os produtos de cada cliente, juntos.
# Quem escreveu: o time do Site. Para rodar: make rodar c=s2
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)


def carrinho_de(cliente, linhas, itens=None):
    """Junta os produtos de um cliente. Se ele já tem um carrinho, passe em itens."""
    if itens is None:
        itens = []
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
FIM
python3 carrinho.py
cd ../..
```

Depois, `make conferir c=s2` (na Jornada, o botão **Conferir**).

**Dica 3: como resolver.** A função `chave` certa (e o `import` lá em cima):

```python
from datetime import datetime


def chave(linha):
    """Por onde ordenar: a data da venda."""
    return datetime.strptime(linha["data"], "%d/%m/%Y")
```

Corrija no editor, ou cole no terminal da disciplina este bloco, que escreve o programa já consertado:

```bash
cd chamados/s3
cat > vendas_por_dia.py <<'FIM'
# Vendas por dia, da mais antiga para a mais nova, para o relatório da diretoria.
# Quem escreveu: o time de Dados. Para rodar: make rodar c=s3
import csv
import os
from datetime import datetime

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)


def chave(linha):
    """Por onde ordenar: a data da venda."""
    return datetime.strptime(linha["data"], "%d/%m/%Y")


with open(os.path.join(PASTA, "vendas_por_dia.csv"), encoding="utf-8") as arquivo:
    linhas = list(csv.DictReader(arquivo))

linhas.sort(key=chave)

print("Vendas por dia, da mais antiga para a mais nova:")
for linha in linhas:
    print(f"{linha['data']}: R$ {linha['valor']}")
print(f"Período: de {linhas[0]['data']} a {linhas[-1]['data']}")
FIM
python3 vendas_por_dia.py
cd ../..
```

Depois, `make conferir c=s3` (na Jornada, o botão **Conferir**).

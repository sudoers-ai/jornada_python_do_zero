**Dica 3: como resolver.** O `for` certo:

```python
for dia in range(1, len(entregas) + 1):
```

(Outro jeito: `for dia, quantas in enumerate(entregas, start=1):`, que numera a partir de 1 sem
conta nenhuma.) Corrija no editor, ou cole no terminal da disciplina este bloco, que escreve o
programa já consertado:

```bash
cd chamados/j3
cat > entregas.py <<'FIM'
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
for dia in range(1, len(entregas) + 1):
    print(f"Dia {dia} ({datas[dia - 1]}): {entregas[dia - 1]} entregas")
    total = total + entregas[dia - 1]

print(f"Total: {total} entregas em {len(entregas)} dias")
FIM
python3 entregas.py
cd ../..
```

Depois, `make conferir c=j3` (na Jornada, o botão **Conferir**).

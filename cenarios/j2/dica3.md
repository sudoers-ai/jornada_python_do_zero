**Dica 3: como resolver.** A linha certa converte os dois valores antes do `+`. Com `do_dia` já
número, o `int()` do total não é mais preciso:

```python
        do_dia = int(linha["loja"]) + int(linha["site"])
```

Corrija no editor, ou cole no terminal da disciplina este bloco, que escreve o programa já consertado:

```bash
cd chamados/j2
cat > vendas.py <<'FIM'
# Vendas da semana, dia a dia: a loja física mais o site.
# Quem escreveu: o time do Financeiro. Para rodar: make rodar c=j2
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)

total = 0
with open(os.path.join(PASTA, "vendas.csv"), encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        do_dia = int(linha["loja"]) + int(linha["site"])
        print(f"Dia {linha['dia']}: R$ {do_dia}")
        total = total + do_dia

print(f"Total da semana: R$ {total}")
FIM
python3 vendas.py
cd ../..
```

Depois, `make conferir c=j2` (na Jornada, o botão **Conferir**).

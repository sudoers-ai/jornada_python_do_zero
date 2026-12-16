**Dica 3: como resolver.** Com Decimal, o total começa em `Decimal("0")`, e cada valor (do CSV e do
extrato) vira Decimal a partir do texto:

```python
from decimal import Decimal

total = Decimal("0")
total = total + Decimal(linha["valor"])
extrato = Decimal(arquivo.read().strip())
```

O `:.2f` dos prints funciona igual com Decimal. Corrija no editor, ou cole no terminal da disciplina
este bloco, que escreve o programa já consertado:

```bash
cd chamados/s1
cat > caixa.py <<'FIM'
# Fechamento do caixa: a soma dos pagamentos do dia tem que bater com o extrato do banco.
# Quem escreveu: o time da Contabilidade. Para rodar: make rodar c=s1
import csv
import os
from decimal import Decimal

PASTA = os.path.dirname(os.path.abspath(__file__))   # a pasta deste programa (para achar o CSV)

total = Decimal("0")
quantos = 0
with open(os.path.join(PASTA, "pagamentos.csv"), encoding="utf-8") as arquivo:
    for linha in csv.DictReader(arquivo):
        total = total + Decimal(linha["valor"])
        quantos = quantos + 1

with open(os.path.join(PASTA, "extrato.txt"), encoding="utf-8") as arquivo:
    extrato = Decimal(arquivo.read().strip())

print(f"Pagamentos: {quantos}")
print(f"Total dos pagamentos: R$ {total:.2f}")
print(f"Extrato do banco: R$ {extrato:.2f}")
if total == extrato:
    print("Caixa fechado: sem diferença.")
else:
    print(f"Caixa aberto: diferença de R$ {total - extrato:.2f}")
FIM
python3 caixa.py
cd ../..
```

Depois, `make conferir c=s1` (na Jornada, o botão **Conferir**).

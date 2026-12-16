**Dica 3: como resolver.** O `print` do `if` fica 8 espaços para dentro (4 do `for` e mais 4 do
`if`), e o `else` ganha os dois-pontos:

```python
    if estado in ["SP", "MG", "RJ"]:
        print(f"Olá, {nome}! O seu pedido chega em até 3 dias úteis.")
    else:
```

Corrija no editor, ou cole no terminal da disciplina este bloco, que escreve o programa já consertado:

```bash
cd chamados/j1
cat > boas_vindas.py <<'FIM'
# Boas-vindas aos clientes novos da semana.
# Quem escreveu: o time do Atendimento. Para rodar: make rodar c=j1

clientes = ["Ana", "Bruno", "Clara"]
estados = ["SP", "MG", "BA"]

for i in range(len(clientes)):
    nome = clientes[i]
    estado = estados[i]
    if estado in ["SP", "MG", "RJ"]:
        print(f"Olá, {nome}! O seu pedido chega em até 3 dias úteis.")
    else:
        print(f"Olá, {nome}! Ainda não entregamos em {estado}, mas avisamos quando chegar.")
FIM
python3 boas_vindas.py
cd ../..
```

Depois, `make conferir c=j1` (na Jornada, o botão **Conferir**).

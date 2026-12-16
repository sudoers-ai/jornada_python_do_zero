# Boas-vindas aos clientes novos da semana.
# Quem escreveu: o time do Atendimento. Para rodar: make rodar c=j1

clientes = ["Ana", "Bruno", "Clara"]
estados = ["SP", "MG", "BA"]

for i in range(len(clientes)):
    nome = clientes[i]
    estado = estados[i]
    if estado in ["SP", "MG", "RJ"]:
    print(f"Olá, {nome}! O seu pedido chega em até 3 dias úteis.")
    else
        print(f"Olá, {nome}! Ainda não entregamos em {estado}, mas avisamos quando chegar.")

# O caixa não fecha, e a diferença é zero

**De:** Rafaela, da Controladoria

> O programa de fechamento soma os pagamentos do dia e compara com o extrato do banco. Hoje ele
> diz "Caixa aberto: diferença de R$ -0.00", com os dois totais iguais na tela! Ou fecha, ou
> mostra a diferença de verdade. Conserte `chamados/s1/caixa.py`. Atenção: quando houver
> diferença de verdade, mesmo de um centavo, ele tem que mostrar.

**Está resolvido quando:** com os pagamentos de hoje, o programa diz "Caixa fechado: sem
diferença.". A conferência roda também com outro dia, em que o banco tem um centavo a mais: aí o
caixa fica aberto, com a diferença de R$ -0.01.

## Como resolver

**1.** No terminal da disciplina, rode o programa:

```bash
make rodar c=s1
```

**2.** Abra `chamados/s1/caixa.py` no editor, conserte a conta do dinheiro. Rode de novo até a saída ficar certa.

**3.** Confira: `make conferir c=s1` (na Jornada, o botão **Conferir**).

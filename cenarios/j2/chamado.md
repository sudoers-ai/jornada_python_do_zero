# A soma das vendas deu um número absurdo

**De:** Rafaela, da Controladoria

> O relatório da semana diz que no dia 01/12 vendemos R$ 12080. A loja vendeu R$ 120 e o site,
> R$ 80: o certo é R$ 200. E o total da semana passou de R$ 200 mil. Conserte
> `chamados/j2/vendas.py`. Os números vêm de `chamados/j2/vendas.csv`, que está certo.

**Está resolvido quando:** cada dia mostra a loja mais o site, e o total da semana fecha. O
programa tem que acertar também com as vendas de outra semana: a conferência roda com outro arquivo.

## Como resolver

**1.** No terminal da disciplina, rode o programa e compare com o arquivo (`cat chamados/j2/vendas.csv`):

```bash
make rodar c=j2
```

**2.** Abra `chamados/j2/vendas.py` no editor, ache a linha que soma a loja com o site e conserte. Rode de novo até a saída ficar certa.

**3.** Confira: `make conferir c=j2` (na Jornada, o botão **Conferir**).

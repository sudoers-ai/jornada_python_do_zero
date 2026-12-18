# O relatório da diretoria está com as datas fora de ordem

**De:** Teresa, diretora de Operações

> Pedi as vendas por dia, da mais antiga para a mais nova, e veio 02/01/2026 em primeiro e
> 30/11/2025 no fim. E o período diz "de 02/01/2026 a 30/11/2025". Conserte
> `chamados/s3/vendas_por_dia.py`. As datas no arquivo ficam como estão, do jeito brasileiro
> (dia/mês/ano).

**Está resolvido quando:** as vendas aparecem em ordem de data, de 28/11/2025 a 10/01/2026, e o
período fecha. A conferência roda também com outras datas, de outros anos.

## Como resolver

**1.** No terminal da disciplina, rode o programa:

```bash
make rodar c=s3
```

**2.** Abra `chamados/s3/vendas_por_dia.py` no editor, conserte o que diz por onde ordenar. Rode de novo até a saída ficar certa.

**3.** Confira: `make conferir c=s3` (na Jornada, o botão **Conferir**).

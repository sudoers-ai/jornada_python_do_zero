**Dica 2: o que fazer.** Para dinheiro, use o **Decimal** (`from decimal import Decimal`), que faz
conta com casas decimais exatas: `Decimal("0.1") + Decimal("0.2") == Decimal("0.3")` dá `True`. Crie o
Decimal a partir do texto do arquivo, `Decimal(linha["valor"])`, e não de um float. Outra saída:
comparar arredondado, `round(total, 2) == round(extrato, 2)`. O que não serve: uma tolerância tão
grande que fecha o caixa com um centavo de diferença.

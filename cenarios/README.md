# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O motor é `scripts/cenario.sh` (bash puro, o mesmo do
`jornada_primeiros_passos`). Cada chamado é uma pasta com `chamado.md`, `dica1.md` a `dica3.md`,
`abrir.sh`, `desfazer.sh` e `conferir.sh`, e mais duas pastas:

* `programa/`: o programa com defeito e os dados dele. O `abrir.sh` chama `instalar_programa`, que
  copia a pasta para `chamados/<c>/` (o que o aluno tinha lá vai para `chamados/<c>.anterior/`). O
  `desfazer.sh` apaga `chamados/<c>/`.
* `outros_dados/`: os mesmos arquivos de dados, com outros valores. A conferência roda o programa
  consertado também com eles, numa cópia: quem escreve a resposta num `print` não passa.

O `conferir.sh` chama `conferir_programa` (de `scripts/comum.sh`), que roda `scripts/rodar.py conferir`:

| Opção | O que confere |
|---|---|
| `--linha TEXTO` | uma linha da saída esperada (repita, na ordem) |
| `--usa ITEM` | o programa usa `if`, `for`, `lista`, `dicionario`, `def:NOME`... |
| `--testa EXPR ESPERADO [ROTULO]` | chama `EXPR` depois de rodar o programa e compara com `ESPERADO` |
| `--variante DESTINO=ORIGEM` e `--hash H` | roda numa cópia, com `ORIGEM` no lugar de `DESTINO`, e compara o hash da saída |
| `--troca NOME=VALOR` e `--hash H` | o mesmo, trocando o valor de `NOME = ...` no programa (etapa 3) |

O hash sai do próprio `rodar.py`, com o programa consertado no lugar:
`python3 scripts/rodar.py hash chamados/j2/vendas.py --variante chamados/j2/vendas.csv=cenarios/j2/outros_dados/vendas.csv`.
O `make conferir e=N` das etapas usa as mesmas opções (veja `scripts/conferir.sh`).

Regras:

* O programa roda pelo `rodar.py`, com limite de 10 segundos (o macOS não tem o comando `timeout`),
  e o erro do Python vira uma frase em português, com a linha. Só a biblioteca padrão, Python 3.8 ou
  mais novo.
* Os dados são fixos: as conferências citam números exatos. Nada sorteado.
* Tudo se confere em menos de um segundo, sem Docker.

Testar (as soluções e as respostas das etapas ficam fora do repositório, que é público):

* `make testar-cenarios`: abre, reprova, pede as dicas e desfaz cada chamado. Com `s=PASTA`, roda
  também `PASTA/<c>.sh` (a solução), confere que passa e que a "decoreba" (a saída certa escrita em
  `print`) não passa.
* `make testar-dicas`: a dica 3 é a receita, em blocos `bash` que, colados no terminal da disciplina,
  resolvem o chamado (com o `cd` até a pasta do chamado e a volta). O teste segue cada uma ao pé da
  letra numa cópia e confere.
* `make testar-trilha`: cada etapa reprova o programa que falta, o vazio, o com erro e o com a saída
  errada. Com `s=PASTA`, `PASTA/eN.py` passa em cada etapa e a decoreba não passa (etapas 3 a 5).

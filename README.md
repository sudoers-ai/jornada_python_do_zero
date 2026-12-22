# 🐍 Liga Sudoers — Python do zero

> 🗺️ **Na Jornada, este curso é «A planilha que se copia toda sexta».** A primeira de Python, para quem nunca programou: variáveis, if, listas, for, funções e um relatório a partir de um CSV, em 5 etapas e 9 chamados. Não precisa de Docker.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_python_do_zero) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> A primeira disciplina de Python da Liga Sudoers, para quem **nunca programou**. Você escreve
> os primeiros programas, um passo de cada vez, com os dados da loja da Liga, que entrega em SP,
> MG e RJ. **Sem Docker**: só o `python3` da sua máquina.
>
> 🏅 Quem faz o passo a passo inteiro desta disciplina e da **SQL do zero** ganha, na Jornada, a
> insígnia **Humildade**: começou do zero.

## 🎯 O que você vai aprender

* Escrever e rodar um programa em Python: `print`, variáveis e contas.
* Fazer o programa decidir (`if`) e guardar vários valores numa **lista**.
* Repetir com `for`: somar, contar e achar o maior.
* Criar **funções** com `def`, parâmetros e `return`.
* Ler um arquivo **CSV** e montar um relatório com **dicionários**.
* Ler uma mensagem de erro do Python e consertar um programa: os chamados são programas da Liga com defeito.

## ✅ Pré-requisitos

Ainda não fez o [**Primeiros passos na Jornada**](https://github.com/sudoers-ai/jornada_primeiros_passos)?
Comece por ele: lá você aprende o terminal, o `make` e o git que esta disciplina usa.

Nada de Docker nem de `pip install`: a disciplina usa só o que já vem com o Python.

| O quê | Para quê | Como conferir |
|---|---|---|
| `python3`, 3.8 ou mais novo | rodar os programas | `python3 --version` |
| `make` | rodar os comandos | `make --version` |
| `git` | baixar e atualizar o repositório | `git --version` |
| um editor | escrever os programas | o **VS Code** (recomendado) ou o `nano`, no terminal |

### 🪟 Estou no Windows

Use o **Ubuntu do WSL2**, e não o PowerShell. Se ainda não tem: abra o PowerShell como
administrador, rode `wsl --install`, reinicie e abra o **Ubuntu** pelo menu Iniciar. Dentro
dele: `sudo apt update && sudo apt install -y python3 make git`. Clone o repositório na pasta
`~/jornada` do Ubuntu, e não em `/mnt/c`: lá tudo fica lento.

Para o editor, instale o **VS Code** no Windows e, nele, a extensão **WSL**. Aí, dentro do Ubuntu,
`code meu/e1.py` abre o arquivo no VS Code.

### 🐧 Estou no Linux ou no Mac

Linux: `sudo apt install -y python3 make git`. Mac: `xcode-select --install` instala os três (o
`python3` vem junto). O VS Code tem versão para os dois; o `nano` já vem instalado.

## ▶️ Começando em 5 minutos

**1. Baixe o repositório.** Na sua Jornada, clique em **Instalar** em **Python do zero** e depois
em **Abrir**. Prefere o terminal, em vez do clique? Abra outra janela (no Linux e no Mac, o
Terminal; no Windows, o **Ubuntu**, pelo menu Iniciar, e não o PowerShell) e digite, uma linha de
cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_python_do_zero.git
cd jornada_python_do_zero
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_python_do_zero ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_python_do_zero` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

**2. Confira o terreno:** digite `make verificar` no terminal da disciplina, dentro da Jornada, ou
na janela do passo 1 (no Windows, o **Ubuntu**). Saída esperada: ✅ para python3, make e bash, e no
fim **Terreno pronto**.

> **Se deu errado:** "python3 não encontrado" ou "é antigo" quer dizer que falta instalar (ou
> atualizar) o Python: veja os pré-requisitos. "make: command not found" quer dizer que falta o `make`.

**3. Siga a trilha**, uma etapa por vez.

## 🗺️ A trilha

| Etapa | O que você faz | Conferir |
|---|---|---|
| [1 · O primeiro programa: print e variáveis](./trilha/01_primeiro_programa/README.md) | um programa que mostra o resumo do dia da loja | `make conferir e=1` |
| [2 · Decisões e listas: if e listas](./trilha/02_decisoes_e_listas/README.md) | a lista de estados e as regras de entrega e de frete | `make conferir e=2` |
| [3 · Repetição: for, somar e contar](./trilha/03_repeticao/README.md) | o total, a contagem e o maior pedido do dia | `make conferir e=3` |
| [4 · Funções: def, parâmetros e return](./trilha/04_funcoes/README.md) | as funções do frete e do total de um pedido | `make conferir e=4` |
| [5 · O relatório por estado: CSV e dicionários](./trilha/05_relatorio_por_estado/README.md) | lê `dados/pedidos.csv` e soma os pedidos por estado | `make conferir e=5` |

Os seus programas ficam em `meu/` (de `meu/e1.py` a `meu/e5.py`), uma pasta que o git ignora: o que é
seu nunca vai para o repositório do curso. Em cada etapa você escreve o programa, roda com
`make rodar e=N` e confere com `make conferir e=N`.

Para a entrega contar, clique em **Conferir** no app da Jornada. O `make conferir` no terminal serve para você ver o que falta. No fim, em **Meu trabalho**, clique em **Entregar**, depois em **Copiar a chave**, e cole a chave no grupo da Liga, e não no privado do Oráculo. O Cogno pode fazer uma pergunta: segure a mensagem dele, toque em **Responder** e mande só a letra. Depois ele devolve o crédito (começa com `CREDITO-`): copie a mensagem inteira e cole no campo **Código do Cogno**, em **Meu trabalho**.

## 🧭 Onde eu parei? Fiz certo?

* `make status`: as etapas feitas, os chamados e o próximo passo.
* `make rodar e=N`: roda o seu `meu/eN.py`. Se der erro, explica em português, com o número da linha.
* `make conferir e=N`: roda o programa e compara o que ele imprime com o esperado, linha por linha. A
  última linha diz o que está diferente: uma linha que falta, um número errado, um erro do Python.

> **Opcional — conferir na imagem da Liga.** As outras disciplinas rodam numa imagem pronta da Liga.
> Esta roda direto na sua máquina, com o `python3`, porque é a lição. Mesmo assim, se você tiver o
> Docker, `make conferir-liga` roda a conferência da trilha e dos chamados dentro da imagem
> `liga-base` da Liga, sem mexer na sua máquina.

## 🚨 Chamados do dia a dia

Depois da trilha, os chamados: alguém da Liga pede um conserto, e o programa com defeito aparece
**na sua pasta**, em `chamados/`. São 9, em três níveis, do erro de digitação ao defeito que só
aparece com dinheiro e com datas:

| | Chamado | O que você treina |
|---|---|---|
| 🟢 `j1` | O programa de boas-vindas não roda | ler o erro: `IndentationError` e `SyntaxError` |
| 🟢 `j2` | A soma das vendas deu um número absurdo | texto não é número: `'120' + '80'` e o `int()` |
| 🟢 `j3` | O relatório da semana perdeu o último dia | o `range` que para antes do fim |
| 🟡 `p1` | O ticket médio quebra quando um estado não vende | divisão por zero com a lista vazia |
| 🟡 `p2` | Um cliente sem cadastro derruba a lista de pedidos | `KeyError`: o `in` e o `.get()` do dicionário |
| 🟡 `p3` | A planilha do fornecedor não abre | CSV do Excel: `encoding` e ponto e vírgula |
| 🔴 `s1` | O caixa não fecha, e a diferença é zero | dinheiro com `float` e o `Decimal` |
| 🔴 `s2` | O carrinho de um cliente aparece no do outro | o valor padrão mutável (`itens=[]`) no `def` |
| 🔴 `s3` | O relatório da diretoria está com as datas fora de ordem | datas dd/mm/aaaa ordenadas como texto e o `datetime` |

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados: abertos, resolvidos e as dicas vistas |
| `make cenario c=j1` | abre o chamado `j1`: põe o programa em `chamados/j1/` e mostra o pedido |
| `make rodar c=j1` | roda o programa do chamado (é o mesmo que `python3 chamados/j1/...`) |
| `make dica c=j1` | a próxima dica (são 3: onde olhar, o que está errado, como resolver) |
| `make conferir c=j1` | resolveu? |
| `make cenario c=0` | desfaz os chamados abertos (apaga as pastas deles em `chamados/`) |

A conferência roda o programa consertado e compara o que ele imprime. Do `j2` em diante, roda também
com outros dados: o conserto precisa valer para qualquer arquivo, e não só para o do chamado.

> Quem é da Liga Sudoers (Os escolhidos) abre os chamados pela **Jornada**, na tela
> **Meu trabalho**. Lá o chamado tem relógio, cada dica mostra o custo antes de abrir e
> cada chamado resolvido vale tokens de conhecimento da Liga.

> 👥 **Ainda não é da Liga?** Entre no grupo da Liga no WhatsApp e fale com o Cogno:
> [chat do Cogno](https://chat.whatsapp.com/H4YLXAEe17L5ZasNJ1jmXf). É pelo Cogno que você entra na
> Liga e acompanha a sua jornada.

Para quem mantém o repositório: [como os chamados e as conferências são feitos](./cenarios/README.md).

## 📺 Vídeos das aulas

Os vídeos são da série gratuita **Python (1.xx)** do canal [@TalkSudoers](https://www.youtube.com/@TalkSudoers),
na ordem da [playlist da Jornada](https://www.youtube.com/watch?v=aQd5_vcn18U&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP). Cada aula diz antes de qual etapa assistir. Não é
obrigatório: a trilha se faz só com os roteiros, mas os vídeos explicam o mesmo assunto em outra
linguagem, para quem prefere ver antes de escrever.

- [Do SQL ao Machine Learning: sua Jornada em Dados começa aqui](https://www.youtube.com/watch?v=aQd5_vcn18U&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=1) (2 min) — a visão geral da Jornada em Dados e de onde esta disciplina entra; antes de começar a etapa 1
- [Python (1.10) - Comandos e funções importantes](https://www.youtube.com/watch?v=M9a9kLTjtw4&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=3) (21 min) — o `print` e os primeiros comandos do Python; antes da etapa 1
- [Python (1.11) - Comandos e funções importantes (parte 2)](https://www.youtube.com/watch?v=ejx9GIEYm7Y&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=4) (7 min) — mais comandos e funções do dia a dia; antes da etapa 1
- [Python (1.12) - Tipos de dados](https://www.youtube.com/watch?v=AXJEvDkK6EY&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=5) (23 min) — texto e número, e por que não se somam; antes da etapa 1
- [Python (1.13) - Operadores](https://www.youtube.com/watch?v=LVdG3_aZvIk&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=6) (7 min) — as contas e as comparações (`==`, `>=`, `!=`); antes da etapa 2
- [Python (1,14) - Listas, tuplas, sets e dicionários](https://www.youtube.com/watch?v=O2inXBvcvrQ&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=7) (21 min) — listas (etapa 2); a parte de dicionários volta na etapa 5
- [Python (1.15) - Funções](https://www.youtube.com/watch?v=n_qDriajd1M&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=8) (10 min) — criar funções com `def` e `return`; antes da etapa 4
- [Python (1.16) - Funções parte 2](https://www.youtube.com/watch?v=o_pZgKb33O4&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=9) (7 min) — parâmetros e valor de retorno; antes da etapa 4
- [Python (1.17) Funções - parte 3](https://www.youtube.com/watch?v=ep43Y_KtHiY&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=10) (4 min) — uma função que usa outra; antes da etapa 4
- [Python (1.21) - Instruções e condicionais](https://www.youtube.com/watch?v=1tKtRBDBU04&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=14) (10 min) — decidir com `if`, `elif` e `else`; antes da etapa 2
- [Python (1.22) - Laços e repetições](https://www.youtube.com/watch?v=ef5vDFjsFkI&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=15) (15 min) — repetir com `for` para somar e contar; antes da etapa 3
- [Python (1.23) - Manipulação de Arquivos](https://www.youtube.com/watch?v=gC1aINXOHoo&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=16) (19 min) — abrir e ler arquivos, como o CSV de pedidos; antes da etapa 5
- [Python (1.25) - Módulos e Pacotes](https://www.youtube.com/watch?v=dd0xaaw7bW0&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=18) (7 min) — o `import`, que traz o módulo `csv`; antes da etapa 5

**Para ir além**

Aulas da mesma série que vão além desta disciplina, ou usam outra ferramenta. Ficam de dica para
quem quer continuar depois:

- [Python (1.09) - IDE Jupyter](https://www.youtube.com/watch?v=IXY5UTl9W5s&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=2) (1 min) — apresenta o Jupyter; aqui o curso usa só o `python3` e um editor, mas vale conhecer a ferramenta
- [Python (1.18) - Manipulação de Strings](https://www.youtube.com/watch?v=mtrfnjeBCoU&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=11) (15 min) — métodos de texto além do que a trilha pede
- [Python (1.19) - Manipulação de Strings](https://www.youtube.com/watch?v=aEy_AahvQD0&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=12) (21 min) — continuação da manipulação de texto
- [Python (1.20) - Classes e Objetos](https://www.youtube.com/watch?v=xvpxZWWON4w&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=13) (18 min) — orientação a objetos, assunto das disciplinas seguintes
- [Python (1.24) - Exceções](https://www.youtube.com/watch?v=oDRxmSYw0Zo&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=17) (7 min) — tratar erros com `try`/`except`; apoia os chamados do dia a dia
- [Python (1.26) - Introdução, manipulação e visualização de dados no Pandas](https://www.youtube.com/watch?v=DMOymoucCLc&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=19) (25 min) — Pandas, a biblioteca de análise de dados da Fase 3
- [Python (1.27) - Introdução, manipulação e visualização de Dados no Pandas - Parte 2](https://www.youtube.com/watch?v=K6NO40vcl_k&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=20) (14 min) — Pandas, parte 2
- [Python (1.28) - Introdução, manipulação e visualização de Dados no Pandas - Parte 3](https://www.youtube.com/watch?v=2H38IZA3jd8&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=21) (9 min) — Pandas, parte 3
- [Python (1.29) - Introdução, manipulação e visualização de Dados no Pandas - Parte 4](https://www.youtube.com/watch?v=9YFCfzlEEHc&list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP&index=22) (2 min) — Pandas, parte 4

Deixe seu like e comentário nos vídeos do YouTube, isso ajuda e incentiva nosso trabalho.

## 🧰 Comandos do dia a dia

| Comando | O que faz |
|---|---|
| `make ajuda` | lista todos os comandos |
| `make verificar` | confere python3, make e bash |
| `make rodar e=N` | roda o seu programa da etapa N |
| `make status` | onde eu parei? |
| `make conferir e=N` | fiz certo? |
| `make limpar` | **apaga** o seu trabalho (`meu/`, `saida/` e `chamados/`), para recomeçar do zero |
| `make conferir-liga` | **(opcional)** confere a trilha e os chamados na imagem da Liga (precisa de Docker) |

---

# ➡️ Comece em [trilha/01_primeiro_programa/README.md](./trilha/01_primeiro_programa/README.md)

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos sobre a linguagem Python e os tipos de dados.

**Python e as linguagens de programação**

- [Python  Programar Virou Quase uma Conversa](https://www.youtube.com/shorts/fLYaOSMTjXg)
- [Evolução das Linguagens de Programação  De Binário a Python](https://www.youtube.com/shorts/KqLuSJtyWAw)
- [Paradigmas de Programação  Imperativo, OO e Funcional](https://www.youtube.com/shorts/rmK3gbu-ymk)
- [Python vs Scala  Qual Linguagem Aprender em 2026](https://www.youtube.com/shorts/3NsRk4yxjJo)

**Tipos de dados**

- [Engenheiro de Dados  Tudo sobre Tipagem de Dados](https://www.youtube.com/shorts/pyyE-6BX-rw)
- [Desvendando os Tipos de Dados  Guia Completo para Iniciantes](https://www.youtube.com/shorts/fAVSGd-krfk)
<!-- videos:fim apoio -->

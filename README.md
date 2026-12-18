# 🐍 Liga Sudoers — Python do zero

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
dele: `sudo apt update && sudo apt install -y python3 make git`. Clone o repositório na sua pasta
do Ubuntu (`~`), e não em `/mnt/c`: lá tudo fica lento.

Para o editor, instale o **VS Code** no Windows e, nele, a extensão **WSL**. Aí, dentro do Ubuntu,
`code meu/e1.py` abre o arquivo no VS Code.

### 🐧 Estou no Linux ou no Mac

Linux: `sudo apt install -y python3 make git`. Mac: `xcode-select --install` instala os três (o
`python3` vem junto). O VS Code tem versão para os dois; o `nano` já vem instalado.

## ▶️ Começando em 5 minutos

**1. Baixe o repositório.** Pela Jornada, clique em **Instalar** na disciplina. No terminal:

```bash
git clone https://github.com/sudoers-ai/jornada_python_do_zero.git
cd jornada_python_do_zero
```

**2. Confira o terreno:** `make verificar`. Saída esperada: ✅ para python3, make e bash, e no fim
**Terreno pronto**.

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

## 🧭 Onde eu parei? Fiz certo?

* `make status`: as etapas feitas, os chamados e o próximo passo.
* `make rodar e=N`: roda o seu `meu/eN.py`. Se der erro, explica em português, com o número da linha.
* `make conferir e=N`: roda o programa e compara o que ele imprime com o esperado, linha por linha. A
  última linha diz o que está diferente: uma linha que falta, um número errado, um erro do Python.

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
> **Meu trabalho**. Lá o chamado tem relógio, cada dica mostra o preço antes de abrir e
> cada chamado resolvido vale 🪙 moedas da Liga.

> 👥 **Ainda não é da Liga?** Entre no grupo da Liga no WhatsApp e fale com o Cogno:
> [chat do Cogno](https://chat.whatsapp.com/H4YLXAEe17L5ZasNJ1jmXf). As aulas são de graça, no
> canal da Sudoers, e é pelo Cogno que você pega os chamados e recebe a sua nota.

Para quem mantém o repositório: [como os chamados e as conferências são feitos](./cenarios/README.md).

## 🧰 Comandos do dia a dia

| Comando | O que faz |
|---|---|
| `make ajuda` | lista todos os comandos |
| `make verificar` | confere python3, make e bash |
| `make rodar e=N` | roda o seu programa da etapa N |
| `make status` | onde eu parei? |
| `make conferir e=N` | fiz certo? |
| `make limpar` | **apaga** o seu trabalho (`meu/`, `saida/` e `chamados/`), para recomeçar do zero |

---

# ➡️ Comece em [trilha/01_primeiro_programa/README.md](./trilha/01_primeiro_programa/README.md)

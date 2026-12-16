#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Roda os programas do aluno com limite de tempo e confere o que eles imprimem.

So a biblioteca padrao, do Python 3.8 em diante. O limite de tempo fica aqui, e nao
no comando timeout, porque o macOS nao tem o timeout.

  python3 scripts/rodar.py rodar --etapa 1       make rodar e=1: roda meu/e1.py e explica o erro
  python3 scripts/rodar.py rodar --chamado j1    make rodar c=j1: roda o programa do chamado
  python3 scripts/rodar.py conferir ARQ ...      o make conferir (veja scripts/conferir.sh)
  python3 scripts/rodar.py hash ARQ ...          (manutencao) a saida e o hash, com outros dados

O conferir escreve uma linha por item: "ok", "falha" ou "info", um TAB e o texto. A
ultima e "fim". Quem le (conferir_programa, em scripts/comum.sh) transforma em ✅ e ❌.

Opcoes do conferir (e do hash):
  --linha TEXTO          uma linha da saida esperada (repita, na ordem)
  --usa ITEM             o programa precisa usar: variavel, multiplicacao, lista, if, for,
                         dicionario ou def:NOME
  --testa EXPR ESPERADO [ROTULO]   chama EXPR depois de rodar o programa e compara com ESPERADO
  --variante DESTINO=ORIGEM        roda de novo numa copia, com ORIGEM no lugar de DESTINO
  --troca NOME=VALOR     na copia, troca o valor de NOME = ... no programa
  --hash H               o hash da saida esperada da copia (python3 scripts/rodar.py hash ...)
  --falta TEXTO          o que dizer quando o arquivo nao existe
"""
import argparse
import ast
import builtins
import difflib
import glob
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import traceback
import unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIMITE = float(os.environ.get("JORNADA_LIMITE") or 10)
MAX_BYTES = 200000
V, R, C, F = "\033[92m", "\033[91m", "\033[90m", "\033[0m"

TIPOS = {"int": "número inteiro", "float": "número com casas decimais", "str": "texto", "list": "lista",
         "dict": "dicionário", "tuple": "tupla", "NoneType": "None (nada)", "bool": "True/False"}


def tipo_pt(nome):
    return TIPOS.get(nome, nome)


def achar(padrao, texto):
    m = re.search(padrao, texto)
    return m.group(1) if m else "?"


# --------------------------------------------------------------- os erros, em português
def explicar(tipo, msg):
    """Uma frase curta, em português, para o erro do Python."""
    m = msg.lower()
    if tipo == "IndentationError":
        if "expected an indented block" in m:
            return ("depois de uma linha que termina com dois-pontos (:), a linha de baixo precisa "
                    "começar mais para dentro: 4 espaços.")
        if "unexpected indent" in m:
            return "esta linha começa mais para dentro do que devia: alinhe com a linha de cima."
        if "unindent does not match" in m:
            return "o recuo desta linha não bate com nenhuma linha de cima: use sempre 4 espaços por nível."
        return "o recuo (os espaços no começo da linha) está errado: use 4 espaços por nível."
    if tipo == "TabError":
        return "o recuo mistura TAB e espaços: use só espaços, 4 por nível."
    if tipo == "SyntaxError":
        if "unterminated string" in m or "eol while scanning" in m:
            return 'uma aspa abriu e não fechou: todo texto começa e termina com aspas, "assim".'
        if "triple-quoted" in m:
            return 'um texto com três aspas (""") abriu e não fechou.'
        if "was never closed" in m or "unexpected eof" in m:
            return ("um parêntese (ou colchete, ou chave) abriu e não fechou: conte os ( e os ) "
                    "desta linha e da anterior.")
        if "unmatched" in m or "does not match opening" in m:
            return "tem um ), ] ou } sobrando, ou fechando o par errado."
        if "expected ':'" in m:
            return "faltam os dois-pontos (:) no fim da linha: if, elif, else, for, while e def terminam com :."
        if "missing parentheses in call to 'print'" in m:
            return 'o print precisa de parênteses: print("texto").'
        if "forgot a comma" in m:
            return "faltou uma vírgula entre dois valores (ou um operador, como o +)."
        if "assign to" in m or "maybe you meant '=='" in m:
            return "do lado esquerdo do = vai um nome de variável. Para comparar, use == (dois iguais)."
        if "invalid character" in m or "non-printable" in m:
            return ("tem um caractere que o Python não aceita, como aspas curvas (“ ”) copiadas de um "
                    "editor de texto: use aspas retas.")
        if "invalid decimal literal" in m or "leading zeros" in m:
            return ("um número está escrito errado: a casa decimal vem depois de ponto (45.5), e nome "
                    "de variável não começa com número.")
        if "outside function" in m:
            return "o return só pode ficar dentro de uma função (def)."
        if "f-string" in m:
            return "um f-string está com as chaves { } erradas."
        return ("o Python não entendeu esta linha: confira aspas, parênteses, vírgulas e os dois-pontos (:) "
                "no fim do if, do for e do def. Às vezes o erro está na linha de cima.")
    if tipo in ("NameError", "UnboundLocalError"):
        nome = achar(r"'([^']+)'", msg)
        if tipo == "UnboundLocalError" or "before assignment" in m or "cannot access local variable" in m:
            return "a variável %s foi usada dentro da função antes de receber um valor." % nome
        return ("o Python não conhece o nome %s: confira se está escrito igual a onde foi criado "
                "(maiúsculas contam) e se foi criado antes desta linha. Se era um texto, faltaram as "
                "aspas." % nome)
    if tipo == "TypeError":
        tipos = re.findall(r"'([^']+)'", msg)
        if "can only concatenate str" in m:
            return ('juntou texto com número usando +. Para mostrar, use um f-string, f"Total: {total}"; '
                    'para somar, converta o texto com int() ou float().')
        if "unsupported operand" in m:
            if "str" in tipos[1:]:
                return ("fez uma conta com um texto: o que vem de um arquivo (ou do input) é texto. "
                        "Converta com int() ou float() antes.")
            if "NoneType" in tipos[1:]:
                return "um dos valores da conta é None (nada): uma função sem return devolve None."
            if len(tipos) >= 3:
                return "a conta %s não funciona entre %s e %s." % (tipos[0], tipo_pt(tipos[1]), tipo_pt(tipos[2]))
        if "nonetype" in m:
            return "um valor é None (nada): uma função sem return devolve None."
        if "positional argument" in m or "takes no arguments" in m:
            return ("a função foi chamada com uma quantidade de valores diferente da que o def recebe: "
                    "compare o def com a chamada.")
        if "not callable" in m:
            return ("tem parênteses depois de algo que não é função (ou o nome de uma função virou "
                    "variável, como print = ...).")
        if "string indices must be integers" in m:
            return 'usou [ ] com texto num texto: só o dicionário aceita ["chave"].'
        if "indices must be integers" in m:
            return "a lista aceita posição (0, 1, 2...), e não texto: talvez você quisesse um dicionário."
        if "not iterable" in m:
            return "o for (ou o in) precisa de uma lista, um texto ou um dicionário, e recebeu outra coisa."
        if "not supported between instances" in m:
            return "comparou (com >, <) valores que não combinam: %s." % " e ".join(tipo_pt(t) for t in tipos[-2:])
        return "um valor do tipo errado foi usado aqui (%s)." % msg
    if tipo == "ValueError":
        if "invalid literal for int()" in m:
            return ("int() recebeu um texto que não é um número inteiro: %s. Se tem casas decimais, "
                    "use float()." % achar(r": (.*)$", msg))
        if "could not convert string to float" in m:
            return ("float() recebeu um texto que não é número: %s. No Python, a casa decimal vem "
                    "depois de ponto (12.50), e não de vírgula." % achar(r": (.*)$", msg))
        if "unpack" in m:
            return "a quantidade de nomes à esquerda do = não bate com a quantidade de valores."
        if "does not match format" in m or "unconverted data" in m:
            return "a data não está no formato que o strptime pediu (por exemplo, %d/%m/%Y)."
        return "o valor tem o tipo certo, mas não serve (%s)." % msg
    if tipo == "ZeroDivisionError":
        return ("divisão por zero: o número de baixo da divisão é 0. Uma lista vazia tem len() igual "
                "a 0: confira antes de dividir.")
    if tipo == "KeyError":
        return ("a chave %s não existe no dicionário. Confira antes com if chave in dicionario, ou use "
                "dicionario.get(chave). Num CSV, confira o nome da coluna e o separador." % msg)
    if tipo == "IndexError":
        return "pediu uma posição que não existe. As posições começam no 0: numa lista de 3 itens, vão de 0 a 2."
    if tipo == "AttributeError":
        if "nonetype" in m:
            return "um valor é None (nada): uma função sem return devolve None."
        return ("um valor do tipo %s não tem .%s: confira o nome (maiúsculas contam)."
                % (tipo_pt(achar(r"'([^']+)' object", msg)), achar(r"attribute '([^']+)'", msg)))
    if tipo == "FileNotFoundError":
        return ("o arquivo %s não existe nesse caminho. Rode a partir da pasta da disciplina e confira "
                "o nome (maiúsculas contam)." % achar(r": (.*)$", msg))
    if tipo == "UnicodeDecodeError":
        return ('o arquivo não está em UTF-8 (pode ter vindo do Excel, no Windows). Abra com o '
                'encoding dele, como encoding="latin-1".')
    if tipo in ("ModuleNotFoundError", "ImportError"):
        return ("o módulo %s não existe nesta máquina: a disciplina usa só o que já vem com o Python "
                "(csv, decimal, datetime...)." % achar(r"'([^']+)'", msg))
    if tipo == "InvalidOperation":
        return 'o Decimal recebeu um valor que não é número: use Decimal("12.50"), com ponto e entre aspas.'
    if tipo == "RecursionError":
        return "a função chama ela mesma sem parar."
    if tipo == "EOFError":
        return "o programa pediu input(), mas ninguém digitou: aqui os valores ficam no próprio programa."
    if tipo == "KeyboardInterrupt":
        return "o programa foi interrompido (Ctrl+C)."
    return "%s: %s" % (tipo, msg)


# --------------------------------------------------------- o filho: roda o programa
def linha_de(arq, n):
    if not n:
        return ""
    try:
        with open(arq, encoding="utf-8", errors="replace") as f:
            for i, texto in enumerate(f, 1):
                if i == n:
                    return texto.rstrip().replace("\t", "    ")[:120]
    except OSError:
        pass
    return ""


def descrever(e, arq):
    tipo = type(e).__name__
    linha = None
    if isinstance(e, SyntaxError) and e.filename == arq:
        msg = e.msg or ""
        linha = e.lineno
    else:
        msg = str(e)
        for quadro in traceback.extract_tb(e.__traceback__):
            if quadro.filename == arq:
                linha = quadro.lineno
    return {"tipo": tipo, "mensagem": msg[:400], "linha": linha, "texto": linha_de(arq, linha)}


def testar(g, expr, esperado):
    r = {"expr": expr, "ok": False, "obtido": None, "esperado": None, "erro": None}
    try:
        alvo = eval(esperado, {})
        r["esperado"] = repr(alvo)
    except Exception as e:
        r["erro"] = {"tipo": "Conferencia", "mensagem": "o esperado não se lê: %s" % e}
        return r
    antigo = sys.stdout
    sys.stdout = io.StringIO()
    try:
        obtido = eval(expr, g)
        r["obtido"] = repr(obtido)[:200]
        r["ok"] = (obtido == alvo) is True
    except BaseException as e:
        r["erro"] = {"tipo": type(e).__name__, "mensagem": str(e)[:300]}
    finally:
        sys.stdout = antigo
    return r


def filho(json_saida, arq, testes_json):
    """Roda o programa como o python3 rodaria, e guarda o erro (se houver) num JSON."""
    testes = json.loads(testes_json) if testes_json else []
    info = {"erro": None, "testes": [], "codigo": 0}
    caminho = os.path.abspath(arq)
    g = {"__name__": "__main__", "__file__": caminho, "__builtins__": builtins}
    sys.argv = [arq]
    sys.path[0] = os.path.dirname(caminho)
    try:
        try:
            with open(arq, "rb") as f:
                fonte = f.read()
            exec(compile(fonte, arq, "exec"), g)
        except SystemExit as e:
            if e.code not in (None, 0):
                info["codigo"] = e.code if isinstance(e.code, int) else 1
                if not isinstance(e.code, int):
                    sys.stderr.write("%s\n" % e.code)
        except BaseException as e:
            info["erro"] = descrever(e, arq)
            info["codigo"] = 1
            # o traceback de sempre, sem a linha deste script
            tb = e.__traceback__.tb_next if e.__traceback__ is not None else None
            traceback.print_exception(type(e), e, tb)
        if info["erro"] is None and info["codigo"] == 0:
            info["testes"] = [testar(g, t[0], t[1]) for t in testes]
    finally:
        try:
            sys.stdout.flush()
        except Exception:
            pass
        with open(json_saida, "w", encoding="utf-8") as f:
            json.dump(info, f)
    return info["codigo"]


# ------------------------------------------------------------- o pai: chama o filho
class Resultado(object):
    def __init__(self):
        self.saida = ""
        self.erro = None
        self.testes = []
        self.codigo = 0
        self.estourou = False
        self.parado = False


def executar(arq, cwd=RAIZ, testes=(), capturar=True):
    fd, caminho_json = tempfile.mkstemp(prefix="rodar-", suffix=".json")
    os.close(fd)
    env = dict(os.environ)
    env.update(PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONUNBUFFERED="1")
    cmd = [sys.executable, os.path.abspath(__file__), "filho", caminho_json, arq,
           json.dumps([list(t[:2]) for t in testes])]
    r = Resultado()
    saida = tempfile.TemporaryFile() if capturar else None
    try:
        if capturar:
            p = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=saida,
                                 stderr=subprocess.DEVNULL)
        else:
            p = subprocess.Popen(cmd, cwd=cwd, env=env)
        try:
            p.wait(timeout=LIMITE)
        except subprocess.TimeoutExpired:
            p.kill()
            p.wait()
            r.estourou = True
        except KeyboardInterrupt:
            r.parado = True
            try:
                p.wait(timeout=3)
            except (subprocess.TimeoutExpired, KeyboardInterrupt):
                p.kill()
                p.wait()
        r.codigo = p.returncode
        if capturar:
            saida.seek(0)
            r.saida = saida.read(MAX_BYTES).decode("utf-8", errors="replace")
        try:
            with open(caminho_json, encoding="utf-8") as f:
                info = json.load(f)
            r.erro = info.get("erro")
            r.testes = info.get("testes") or []
        except (OSError, ValueError):
            pass
    finally:
        if saida is not None:
            saida.close()
        try:
            os.remove(caminho_json)
        except OSError:
            pass
    return r


def linhas_de(texto):
    linhas = [l.rstrip() for l in texto.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    while linhas and not linhas[-1]:
        linhas.pop()
    return linhas


def assinatura(linhas):
    return hashlib.sha256("\n".join(linhas).encode("utf-8")).hexdigest()[:16]


def curto(s, n=70):
    return s if len(s) <= n else s[:n - 1] + "…"


def sugestao(arq):
    m = re.match(r"^meu/e(\d+)\.py$", arq)
    if m:
        return "make rodar e=%s" % m.group(1)
    m = re.match(r"^chamados/([a-z]\d)/", arq)
    if m:
        return "make rodar c=%s" % m.group(1)
    return "python3 %s" % arq


# ------------------------------------------------------------- a saida da conferencia
class Saida(object):
    def __init__(self):
        self.falhas = 0

    def _p(self, tipo, texto):
        texto = str(texto).replace("\t", " ").replace("\r", " ").replace("\n", " ")
        sys.stdout.write("%s\t%s\n" % (tipo, texto))

    def ok(self, texto):
        self._p("ok", texto)

    def falha(self, texto):
        self.falhas += 1
        self._p("falha", texto)

    def info(self, texto):
        self._p("info", texto)

    def fim(self):
        self._p("fim", "")
        sys.stdout.flush()


NUM = re.compile(r"-?\d+(?:[.,]\d+)?")


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def diferenca(n, esp, obt):
    base = "linha %d: esperado «%s», saiu «%s»" % (n, curto(esp), curto(obt))
    if " ".join(esp.split()) == " ".join(obt.split()):
        return base + " (a diferença está nos espaços)"
    if sem_acento(esp).lower() == sem_acento(obt).lower():
        return base + " (a diferença está nas maiúsculas ou nos acentos)"
    if NUM.sub("#", esp) == NUM.sub("#", obt):
        for a, b in zip(NUM.findall(esp), NUM.findall(obt)):
            if a != b:
                try:
                    mesmo = float(a.replace(",", ".")) == float(b.replace(",", "."))
                except ValueError:
                    mesmo = False
                if mesmo:
                    return base + " (o número é o mesmo, escrito de outro jeito: %s e %s)" % (a, b)
                return base + " (o número está diferente: esperado %s, saiu %s)" % (a, b)
    return base


def parear(esperado, obtido, i1, j1):
    """Dentro de um trecho diferente, junta cada linha que saiu com a esperada mais parecida.
    Devolve pares (i, j); i ou j None quando a linha falta ou sobra."""
    n, m = len(esperado), len(obtido)
    sim = [[difflib.SequenceMatcher(None, a, b).ratio() for b in obtido] for a in esperado]
    melhor = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            par = melhor[i - 1][j - 1] + sim[i - 1][j - 1] if sim[i - 1][j - 1] >= 0.5 else -1
            melhor[i][j] = max(melhor[i - 1][j], melhor[i][j - 1], par)
    pares = []
    i, j = n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and sim[i - 1][j - 1] >= 0.5 and melhor[i][j] == melhor[i - 1][j - 1] + sim[i - 1][j - 1]:
            pares.append((i1 + i - 1, j1 + j - 1))
            i, j = i - 1, j - 1
        elif i > 0 and (j == 0 or melhor[i][j] == melhor[i - 1][j]):
            pares.append((i1 + i - 1, None))
            i -= 1
        else:
            pares.append((None, j1 + j - 1))
            j -= 1
    return juntar_sobras(list(reversed(pares)))


def juntar_sobras(pares):
    """Entre dois pares, a linha que falta e a que sobra, na mesma posição, viram uma linha diferente."""
    saida, faltas, sobras = [], [], []

    def esvaziar():
        n = min(len(faltas), len(sobras))
        saida.extend(zip(faltas[:n], sobras[:n]))
        saida.extend((i, None) for i in faltas[n:])
        saida.extend((None, j) for j in sobras[n:])
        del faltas[:]
        del sobras[:]

    for i, j in pares:
        if i is not None and j is not None:
            esvaziar()
            saida.append((i, j))
        elif i is not None:
            faltas.append(i)
        else:
            sobras.append(j)
    esvaziar()
    return saida


def comparar(esperado, obtido, out):
    """Linha por linha, alinhando as que faltam, as que sobram e as fora de ordem. Devolve True se bateu."""
    eventos = []   # (ordem, certo, texto)
    faltam, sobram = [], []   # (i, texto) e (j, i2, texto)
    opcodes = difflib.SequenceMatcher(None, esperado, obtido, autojunk=False).get_opcodes()
    if len(esperado) == len(obtido):
        # o mesmo número de linhas: compara cada uma com a da mesma posição
        opcodes = []
        for k, (a, b) in enumerate(zip(esperado, obtido)):
            if a == b:
                opcodes.append(("equal", k, k + 1, k, k + 1))
            elif a in obtido:
                j = obtido.index(a)
                eventos.append((k, False, "linha %d: esperado «%s», que saiu fora de ordem (na linha %d)"
                                % (k + 1, curto(a), j + 1)))
            else:
                eventos.append((k, False, diferenca(k + 1, a, b)))
    for tag, i1, i2, j1, j2 in opcodes:
        if tag == "equal":
            for k in range(i1, i2):
                eventos.append((k, True, "linha %d: %s" % (k + 1, curto(esperado[k]))))
            continue
        antes = i1
        for i, j in parear(esperado[i1:i2], obtido[j1:j2], i1, j1):
            if i is not None and j is not None:
                eventos.append((i, False, diferenca(i + 1, esperado[i], obtido[j])))
                antes = i + 1
            elif i is not None:
                faltam.append((i, esperado[i]))
                antes = i + 1
            else:
                sobram.append((j, antes, obtido[j]))
    for j, antes, texto in sobram:
        achou = next((f for f in faltam if f[1] == texto), None)
        if achou:
            faltam.remove(achou)
            eventos.append((achou[0], False, "linha %d: esperado «%s», que saiu fora de ordem (na linha %d)"
                            % (achou[0] + 1, curto(texto), j + 1)))
        else:
            onde = "depois da linha %d" % antes if antes > 0 else "no começo"
            eventos.append((antes - 0.5, False, "tem uma linha a mais %s: «%s»" % (onde, curto(texto))))
    for i, texto in faltam:
        eventos.append((i, False, "falta a linha %d: «%s»" % (i + 1, curto(texto))))
    eventos.sort(key=lambda e: e[0])
    erradas = 0
    for _, certo, texto in eventos:
        if certo:
            out.ok(texto)
        else:
            erradas += 1
            if erradas <= 8:
                out.falha(texto)
    if erradas > 8:
        out.info("(e mais %d diferença(s))" % (erradas - 8))
    return erradas == 0


def nome_chamado(no):
    f = no.func
    return f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""


def requisitos(fonte, nomes, out):
    try:
        arvore = ast.parse(fonte)
    except SyntaxError:
        return
    nos = list(ast.walk(arvore))

    def tem(*tipos):
        return any(isinstance(x, tipos) for x in nos)

    for nome in nomes:
        if nome == "variavel":
            certo = tem(ast.Assign, ast.AugAssign, ast.AnnAssign)
            bom, ruim = "guarda os valores em variáveis", "falta guardar os valores em variáveis (nome = valor)"
        elif nome == "multiplicacao":
            certo = any(isinstance(x, ast.BinOp) and isinstance(x.op, ast.Mult) for x in nos)
            bom = "o faturamento é uma conta do programa (com *)"
            ruim = "falta a conta: o faturamento sai de pedidos * preco, e não de um número escrito à mão"
        elif nome == "lista":
            certo = tem(ast.List)
            bom, ruim = "usa uma lista", 'falta a lista: estados = ["SP", "MG", "RJ"]'
        elif nome == "if":
            certo = tem(ast.If, ast.IfExp)
            bom, ruim = "decide com if", "falta um if: é o assunto desta etapa"
        elif nome == "for":
            certo = tem(ast.For, ast.comprehension)
            bom, ruim = "repete com for", "falta um for: é o assunto desta etapa"
        elif nome == "dicionario":
            certo = tem(ast.Dict, ast.DictComp) or any(
                isinstance(x, ast.Call) and nome_chamado(x) in ("dict", "defaultdict", "Counter") for x in nos)
            bom = "junta os valores num dicionário"
            ruim = "falta um dicionário: é ele que junta os valores por estado (veja o passo 4)"
        elif nome.startswith("def:"):
            f = nome[4:]
            certo = any(isinstance(x, ast.FunctionDef) and x.name == f for x in nos)
            bom, ruim = "tem a função %s" % f, "falta a função %s (def %s(...):)" % (f, f)
        else:
            continue
        if certo:
            out.ok(bom)
        else:
            out.falha(ruim)


def funcao_de(expr):
    return achar(r"^\(?\s*\[?\s*([A-Za-z_]\w*)\s*\(", expr)


def mostrar_testes(testes, rotulos, out):
    for t, rotulo in zip(testes, rotulos):
        expr = t["expr"]
        nome = rotulo or expr
        e = t["erro"]
        if e and e["tipo"] == "NameError" and funcao_de(expr) in e["mensagem"]:
            out.falha("falta a função %s, e a conferência chama: %s" % (funcao_de(expr), curto(expr, 60)))
        elif e:
            out.falha("%s deu erro (%s): %s" % (nome, e["tipo"], explicar(e["tipo"], e["mensagem"])))
        elif t["ok"]:
            out.ok(rotulo or "%s devolve %s" % (expr, t["obtido"]))
        elif t["obtido"] == "None":
            out.falha("%s devolveu None: falta o return na função (o print só mostra na tela; o return "
                      "devolve o valor)" % curto(expr, 60))
        elif rotulo:
            out.falha("ainda não: %s (a conferência recebeu %s, e o certo é %s)" % (rotulo, curto(t["obtido"], 80), t["esperado"]))
        else:
            out.falha("%s devolveu %s, e o certo é %s" % (expr, curto(t["obtido"], 80), t["esperado"]))


# ------------------------------------------------------------ a copia com outros dados
def copiar_pasta(rel, destino):
    origem = os.path.join(RAIZ, rel)
    if not os.path.isdir(origem):
        return
    alvo = os.path.join(destino, rel)
    os.makedirs(alvo, exist_ok=True)
    for nome in os.listdir(origem):
        p = os.path.join(origem, nome)
        if os.path.isfile(p) and os.path.getsize(p) < 5000000:
            shutil.copyfile(p, os.path.join(alvo, nome))


def trocar_valor(fonte, nome, novo):
    """Troca o valor de "nome = ..." (no corpo do programa) pelo texto novo. None se não achar."""
    try:
        arvore = ast.parse(fonte)
    except SyntaxError:
        return None
    for no in arvore.body:
        if (isinstance(no, ast.Assign) and len(no.targets) == 1 and isinstance(no.targets[0], ast.Name)
                and no.targets[0].id == nome):
            v = no.value
            b = fonte.encode("utf-8")
            inicios = [0]
            for linha in b.split(b"\n"):
                inicios.append(inicios[-1] + len(linha) + 1)
            ini = inicios[v.lineno - 1] + v.col_offset
            fim = inicios[v.end_lineno - 1] + v.end_col_offset
            return (b[:ini] + novo.encode("utf-8") + b[fim:]).decode("utf-8")
    return None


def rodar_copia(arq, variantes, troca):
    """Roda o programa numa pasta temporaria, com outros dados. None se a troca nao achou o nome."""
    tmp = tempfile.mkdtemp(prefix="conferir-")
    try:
        copiar_pasta(os.path.dirname(arq), tmp)
        copiar_pasta("dados", tmp)
        for destino, origem in variantes:
            alvo = os.path.join(tmp, destino)
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            shutil.copyfile(os.path.join(RAIZ, origem), alvo)
        if troca:
            caminho = os.path.join(tmp, arq)
            with open(caminho, encoding="utf-8", errors="replace") as f:
                novo = trocar_valor(f.read(), troca[0], troca[1])
            if novo is None:
                return None
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(novo)
        return executar(arq, cwd=tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def ler_opcoes_copia(a):
    variantes = []
    for v in a.variante:
        destino, _, origem = v.partition("=")
        variantes.append((destino.strip(), origem.strip()))
    troca = None
    if a.troca:
        nome, _, valor = a.troca.partition("=")
        troca = (nome.strip(), valor.strip())
    return variantes, troca


# --------------------------------------------------------------------- comandos
def cmd_conferir(a):
    out = Saida()
    arq = a.arquivo
    if not os.path.isfile(os.path.join(RAIZ, arq)):
        out.falha(a.falta or "falta o arquivo %s" % arq)
        out.fim()
        return 0
    for t in a.testa:
        if len(t) not in (2, 3):
            out.falha("(conferência) --testa precisa de EXPR ESPERADO [ROTULO]")
            out.fim()
            return 0
    out.ok("%s existe" % arq)
    r = executar(arq, testes=a.testa)
    roda = sugestao(arq)
    bateu = False
    if r.estourou:
        out.falha("%s não terminou em %g segundos: tem um laço que não acaba? (veja com %s)" % (arq, LIMITE, roda))
    elif r.erro:
        e = r.erro
        onde = " na linha %d" % e["linha"] if e["linha"] else ""
        out.falha("%s parou%s (%s): %s" % (arq, onde or " com erro", e["tipo"], explicar(e["tipo"], e["mensagem"])))
        if e["texto"]:
            out.info("linha %d:  %s" % (e["linha"], e["texto"]))
        n = len(linhas_de(r.saida))
        if n:
            out.info("antes do erro, o programa imprimiu %d linha(s)" % n)
        out.info("para ver o erro inteiro: %s" % roda)
    elif r.codigo:
        out.falha("%s terminou com o código de saída %s (um exit no programa?)" % (arq, r.codigo))
    else:
        out.ok("roda até o fim, sem erro")
        if a.linha:
            obtido = linhas_de(r.saida)
            if not obtido:
                out.falha("o programa rodou, mas não imprimiu nada: falta o print")
            else:
                bateu = comparar(a.linha, obtido, out)
        else:
            bateu = True
    if a.usa:
        with open(os.path.join(RAIZ, arq), encoding="utf-8", errors="replace") as f:
            requisitos(f.read(), a.usa, out)
    if r.testes:
        mostrar_testes(r.testes, [t[2] if len(t) > 2 else "" for t in a.testa], out)
    variantes, troca = ler_opcoes_copia(a)
    if (variantes or troca) and a.hash and bateu:
        conferir_copia(arq, variantes, troca, a.hash, out)
    out.fim()
    return 0


def conferir_copia(arq, variantes, troca, esperado, out):
    if troca:
        como = "com %s = %s no lugar da sua" % troca
    else:
        como = "com outros dados (%s)" % ", ".join(o for _, o in variantes)
    r = rodar_copia(arq, variantes, troca)
    if r is None:
        out.falha("não achei a linha %s = ... no seu programa: a conferência troca esse valor por outro, "
                  "então o nome precisa ser este" % troca[0])
        return
    if r.estourou:
        out.falha("%s, o programa não terminou em %g segundos" % (como, LIMITE))
        return
    if r.erro:
        e = r.erro
        onde = " na linha %d" % e["linha"] if e["linha"] else ""
        out.falha("%s, o programa parou com erro%s (%s): %s" % (como, onde, e["tipo"], explicar(e["tipo"], e["mensagem"])))
        return
    linhas = linhas_de(r.saida)
    if assinatura(linhas) == esperado:
        out.ok("%s, o resultado também está certo" % como)
        return
    if troca:
        out.falha("%s, o resultado não bate: faça as contas na mão para essa lista e compare com o que "
                  "saiu (abaixo)" % como)
    else:
        out.falha("%s, o resultado não bate: o programa precisa calcular tudo a partir do arquivo e valer "
                  "para qualquer um, não só para este (o que saiu está abaixo)" % como)
    out.info("com os outros dados, o programa imprimiu:")
    for l in linhas[:12]:
        out.info("  " + l)
    if len(linhas) > 12:
        out.info("  (... mais %d linha(s))" % (len(linhas) - 12))


def cmd_hash(a):
    variantes, troca = ler_opcoes_copia(a)
    r = rodar_copia(a.arquivo, variantes, troca) if (variantes or troca) else executar(a.arquivo)
    if r is None:
        print("não achei %s = ... no programa" % troca[0])
        return 1
    linhas = linhas_de(r.saida)
    print("\n".join(linhas))
    if r.erro or r.estourou:
        print("(o programa deu erro: %s)" % (r.erro or "passou do limite de tempo"))
        return 1
    print("hash: %s" % assinatura(linhas))
    return 0


def cmd_rodar(a):
    etapa = (a.etapa or "").strip()
    chamado = (a.chamado or "").strip().lower()
    if chamado:
        progs = sorted(glob.glob(os.path.join(RAIZ, "cenarios", chamado, "programa", "*.py")))
        if not re.match(r"^[a-z]\d$", chamado) or not progs:
            print(R + "❌ Chamado desconhecido: %s." % chamado + F + " A lista: make cenarios")
            return 2
        arq = "chamados/%s/%s" % (chamado, os.path.basename(progs[0]))
        if not os.path.isfile(os.path.join(RAIZ, arq)):
            print(R + "❌ %s não existe: abra o chamado com make cenario c=%s" % (arq, chamado) + F)
            return 1
        depois = "make conferir c=%s" % chamado
    elif etapa:
        if not etapa.isdigit():
            print("uso: make rodar e=1   (N é o número da etapa)")
            return 2
        arq = "meu/e%s.py" % etapa
        if not os.path.isfile(os.path.join(RAIZ, arq)):
            print(R + "❌ Falta o arquivo %s. Crie e abra no editor (code %s ou nano %s): o roteiro da "
                  "etapa %s mostra como." % (arq, arq, arq, etapa) + F)
            return 1
        depois = "make conferir e=%s" % etapa
    else:
        print("uso: make rodar e=1   (o seu programa meu/e1.py)   ou   make rodar c=j1   (o programa do chamado j1)")
        return 2
    print(C + "  ▶️  python3 %s   (para parar: Ctrl+C)" % arq + F)
    print()
    sys.stdout.flush()
    r = executar(arq, capturar=False)
    print()
    if r.estourou:
        print(R + "❌ O programa passou de %g segundos e foi parado. Tem um laço que não acaba (um while "
              "sem fim)? Ou ele espera você digitar algo (input)?" % LIMITE + F)
        return 1
    if r.parado:
        print(C + "⏹️  Você parou o programa (Ctrl+C)." + F)
        return 130
    if r.erro:
        e = r.erro
        if e["linha"]:
            print("  linha %d de %s:  %s" % (e["linha"], arq, e["texto"]))
            print(R + "❌ %s na linha %d: %s" % (e["tipo"], e["linha"], explicar(e["tipo"], e["mensagem"])) + F)
        else:
            print(R + "❌ %s: %s" % (e["tipo"], explicar(e["tipo"], e["mensagem"])) + F)
        return 1
    if r.codigo:
        print(R + "❌ O programa terminou com o código de saída %s." % r.codigo + F)
        return 1
    print(V + "✅ O programa rodou até o fim." + F + " Para conferir: " + depois)
    return 0


def main(argv):
    if argv[:1] == ["filho"]:
        return filho(argv[1], argv[2], argv[3] if len(argv) > 3 else "")
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(prog="rodar.py", description="Roda e confere os programas da disciplina.")
    sub = p.add_subparsers(dest="cmd")
    pr = sub.add_parser("rodar")
    pr.add_argument("--etapa", default="")
    pr.add_argument("--chamado", default="")
    for nome in ("conferir", "hash"):
        pc = sub.add_parser(nome)
        pc.add_argument("arquivo")
        pc.add_argument("--falta", default="")
        pc.add_argument("--linha", action="append", default=[])
        pc.add_argument("--usa", action="append", default=[])
        pc.add_argument("--testa", nargs="+", action="append", default=[])
        pc.add_argument("--variante", action="append", default=[])
        pc.add_argument("--troca", default="")
        pc.add_argument("--hash", default="")
    a = p.parse_args(argv)
    if a.cmd == "rodar":
        return cmd_rodar(a)
    if a.cmd == "conferir":
        return cmd_conferir(a)
    if a.cmd == "hash":
        return cmd_hash(a)
    p.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

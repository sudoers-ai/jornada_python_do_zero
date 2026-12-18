#!/usr/bin/env bash
# ==========================================================================
# (manutencao) a conferencia de cada etapa reprova o que esta errado e aprova a resposta?
#
#   make testar-trilha            sem o arquivo, vazio, com erro de sintaxe, com a saida errada
#                                 e com um laco sem fim: cada etapa reprova, e a ultima linha
#                                 diz o que falta
#   make testar-trilha s=PASTA    e tambem: com PASTA/eN.py em meu/eN.py, cada etapa passa, a
#                                 "decoreba" (a saida certa escrita em prints) nao passa nas
#                                 etapas 3 a 5, e o make status termina com Trilha concluida
#
# As respostas NAO ficam neste repositorio, que e publico. Tudo roda numa copia
# limpa do repositorio: o meu/ do aluno nao e tocado.
# ==========================================================================
set -uo pipefail
raiz=$(cd "$(dirname "$0")/.." && pwd)
S="${1:-}"
if [ -n "$S" ]; then
  S0="$S"
  S=$(cd "$S" 2>/dev/null && pwd) || { echo "A pasta de soluções não existe: $S0" >&2; exit 1; }
fi
t=$(mktemp -d)
(cd "$raiz" && git ls-files -z --cached --others --exclude-standard | tar --null -T - -cf - | tar -xf - -C "$t")
cd "$t" || exit 1
rm -rf meu saida chamados .cenarios
falhas=0
ok()  { echo "  ✅ $*"; }
fal() { echo "  ❌ $*"; falhas=$((falhas + 1)); }
ultima() { sed 's/\x1b\[[0-9;]*m//g' | grep -v '^make' | grep -v '^\s*$' | tail -1; }
reprova() {   # reprova <e> <trecho da ultima linha> <o caso>
  local saida l
  if saida=$(make -s conferir e="$1" 2>&1); then fal "e$1 $3: passou, e não devia"; return; fi
  l=$(echo "$saida" | ultima)
  case "$l" in
    *"Etapa $1 ainda não: "*"$2"*) ok "e$1 $3: $l" ;;
    *) fal "e$1 $3: a última linha não diz \"$2\": $l" ;;
  esac
}
decoreba() {   # decoreba <e>: o que a resposta imprime, em prints, com os comandos que a etapa pede
  python3 - "$1" <<'FIM'
import subprocess, sys
e = sys.argv[1]
saida = subprocess.run([sys.executable, "meu/e%s.py" % e], stdout=subprocess.PIPE, universal_newlines=True).stdout
enfeite = "valores = [120, 45, 300, 80, 210, 60]\nquantos = {}\nfor v in valores:\n    pass\n"
enfeite += "def frete(estado, valor):\n    return 0\n\ndef total(estado, valor):\n    return valor\n"
with open("meu/e%s.py" % e, "w", encoding="utf-8") as f:
    f.write(enfeite + "".join("print(%r)\n" % l for l in saida.splitlines()))
FIM
}

echo "Trilha, sem a resposta:"
mkdir -p meu
for e in 1 2 3 4 5; do
  rm -f "meu/e$e.py"
  reprova "$e" "falta o arquivo meu/e$e.py" "sem o arquivo"
  : > "meu/e$e.py"
  reprova "$e" "não imprimiu nada" "com o arquivo vazio"
  printf 'print("Olá"\n' > "meu/e$e.py"
  reprova "$e" "parou na linha 1 (SyntaxError)" "com um parêntese aberto"
  printf 'print("Olá")\n' > "meu/e$e.py"
  reprova "$e" "linha 1: esperado" "com a saída errada"
done
printf 'while True:\n    pass\n' > meu/e1.py
JORNADA_LIMITE=2 reprova 1 "não terminou em 2 segundos" "com um laço sem fim"
printf 'total = 0\nprint("Total: " + total)\n' > meu/e1.py
reprova 1 "parou na linha 2 (TypeError)" "somando texto com número"
if saida=$(make -s rodar e=1 2>&1); then fal "make rodar e=1 com erro terminou com 0"
else ok "make rodar e=1 com erro: $(echo "$saida" | ultima)"; fi

if [ -n "$S" ]; then
  echo; echo "Trilha, com as respostas de $S:"
  for e in 1 2 3 4 5; do
    if [ ! -f "$S/e$e.py" ]; then fal "e$e: sem resposta em $S/e$e.py"; continue; fi
    cp "$S/e$e.py" "meu/e$e.py"
    if saida=$(make -s conferir e="$e" 2>&1); then
      l=$(echo "$saida" | ultima)
      case "$l" in "✅ Etapa $e conferida ("*) ok "e$e aprova a resposta: $l" ;; *) fal "e$e: passou, mas a última linha é: $l" ;; esac
    else fal "e$e: a resposta não passou: $(echo "$saida" | ultima)"; fi
    if ! make -s rodar e="$e" > /dev/null 2>&1; then fal "e$e: make rodar e=$e falhou com a resposta"; fi
    if [ "$e" -ge 3 ]; then
      decoreba "$e"
      if saida=$(make -s conferir e="$e" 2>&1); then fal "e$e: a decoreba (só prints) passou"
      else ok "e$e reprova a decoreba: $(echo "$saida" | ultima)"; fi
      cp "$S/e$e.py" "meu/e$e.py"
    fi
  done
  if make -s status 2>&1 | grep -q "Trilha concluída"; then ok "make status: Trilha concluída"
  else fal "make status não terminou com Trilha concluída"; fi
fi

cd /; rm -rf "$t"
echo
if [ "$falhas" -gt 0 ]; then echo "❌ $falhas problema(s) na trilha."; exit 1; fi
echo "✅ trilha testada${S:+ com as respostas}."

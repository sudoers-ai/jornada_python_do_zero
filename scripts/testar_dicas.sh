#!/usr/bin/env bash
# ==========================================================================
# (manutencao) a dica 3 resolve o chamado ao pe da letra?
#
#   make testar-dicas           todos os chamados
#   make testar-dicas c=s1      so um
#
# Para cada chamado: copia limpa do repositorio (o trabalho do aluno nao e
# tocado), abre o chamado, roda os blocos bash da dica 3 na ordem, a partir
# da pasta da disciplina, e confere.
# ==========================================================================
set -uo pipefail
raiz=$(cd "$(dirname "$0")/.." && pwd)
lista=${1:-$(cd "$raiz/cenarios" && ls -d */ | tr -d / | sort)}
CERCA='```'
falhas=0
for c in $lista; do
  [ -f "$raiz/cenarios/$c/dica3.md" ] || { echo "❌ $c: não tem cenarios/$c/dica3.md"; falhas=$((falhas + 1)); continue; }
  t=$(mktemp -d)
  (cd "$raiz" && git ls-files -z --cached --others --exclude-standard | tar --null -T - -cf - | tar -xf - -C "$t")
  cd "$t" || exit 1
  git init -q && git add -A && git -c user.name=t -c user.email=t@t commit -qm copia
  if ! make -s cenario c="$c" > abrir.log 2>&1; then
    echo "❌ $c: o chamado não abriu"; tail -3 abrir.log; falhas=$((falhas + 1)); cd /; rm -rf "$t"; continue
  fi
  awk -v f="$CERCA" 'index($0, f "bash") == 1 {p = 1; next} index($0, f) == 1 {p = 0} p' "cenarios/$c/dica3.md" > dica.sh
  if [ ! -s dica.sh ]; then
    echo "❌ $c: a dica 3 não tem bloco bash"; falhas=$((falhas + 1))
  else
    bash dica.sh > dica.log 2>&1
    if make -s conferir c="$c" > conferir.log 2>&1; then
      echo "✅ $c: a dica 3 resolve"
    else
      echo "❌ $c: seguindo a dica 3, ainda não: $(tail -1 conferir.log | sed 's/\x1b\[[0-9;]*m//g')"
      sed 's/^/     | /' dica.log | tail -8; falhas=$((falhas + 1))
    fi
  fi
  cd /; rm -rf "$t"
done
echo ""
if [ "$falhas" -eq 0 ]; then echo "✅ todas as dicas 3 resolvem o chamado."; else echo "❌ $falhas dica(s) não resolvem."; exit 1; fi

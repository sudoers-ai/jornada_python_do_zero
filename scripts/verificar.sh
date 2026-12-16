#!/usr/bin/env bash
# make verificar - o terreno: python3 (3.8 ou mais novo), make e bash. Grava saida/verificar.ok.
cd "$(dirname "$0")/.." && . scripts/comum.sh
falta=0
mostra() { if [ -n "$2" ]; then echo -e "  ${V}✅${F} $1: $2"; else echo -e "  ${R}❌${F} $1 não encontrado"; falta=1; fi; }
echo; echo -e "  ${N}Conferindo o terreno${F}"
pyv=$(python3 -c 'import sys; print("%d.%d.%d" % sys.version_info[:3])' 2>/dev/null)
if [ -z "$pyv" ]; then
  echo -e "  ${R}❌${F} python3 não encontrado"; falta=1
elif python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)'; then
  echo -e "  ${V}✅${F} python3: $pyv"
else
  echo -e "  ${R}❌${F} python3 $pyv é antigo: a disciplina precisa do 3.8 ou mais novo"; falta=1
fi
mostra make "$(make --version 2>/dev/null | sed -n 1p)"
mostra bash "${BASH_VERSION%%(*}"
if command -v code >/dev/null 2>&1; then echo -e "  ${C}ℹ️  editor: VS Code (code meu/e1.py abre o arquivo)${F}"
elif command -v nano >/dev/null 2>&1; then echo -e "  ${C}ℹ️  editor no terminal: nano (nano meu/e1.py abre o arquivo)${F}"
else echo -e "  ${C}ℹ️  nenhum editor encontrado: instale o VS Code (veja o README)${F}"; fi
echo -e "  ${C}ℹ️  esta disciplina não usa Docker${F}"
echo
if [ "$falta" = 1 ]; then echo -e "${R}❌ Falta alguma coisa acima. Veja os pré-requisitos no README.${F}"; exit 1; fi
mkdir -p saida && { python3 --version; make --version 2>/dev/null | sed -n 1p; date; } > saida/verificar.ok 2>&1
echo -e "${V}✅ Terreno pronto.${F} Continue o roteiro da etapa 1."

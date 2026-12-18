#!/usr/bin/env bash
# ==========================================================================
# Os chamados do dia a dia: um programa da Liga com defeito, na sua pasta.
#
#   make cenario c=j1     abre o chamado j1 (poe o programa em chamados/j1/ e mostra o pedido)
#   make rodar c=j1       roda o programa do chamado
#   make dica c=j1        a proxima dica (sao 3: onde olhar, o que esta errado,
#                         como resolver)
#   make conferir c=j1    resolveu? o programa imprime o certo, tambem com outros dados?
#   make cenarios         os chamados: abertos, resolvidos e as dicas vistas
#   make cenario c=0      desfaz os chamados abertos (apaga as pastas deles em chamados/)
#
# Cada chamado e uma pasta em cenarios/<c>/ (veja cenarios/README.md). O
# estado fica em .cenarios/, fora do git. O repositorio nao sabe de pontos:
# o relogio e o placar sao da Jornada.
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

ESTADO=.cenarios
ORDEM="j1 j2 j3 p1 p2 p3 s1 s2 s3"
mkdir -p "$ESTADO"

# negrito de verdade (bytes), para o sed do md(); \140 e a crase
NB=$(printf '\033[1m'); NF=$(printf '\033[0m'); CRASE=$(printf '\140')

existentes() { local c; for c in $ORDEM; do [ -f "cenarios/$c/chamado.md" ] && echo "$c"; done; return 0; }
existe()     { [ -n "$1" ] && [ -f "cenarios/$1/chamado.md" ]; }
titulo()     { sed -n 's/^# //p' "cenarios/$1/chamado.md" | head -1; }
agora()      { date +%Y-%m-%dT%H:%M:%S; }
programa()   { local p; p=$(ls "cenarios/$1/programa/"*.py 2>/dev/null | head -1); [ -n "$p" ] && basename "$p"; return 0; }
md() {   # markdown simples, legivel no terminal; o codigo entre cercas sai como esta, para copiar e colar
  awk -v nb="$NB" -v nf="$NF" -v c="$CRASE" '
    index($0, c c c) == 1 { dentro = !dentro; next }
    dentro { print; next }
    /^[ \t]*<!--.*-->[ \t]*$/ { next }
    {
      if (match($0, /^#+ /)) $0 = nb substr($0, RLENGTH + 1) nf
      while (match($0, /\*\*[^*]+\*\*/)) $0 = substr($0, 1, RSTART - 1) nb substr($0, RSTART + 2, RLENGTH - 4) nf substr($0, RSTART + RLENGTH)
      sub(/^>/, "│"); gsub(c, "")
      print "  " $0
    }' "$1"
}
desconhecido() {
  echo -e "${R}❌ Chamado desconhecido: ${1:-(vazio)}.${F} Os que existem: $(existentes | tr '\n' ' ')"
  exit 1
}

# ---- o que os scripts de cada chamado (abrir.sh, desfazer.sh, conferir.sh) usam
FALHAS=""
passou() { printf "  ${V}✅${F} %s\n" "$*"; }
falhou() { printf "  ${R}❌${F} %s\n" "$*"; [ -n "$FALHAS" ] || FALHAS="$*"; }
recusa() { echo; echo -e "${R}❌ $*${F}"; exit 1; }          # falta um pre-requisito
# copia cenarios/<c>/programa/ para chamados/<c>/; o que o aluno tinha la vai para chamados/<c>.anterior/
instalar_programa() {
  local c="$CHAMADO" destino="chamados/$CHAMADO"
  command -v python3 >/dev/null 2>&1 || recusa "Falta o python3. Veja os pré-requisitos no README (make verificar)."
  [ -d "cenarios/$c/programa" ] || recusa "cenarios/$c/programa não existe. Atualize a disciplina."
  if [ -d "$destino" ] && ! diff -rq "cenarios/$c/programa" "$destino" >/dev/null 2>&1; then
    rm -rf "$destino.anterior"; mv "$destino" "$destino.anterior"
    echo -e "  ${C}A versão que você tinha de $destino ficou em $destino.anterior/${F}"
  fi
  rm -rf "$destino"; mkdir -p chamados
  cp -R "cenarios/$c/programa" "$destino"
}

# -------------------------------------------------------------- comandos
abrir() {
  local c="$1" x feitos="" prog
  if [ "$c" = 0 ]; then
    for x in $(existentes); do
      [ -f "$ESTADO/$x.aberto" ] || continue
      ( CHAMADO=$x; . "cenarios/$x/desfazer.sh" )
      rm -f "$ESTADO/$x.aberto"; feitos="$feitos $x"
    done
    if [ -z "$feitos" ]; then echo "  Nenhum chamado aberto. Para ver todos: make cenarios"; return 0; fi
    echo -e "${V}✅ Desfeito(s):$feitos.${F} As pastas deles em chamados/ foram apagadas."
    return 0
  fi
  existe "$c" || desconhecido "$c"
  ( CHAMADO=$c; . "cenarios/$c/abrir.sh" ) || exit 1
  agora > "$ESTADO/$c.aberto"
  rm -f "$ESTADO/$c.resolvido"
  echo
  md "cenarios/$c/chamado.md"
  echo
  prog=$(programa "$c")
  if [ -d "chamados/$c" ]; then
    echo -e "  ${N}📂 Onde fica:${F} $(pwd)/chamados/$c"
    [ -n "$prog" ] && echo -e "  ${N}▶️  Rodar:${F} make rodar c=$c      ${C}(é o mesmo que python3 chamados/$c/$prog)${F}"
    echo
  fi
  echo -e "  ${N}✅ Conferir:${F} make conferir c=$c      ${N}💡 Travou?${F} make dica c=$c"
  echo
  echo -e "${V}✅ Chamado $c aberto.${F}"
}

dica() {
  local c="$1" n i
  existe "$c" || desconhecido "$c"
  if [ ! -f "$ESTADO/$c.aberto" ] && [ ! -f "$ESTADO/$c.resolvido" ]; then
    echo -e "${R}❌ Abra o chamado primeiro:${F} make cenario c=$c"; exit 1
  fi
  n=$(cat "$ESTADO/$c.dicas" 2>/dev/null || echo 0)
  if [ "$n" -ge 3 ]; then
    echo "  Você já viu as 3 dicas. Aqui estão de novo:"; echo
    for i in 1 2 3; do md "cenarios/$c/dica$i.md"; echo; done
    return 0
  fi
  n=$((n + 1))
  echo; md "cenarios/$c/dica$n.md"; echo
  echo "$n" > "$ESTADO/$c.dicas"
  if [ "$n" -lt 3 ]; then echo -e "  ${C}(dica $n de 3; a próxima: make dica c=$c)${F}"; else echo -e "  ${C}(dica 3 de 3)${F}"; fi
}

listar() {
  local nivel l nome deste c s d
  echo; echo -e "  ${N}Chamados do dia a dia${F}  ${C}(abra um com: make cenario c=j1)${F}"
  for nivel in "j:🟢 Júnior" "p:🟡 Pleno" "s:🔴 Sênior"; do
    l=${nivel%%:*}; nome=${nivel#*:}; echo
    deste=$(existentes | grep "^$l" || true)
    if [ -z "$deste" ]; then echo -e "  $nome  ${C}(ainda não chegaram)${F}"; continue; fi
    echo "  $nome"
    for c in $deste; do
      if [ -f "$ESTADO/$c.resolvido" ]; then s="${V}✅ resolvido${F}"
      elif [ -f "$ESTADO/$c.aberto" ]; then s="${A}⏳ aberto${F}"
      else s="${C}—${F}"; fi
      d=$(cat "$ESTADO/$c.dicas" 2>/dev/null || echo 0)
      [ "$d" -gt 0 ] && s="$s ${C}· $d dica(s)${F}"
      echo -e "    $c  $(titulo "$c")  $s"
    done
  done
  echo
}

conferir() {
  local c="$1"
  existe "$c" || desconhecido "$c"
  if [ ! -f "$ESTADO/$c.aberto" ]; then
    echo -e "${R}❌ O chamado $c não está aberto. Abra com: make cenario c=$c${F}"; exit 1
  fi
  echo; echo -e "  ${N}$c${F} — $(titulo "$c")"
  CHAMADO=$c
  . "cenarios/$c/conferir.sh"
  echo
  if [ -n "$FALHAS" ]; then printf "${R}❌ Ainda não: %s${F}\n" "$FALHAS"; exit 1; fi
  agora > "$ESTADO/$c.resolvido"
  echo -e "${V}✅ Chamado $c resolvido.${F}"
}

case "${1:-}" in
  abrir|conferir)
    "$1" "$(echo "${2:-}" | tr 'A-Z' 'a-z')" ;;
  dica)   dica "$(echo "${2:-}" | tr 'A-Z' 'a-z')" ;;
  listar) listar ;;
  *) echo "uso: bash scripts/cenario.sh abrir|dica|conferir <c>   |   bash scripts/cenario.sh listar"; exit 2 ;;
esac

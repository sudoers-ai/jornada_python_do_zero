#!/usr/bin/env bash
# ==========================================================================
# (manutencao) sentinela leve desta disciplina (roda na maquina, sem Docker):
#  - liga.versao declara a FAMILIA de imagens (e nao "latest");
#  - nada no Makefile nem no workflow aponta para uma imagem ":lat"+"est";
#  - a conferencia opcional usa a imagem liga-base da familia fixada;
#  - os links de arquivo .md citados no README existem;
#  - o texto que o aluno le nao fala em "moeda" (o placar e da Jornada);
#  - cada chamado e assinado pela pessoa fixa do elenco da Liga.
# So python3/bash: roda em qualquer liga-* e na maquina do aluno (bash 3.2+).
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
falhas=0
fal() { echo "  X $*"; falhas=$((falhas + 1)); }
ok()  { echo "  OK $*"; }

fam=$(sed -n 's/^FAMILIA=//p' liga.versao 2>/dev/null | tr -d ' ')
if [ -z "$fam" ]; then fal "liga.versao sem FAMILIA="
elif [ "$fam" = "latest" ]; then fal "FAMILIA nao pode ser latest"
else ok "liga.versao fixa a familia $fam"; fi

marca=":lat""est"
if grep -rnI "$marca" Makefile .github 2>/dev/null; then
  fal "ha referencia a uma imagem $marca"
else ok "nenhuma imagem $marca no Makefile nem no workflow"; fi

if grep -qF 'ghcr.io/sudoers-ai/liga-base:$(FAMILIA)' Makefile; then
  ok "a conferencia opcional usa liga-base da familia"
else fal "o Makefile nao aponta para liga-base da familia"; fi

links_ok=1
while read -r m; do
  m=${m#*](}; m=${m%)}; m=${m#./}
  [ -z "$m" ] && continue
  [ -f "$m" ] || { fal "link quebrado no README: $m"; links_ok=0; }
done < <(grep -oE '\]\([^)]+\.md\)' README.md)
[ "$links_ok" -eq 1 ] && ok "os links .md do README existem"

# "moeda"/moedas e o icone nao aparecem no texto do aluno (o placar e da Jornada)
alvos=(README.md cenarios/README.md)
for f in trilha/*/README.md cenarios/*/chamado.md cenarios/*/dica*.md; do
  [ -f "$f" ] && alvos+=("$f")
done
if grep -ni -e 'moeda' -e '🪙' "${alvos[@]}" >/dev/null 2>&1; then
  fal "a palavra moeda (ou o icone) aparece no texto do aluno:"
  grep -ni -e 'moeda' -e '🪙' "${alvos[@]}" 2>/dev/null | sed 's/^/     /'
else ok "o texto do aluno nao fala em moeda"; fi

# cada chamado e assinado pela pessoa fixa do elenco (LIGA_ELENCO_E_ANCORAS)
esperado_de() {
  case "$1" in
    j1) echo "Carla, do Atendimento" ;;
    j2) echo "Rafaela, da Controladoria" ;;
    j3) echo "Paulo, da Logística" ;;
    p1) echo "Eduardo, da Diretoria Comercial" ;;
    p2) echo "Sônia, do Cadastro" ;;
    p3) echo "Paulo, da Logística" ;;
    s1) echo "Rafaela, da Controladoria" ;;
    s2) echo "Hugo, do Site" ;;
    s3) echo "Teresa, diretora de Operações" ;;
  esac
}
elenco_ok=1
for c in j1 j2 j3 p1 p2 p3 s1 s2 s3; do
  linha=$(sed -n 's/^\*\*De:\*\* //p' "cenarios/$c/chamado.md")
  esp=$(esperado_de "$c")
  if [ "$linha" != "$esp" ]; then
    fal "$c assinado por \"$linha\", e o elenco fixo e \"$esp\""
    elenco_ok=0
  fi
done
[ "$elenco_ok" -eq 1 ] && ok "os 9 chamados seguem o elenco fixo da Liga"

# as secoes de video geradas (videos.yml) batem com o catalogo (so python3)
if ! command -v python3 >/dev/null 2>&1; then fal "falta o python3 nesta máquina: não deu para conferir as seções de vídeo"
elif python3 gerar_videos.py --conferir >/dev/null 2>&1; then ok "as secoes de video batem com o catalogo"
else fal "as secoes de video nao batem com o catalogo (rode: python3 gerar_videos.py --conferir)"; fi

echo
if [ "$falhas" -gt 0 ]; then echo "X $falhas problema(s) na documentacao."; exit 1; fi
echo "OK documentacao conferida."

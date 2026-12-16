#!/usr/bin/env bash
# Cores e funcoes usadas pelos scripts. Nada aqui muda o seu trabalho.
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; N="\033[1m"; F="\033[0m"

# roda um programa pelo scripts/rodar.py e transforma o que ele responde em ✅ e ❌.
# Quem chama define passou e falhou (scripts/conferir.sh e scripts/cenario.sh).
conferir_programa() {   # conferir_programa <arquivo.py> [opcoes do rodar.py conferir]
  local tipo msg fim=""
  if ! command -v python3 >/dev/null 2>&1; then
    falhou "falta o python3: veja os pré-requisitos no README (make verificar)"; return 0
  fi
  while IFS=$'\t' read -r tipo msg; do
    case "$tipo" in
      ok)    passou "$msg" ;;
      falha) falhou "$msg" ;;
      fim)   fim=1 ;;
      info)  printf "     ${C}%s${F}\n" "$msg" ;;
      *)     printf "     %s\n" "$tipo${msg:+ $msg}" ;;
    esac
  done < <(python3 scripts/rodar.py conferir "$@" 2>&1)
  [ -n "$fim" ] || falhou "a conferência quebrou no meio (scripts/rodar.py): avise o professor"
  return 0
}

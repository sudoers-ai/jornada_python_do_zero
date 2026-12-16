# ==========================================================================
# Python do zero - atalhos
#
#   make ajuda      lista tudo
#
# Cada alvo e um botao na aba Comandos da Jornada. Os scripts estao em scripts/.
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash

.PHONY: ajuda verificar rodar status conferir limpar cenario dica cenarios testar-cenarios testar-dicas testar-trilha

ajuda:       ## mostra esta ajuda
	@echo ""
	@echo "  Python do zero"
	@echo "  ---------------------------------------------------------------"
	@grep -E '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36mmake %-16s\033[0m %s\n", $$1, $$2}'
	@echo ""

# ------------------------------------------------------------------ trilha
verificar:   ## confere python3 (3.8 ou mais novo), make e bash (etapa 1)
	@bash scripts/verificar.sh

rodar:       ## roda o seu programa: uma etapa (make rodar e=1) ou um chamado (make rodar c=j1)
	@command -v python3 >/dev/null || { echo "Falta o python3: veja os pre-requisitos no README (make verificar)"; exit 1; }
	@python3 scripts/rodar.py rodar --etapa "$(e)" --chamado "$(c)"

status:      ## onde eu parei? as etapas e os chamados
	@bash scripts/status.sh

conferir:    ## fiz certo? uma etapa (make conferir e=1) ou um chamado (make conferir c=j1)
	@if [ -n "$(c)" ]; then bash scripts/cenario.sh conferir "$(c)"; else bash scripts/conferir.sh $(e); fi

limpar:      ## APAGA o seu trabalho (meu/, saida/ e chamados/) para recomecar do zero
	@bash scripts/cenario.sh abrir 0 >/dev/null; rm -rf saida meu chamados .cenarios
	@echo "  Pronto: a pasta voltou a ser so a do curso. Recomece pela etapa 1."

# ---------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/testar_cenarios.sh $(s)

testar-dicas: ## (manutencao) segue a dica 3 de cada chamado ao pe da letra, numa copia, e confere (c=s1 so um)
	@bash scripts/testar_dicas.sh $(c)

testar-trilha: ## (manutencao) cada etapa reprova o que esta errado, numa copia; s=PASTA confere tambem as respostas
	@bash scripts/testar_trilha.sh $(s)

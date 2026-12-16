#!/usr/bin/env bash
# make status - onde eu parei?
cd "$(dirname "$0")/.." && . scripts/comum.sh
echo; echo -e "  ${N}Onde eu parei?${F}"
proxima=""
for e in 1 2 3 4 5; do
  if bash scripts/conferir.sh $e >/dev/null 2>&1; then echo -e "  ${V}✅${F} etapa $e"
  else echo -e "  ${C}⬜ etapa $e${F}"; [ -n "$proxima" ] || proxima=$e; fi
done
bash scripts/cenario.sh listar
if [ -n "$proxima" ]; then echo -e "  Próximo passo: a etapa $proxima (make conferir e=$proxima diz o que falta)"
else echo -e "  ${V}🏁 Trilha concluída.${F} Agora, os chamados: make cenario c=j1"; fi
echo

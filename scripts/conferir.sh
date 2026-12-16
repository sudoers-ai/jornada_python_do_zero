#!/usr/bin/env bash
# make conferir e=N - "fiz certo?" Roda o seu meu/eN.py e compara o que ele imprime com a
# saida esperada, linha por linha. Nao muda nada. As respostas nao estao aqui (o repositorio
# e publico): so o que o programa tem que mostrar, e o hash do que ele mostra com outros dados.
cd "$(dirname "$0")/.." && . scripts/comum.sh
e="${1:-}"; FALHAS=""
passou() { printf "  ${V}✅${F} %s\n" "$*"; }
falhou() { printf "  ${R}❌${F} %s\n" "$*"; [ -n "$FALHAS" ] || FALHAS="$*"; }
falta() { echo "falta o arquivo meu/e$1.py: crie e abra no editor, como no passo $2 do roteiro da etapa $1"; }
case "$e" in
  1) titulo="O primeiro programa: print e variáveis"; seguinte="trilha/02_decisoes_e_listas/README.md"
     conferir_programa meu/e1.py --falta "$(falta 1 3)" --usa variavel --usa multiplicacao \
       --linha "Olá! Este é o meu primeiro programa." \
       --linha "Loja: Liga Sudoers" \
       --linha "A Liga entrega em SP, MG e RJ." \
       --linha "Pedidos hoje: 12" \
       --linha "Preço da camiseta: R$ 45" \
       --linha "Faturamento do dia: R$ 540" ;;
  2) titulo="Decisões e listas: if e listas"; seguinte="trilha/03_repeticao/README.md"
     conferir_programa meu/e2.py --falta "$(falta 2 1)" --usa lista --usa if \
       --linha "A Liga entrega em 3 estados." \
       --linha "O primeiro é SP e o último é RJ." \
       --linha "Agora são 4 estados, com ES no fim da lista." \
       --linha "Pedido para BA: ainda não entregamos." \
       --linha "Pedido para MG: entregamos." \
       --linha "Pedido de R$ 250: frete grátis." \
       --linha "Pedido de R$ 80: frete de R$ 20." ;;
  3) titulo="Repetição: for, somar e contar"; seguinte="trilha/04_funcoes/README.md"
     conferir_programa meu/e3.py --falta "$(falta 3 1)" --usa for \
       --linha "Pedido 1: R$ 120" \
       --linha "Pedido 2: R$ 45" \
       --linha "Pedido 3: R$ 300" \
       --linha "Pedido 4: R$ 80" \
       --linha "Pedido 5: R$ 210" \
       --linha "Pedido 6: R$ 60" \
       --linha "Total: R$ 815" \
       --linha "Pedidos de R$ 100 ou mais: 3" \
       --linha "Maior pedido: R$ 300" \
       --troca "valores=[99, 100, 15, 250]" --hash 679db5675dc5cfea ;;
  4) titulo="Funções: def, parâmetros e return"; seguinte="trilha/05_relatorio_por_estado/README.md"
     conferir_programa meu/e4.py --falta "$(falta 4 1)" --usa def:frete --usa def:total \
       --linha "SP, pedido de R$ 120: frete R$ 10, total R$ 130" \
       --linha "MG, pedido de R$ 250: frete R$ 0, total R$ 250" \
       --linha "RJ, pedido de R$ 90: frete R$ 20, total R$ 110" \
       --testa 'frete("SP", 50)' 10 --testa 'frete("MG", 199)' 15 --testa 'frete("RJ", 199.9)' 20 \
       --testa 'frete("MG", 200)' 0 --testa 'frete("RJ", 1000)' 0 \
       --testa 'total("MG", 100)' 115 --testa 'total("SP", 200)' 200 ;;
  5) titulo="O relatório por estado: CSV e dicionários"; seguinte="o README principal: os chamados do dia a dia"
     conferir_programa meu/e5.py --falta "$(falta 5 1)" --usa dicionario \
       --linha "Relatório de pedidos por estado" \
       --linha "MG: 6 pedidos, R$ 629.30" \
       --linha "RJ: 5 pedidos, R$ 424.30" \
       --linha "SP: 9 pedidos, R$ 826.40" \
       --linha "Total: 20 pedidos, R$ 1880.00" \
       --variante dados/pedidos.csv=scripts/conferencia/pedidos.csv --hash 4f8369f52a3bc81a ;;
  *) echo "uso: make conferir e=N   (N é a etapa, de 1 a 5)   ou   make conferir c=j1   (um chamado)"; exit 2 ;;
esac
echo
if [ -n "$FALHAS" ]; then printf "${R}❌ Etapa %s ainda não: %s${F}\n" "$e" "$FALHAS"; exit 1; fi
printf "${V}✅ Etapa %s conferida (%s).${F} Siga para: %s\n" "$e" "$titulo" "$seguinte"

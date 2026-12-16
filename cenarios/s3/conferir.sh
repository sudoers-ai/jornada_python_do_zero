# s3: as vendas em ordem de data (dia/mês/ano), também com datas de outros anos
conferir_programa chamados/s3/vendas_por_dia.py \
  --falta "chamados/s3/vendas_por_dia.py sumiu: abra o chamado de novo com make cenario c=s3" \
  --linha 'Vendas por dia, da mais antiga para a mais nova:' \
  --linha '28/11/2025: R$ 1240' \
  --linha '30/11/2025: R$ 980' \
  --linha '05/12/2025: R$ 1890' \
  --linha '15/12/2025: R$ 3120' \
  --linha '21/12/2025: R$ 2780' \
  --linha '02/01/2026: R$ 2310' \
  --linha '10/01/2026: R$ 1675' \
  --linha 'Período: de 28/11/2025 a 10/01/2026' \
  --variante chamados/s3/vendas_por_dia.csv=cenarios/s3/outros_dados/vendas_por_dia.csv --hash f4b6b6161999e7f2

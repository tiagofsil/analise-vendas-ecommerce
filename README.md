# Análise de vendas de e-commerce

Análise exploratória de uma base fictícia de vendas de 2023, feita em Python com Pandas, NumPy e Matplotlib. Projeto pessoal de estudo.

## O que o projeto faz

- Lê a base em CSV e mostra um resumo dos dados
- Remove linhas duplicadas e preenche valores vazios
- Calcula o valor total de cada venda, o faturamento e o ticket médio
- Agrupa o faturamento por categoria e por mês
- Mostra a quantidade de vendas por região e o percentual por forma de pagamento
- Gera os gráficos na pasta graficos

## Resultados

![Faturamento por categoria](graficos/faturamento_por_categoria.png)

![Faturamento mensal](graficos/faturamento_mensal.png)

## Como executar

```bash
pip install pandas numpy matplotlib
python analise_vendas.py
```

## Arquivos

- analise_vendas.py: script principal
- gerar_dataset.py: gera a base fictícia
- vendas_ecommerce.csv: base usada na análise
- graficos: imagens geradas pelo script

# 📊 Análise de Vendas de E-commerce — Projeto de Portfólio

Projeto de Análise de Dados desenvolvido em Python, utilizando **Pandas**,
**NumPy** e **Matplotlib**, com foco em demonstrar conhecimentos de um
Analista de Dados Júnior.

## 🎯 Objetivo

Analisar um conjunto de dados de vendas de um e-commerce fictício,
praticando:

- Leitura e inspeção de dados (`read_csv`, `.info()`, `.head()`)
- Tratamento de dados (valores nulos e duplicados)
- Criação de novas colunas (engenharia de atributos simples)
- Estatísticas descritivas (`.describe()`)
- Agrupamentos (`groupby`), ordenações (`sort_values`) e contagens
  (`value_counts`)
- Filtros com condições booleanas
- Visualização de dados (gráfico de barras, linha, histograma e boxplot)
- Boas práticas de código: funções pequenas, docstrings, comentários,
  tratamento de erros com `try/except` e organização em `main()`

## 🗂️ Estrutura do projeto

```
├── analise_vendas.py         # Script principal (todo o projeto)
├── gerar_dataset.py          # Script usado apenas para gerar os dados fictícios
├── vendas_ecommerce.csv      # Base de dados utilizada na análise
└── graficos/                 # Pasta criada automaticamente com os gráficos gerados
```

## ▶️ Como executar

1. Instale as dependências:
   ```bash
   pip install pandas numpy matplotlib
   ```
2. Execute o script principal:
   ```bash
   python analise_vendas.py
   ```
3. Acompanhe os resultados impressos no terminal e confira os gráficos
   gerados na pasta `graficos/`.

## 📈 Gráficos gerados

- `faturamento_por_categoria.png` — gráfico de barras
- `faturamento_mensal.png` — gráfico de linha
- `distribuicao_avaliacoes.png` — histograma
- `boxplot_valor_venda.png` — boxplot

## 💡 Principais aprendizados demonstrados

- Toda a lógica está organizada em funções pequenas e reutilizáveis, cada
  uma com uma única responsabilidade.
- O código está totalmente comentado, servindo também como material de
  estudo.
- Tratamento de erros na leitura do CSV, evitando que o programa quebre
  de forma inesperada.
- Uso de constantes para evitar valores fixos espalhados pelo código.

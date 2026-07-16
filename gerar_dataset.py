"""
Script auxiliar - usado apenas para GERAR o arquivo vendas_ecommerce.csv
que será utilizado pelo projeto principal (analise_vendas.py).

Este script NÃO faz parte do portfólio. Ele simula um banco de dados
de vendas de um e-commerce, incluindo de forma proposital:
- valores nulos
- linhas duplicadas
- inconsistências (para que o projeto principal possa tratá-las)
"""

import numpy as np
import pandas as pd

np.random.seed(42)

NUM_LINHAS = 1200

categorias = ["Eletrônicos", "Moda", "Casa e Cozinha", "Esporte", "Livros", "Beleza"]
regioes = ["Sudeste", "Sul", "Nordeste", "Centro-Oeste", "Norte"]
formas_pagamento = ["Cartão de Crédito", "Boleto", "Pix", "Cartão de Débito"]

datas = pd.date_range(start="2023-01-01", end="2023-12-31", periods=NUM_LINHAS)

df = pd.DataFrame({
    "id_venda": range(1, NUM_LINHAS + 1),
    "data_venda": np.random.choice(datas, NUM_LINHAS),
    "categoria_produto": np.random.choice(categorias, NUM_LINHAS),
    "regiao_cliente": np.random.choice(regioes, NUM_LINHAS),
    "forma_pagamento": np.random.choice(formas_pagamento, NUM_LINHAS),
    "quantidade": np.random.randint(1, 6, NUM_LINHAS),
    "preco_unitario": np.round(np.random.uniform(15, 900, NUM_LINHAS), 2),
    "avaliacao_cliente": np.random.choice([1, 2, 3, 4, 5, np.nan], NUM_LINHAS,
                                          p=[0.03, 0.05, 0.12, 0.35, 0.35, 0.10]),
})

# Inserindo valores nulos propositalmente em algumas colunas
indices_nulos_regiao = np.random.choice(df.index, size=40, replace=False)
df.loc[indices_nulos_regiao, "regiao_cliente"] = np.nan

indices_nulos_pagamento = np.random.choice(df.index, size=25, replace=False)
df.loc[indices_nulos_pagamento, "forma_pagamento"] = np.nan

# Duplicando algumas linhas de propósito (simulando erro de importação)
linhas_duplicadas = df.sample(30, random_state=1)
df = pd.concat([df, linhas_duplicadas], ignore_index=True)

df.to_csv("vendas_ecommerce.csv", index=False)
print("Arquivo vendas_ecommerce.csv gerado com sucesso!")
print(df.shape)

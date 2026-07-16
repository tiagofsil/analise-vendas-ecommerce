"""
=============================================================================
PROJETO: ANÁLISE DE VENDAS DE UM E-COMMERCE
=============================================================================

Autor: Tiago Fernandes
Nível: Analista de Dados Júnior

Descrição:
    Este projeto realiza uma análise exploratória de dados (EDA) sobre um
    conjunto de vendas de um e-commerce fictício. O objetivo é praticar e
    demonstrar conhecimentos essenciais de um Analista de Dados Júnior,
    como:

    - Leitura e inspeção de dados com Pandas;
    - Limpeza de dados (valores nulos e duplicados);
    - Criação de novas colunas (engenharia de atributos simples);
    - Estatísticas descritivas;
    - Agrupamentos (groupby), ordenações (sort_values) e contagens
      (value_counts);
    - Geração de gráficos com Matplotlib (barras, linha, histograma e
      boxplot);
    - Boas práticas de programação (funções, docstrings, tratamento de
      erros e código organizado).

Como executar:
    1. Certifique-se de que o arquivo "vendas_ecommerce.csv" está na mesma
       pasta deste script.
    2. Instale as bibliotecas necessárias (caso ainda não tenha):
           pip install pandas numpy matplotlib
    3. Execute o script:
           python analise_vendas.py
    4. Os gráficos serão salvos automaticamente na pasta "graficos/".
=============================================================================
"""

# Importação das bibliotecas utilizadas no projeto
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# -----------------------------------------------------------------------
# CONSTANTES DO PROJETO
# -----------------------------------------------------------------------
# Utilizar constantes evita "números/textos mágicos" espalhados pelo código
# e facilita a manutenção caso o nome do arquivo ou da pasta mude.
NOME_ARQUIVO_CSV = "vendas_ecommerce.csv"
PASTA_GRAFICOS = "graficos"


# -----------------------------------------------------------------------
# FUNÇÃO: carregar_dados
# -----------------------------------------------------------------------
def carregar_dados(caminho_arquivo):
    """
    Carrega os dados de vendas a partir de um arquivo CSV.

    Objetivo:
        Ler o arquivo CSV informado e transformá-lo em um DataFrame do
        Pandas, tratando possíveis erros de leitura (arquivo não
        encontrado, arquivo vazio, etc).

    Parâmetros:
        caminho_arquivo (str): Caminho (ou nome) do arquivo CSV a ser lido.

    Retorno:
        pandas.DataFrame: DataFrame com os dados carregados.
        Caso ocorra algum erro, o programa é encerrado de forma controlada.
    """
    try:
        # Tenta ler o arquivo CSV normalmente
        dados = pd.read_csv(caminho_arquivo)
        print(f"Arquivo '{caminho_arquivo}' carregado com sucesso!")
        return dados

    except FileNotFoundError:
        # Erro comum: arquivo não existe no caminho informado
        print(f"ERRO: o arquivo '{caminho_arquivo}' não foi encontrado.")
        print("Verifique se o CSV está na mesma pasta deste script.")
        exit()

    except pd.errors.EmptyDataError:
        # Erro comum: arquivo existe, mas está vazio
        print(f"ERRO: o arquivo '{caminho_arquivo}' está vazio.")
        exit()

    except Exception as erro:
        # Qualquer outro erro inesperado é capturado aqui
        print(f"ERRO inesperado ao carregar o arquivo: {erro}")
        exit()


# -----------------------------------------------------------------------
# FUNÇÃO: exibir_informacoes_dataset
# -----------------------------------------------------------------------
def exibir_informacoes_dataset(dados):
    """
    Exibe informações gerais sobre o DataFrame carregado.

    Objetivo:
        Mostrar ao usuário um resumo inicial dos dados: quantidade de
        linhas e colunas, tipos de dados, primeiras linhas e quantidade
        de valores nulos por coluna. Essa etapa é essencial em qualquer
        análise exploratória, pois ajuda a entender o que estamos lidando.

    Parâmetros:
        dados (pandas.DataFrame): DataFrame com os dados de vendas.

    Retorno:
        None. A função apenas imprime informações no console.
    """
    print("\n" + "=" * 60)
    print("INFORMAÇÕES GERAIS DO DATASET")
    print("=" * 60)

    # Quantidade de linhas e colunas
    linhas, colunas = dados.shape
    print(f"Quantidade de linhas: {linhas}")
    print(f"Quantidade de colunas: {colunas}")

    # Nome das colunas disponíveis
    print(f"\nColunas disponíveis: {list(dados.columns)}")

    # Tipos de dados de cada coluna
    print("\nTipos de dados de cada coluna:")
    print(dados.dtypes)

    # Primeiras 5 linhas do dataset, para termos uma ideia visual dos dados
    print("\nPrimeiras 5 linhas do dataset:")
    print(dados.head())

    # Quantidade de valores nulos em cada coluna
    print("\nQuantidade de valores nulos por coluna:")
    print(dados.isnull().sum())


# -----------------------------------------------------------------------
# FUNÇÃO: remover_duplicados
# -----------------------------------------------------------------------
def remover_duplicados(dados):
    """
    Remove linhas duplicadas do DataFrame.

    Objetivo:
        Identificar e remover registros duplicados, que podem ocorrer por
        erros de importação ou duplicidade de lançamento de vendas.

    Parâmetros:
        dados (pandas.DataFrame): DataFrame original, possivelmente com
        linhas duplicadas.

    Retorno:
        pandas.DataFrame: DataFrame sem linhas duplicadas.
    """
    quantidade_antes = dados.shape[0]

    # drop_duplicates() remove linhas totalmente iguais em todas as colunas
    dados_sem_duplicados = dados.drop_duplicates()

    quantidade_depois = dados_sem_duplicados.shape[0]
    quantidade_removida = quantidade_antes - quantidade_depois

    print(f"\nLinhas duplicadas removidas: {quantidade_removida}")
    print(f"Total de linhas após remoção: {quantidade_depois}")

    return dados_sem_duplicados


# -----------------------------------------------------------------------
# FUNÇÃO: tratar_valores_nulos
# -----------------------------------------------------------------------
def tratar_valores_nulos(dados):
    """
    Trata os valores nulos presentes no DataFrame.

    Objetivo:
        Aplicar estratégias simples e comuns para lidar com dados
        ausentes:
        - Colunas categóricas (texto): preenchidas com "Não informado".
        - Coluna de avaliação do cliente (numérica): preenchida com a
          mediana, pois a mediana é menos sensível a valores extremos
          do que a média.

    Parâmetros:
        dados (pandas.DataFrame): DataFrame com possíveis valores nulos.

    Retorno:
        pandas.DataFrame: DataFrame com os valores nulos tratados.
    """
    # Preenchendo colunas categóricas com "Não informado"
    dados["regiao_cliente"] = dados["regiao_cliente"].fillna("Não informado")
    dados["forma_pagamento"] = dados["forma_pagamento"].fillna("Não informado")

    # Preenchendo a avaliação do cliente com a mediana das avaliações
    mediana_avaliacao = dados["avaliacao_cliente"].median()
    dados["avaliacao_cliente"] = dados["avaliacao_cliente"].fillna(mediana_avaliacao)

    print("\nValores nulos tratados com sucesso!")
    print("Valores nulos restantes por coluna:")
    print(dados.isnull().sum())

    return dados


# -----------------------------------------------------------------------
# FUNÇÃO: criar_colunas
# -----------------------------------------------------------------------
def criar_colunas(dados):
    """
    Cria novas colunas úteis para a análise (engenharia de atributos).

    Objetivo:
        Adicionar colunas derivadas das colunas já existentes:
        - valor_total_venda: quantidade * preço unitário.
        - mes_venda: mês em que a venda ocorreu, extraído da data.
        - faixa_avaliacao: classificação da avaliação em "Baixa",
          "Média" ou "Alta".

    Parâmetros:
        dados (pandas.DataFrame): DataFrame já limpo (sem nulos/duplicados).

    Retorno:
        pandas.DataFrame: DataFrame com as novas colunas adicionadas.
    """
    # Convertendo a coluna de data para o formato datetime do Pandas
    dados["data_venda"] = pd.to_datetime(dados["data_venda"])

    # Criando a coluna de valor total da venda
    dados["valor_total_venda"] = dados["quantidade"] * dados["preco_unitario"]

    # Extraindo o mês da venda a partir da data (útil para análises por período)
    dados["mes_venda"] = dados["data_venda"].dt.month

    # Função auxiliar interna para classificar a avaliação do cliente
    def classificar_avaliacao(nota):
        """Classifica a nota do cliente em uma faixa de avaliação."""
        if nota <= 2:
            return "Baixa"
        elif nota <= 4:
            return "Média"
        else:
            return "Alta"

    # apply() percorre cada valor da coluna e aplica a função de classificação
    dados["faixa_avaliacao"] = dados["avaliacao_cliente"].apply(classificar_avaliacao)

    print("\nNovas colunas criadas: 'valor_total_venda', 'mes_venda' e 'faixa_avaliacao'")

    return dados


# -----------------------------------------------------------------------
# FUNÇÃO: calcular_estatisticas_descritivas
# -----------------------------------------------------------------------
def calcular_estatisticas_descritivas(dados):
    """
    Calcula estatísticas descritivas gerais do dataset.

    Objetivo:
        Utilizar o método describe() do Pandas para obter métricas como
        média, desvio padrão, valores mínimo e máximo das colunas
        numéricas, além de métricas específicas de faturamento.

    Parâmetros:
        dados (pandas.DataFrame): DataFrame já tratado e com novas colunas.

    Retorno:
        None. A função apenas imprime as estatísticas no console.
    """
    print("\n" + "=" * 60)
    print("ESTATÍSTICAS DESCRITIVAS")
    print("=" * 60)

    # describe() gera automaticamente contagem, média, desvio padrão,
    # mínimo, máximo e os quartis das colunas numéricas
    print(dados[["quantidade", "preco_unitario", "valor_total_venda",
                 "avaliacao_cliente"]].describe())

    # Métricas adicionais de negócio
    faturamento_total = dados["valor_total_venda"].sum()
    ticket_medio = dados["valor_total_venda"].mean()

    print(f"\nFaturamento total: R$ {faturamento_total:,.2f}")
    print(f"Ticket médio por venda: R$ {ticket_medio:,.2f}")


# -----------------------------------------------------------------------
# FUNÇÃO: analisar_vendas_por_categoria
# -----------------------------------------------------------------------
def analisar_vendas_por_categoria(dados):
    """
    Analisa o faturamento total por categoria de produto.

    Objetivo:
        Agrupar os dados por categoria de produto (groupby) e somar o
        valor total de vendas, depois ordenar do maior para o menor
        faturamento (sort_values).

    Parâmetros:
        dados (pandas.DataFrame): DataFrame já tratado.

    Retorno:
        pandas.Series: Faturamento total por categoria, ordenado de forma
        decrescente.
    """
    # groupby agrupa os dados pela coluna "categoria_produto"
    # sum() soma o valor_total_venda de cada grupo
    faturamento_por_categoria = dados.groupby("categoria_produto")["valor_total_venda"].sum()

    # sort_values ordena o resultado, do maior faturamento para o menor
    faturamento_por_categoria = faturamento_por_categoria.sort_values(ascending=False)

    print("\n" + "=" * 60)
    print("FATURAMENTO TOTAL POR CATEGORIA DE PRODUTO")
    print("=" * 60)
    print(faturamento_por_categoria)

    return faturamento_por_categoria


# -----------------------------------------------------------------------
# FUNÇÃO: analisar_vendas_por_regiao
# -----------------------------------------------------------------------
def analisar_vendas_por_regiao(dados):
    """
    Analisa a quantidade de vendas por região do cliente.

    Objetivo:
        Utilizar value_counts() para contar quantas vendas ocorreram em
        cada região, o que ajuda a identificar quais regiões possuem
        maior volume de pedidos.

    Parâmetros:
        dados (pandas.DataFrame): DataFrame já tratado.

    Retorno:
        pandas.Series: Quantidade de vendas por região.
    """
    # value_counts() conta quantas vezes cada valor aparece na coluna
    vendas_por_regiao = dados["regiao_cliente"].value_counts()

    print("\n" + "=" * 60)
    print("QUANTIDADE DE VENDAS POR REGIÃO")
    print("=" * 60)
    print(vendas_por_regiao)

    return vendas_por_regiao


# -----------------------------------------------------------------------
# FUNÇÃO: analisar_forma_pagamento
# -----------------------------------------------------------------------
def analisar_forma_pagamento(dados):
    """
    Analisa quais formas de pagamento são mais utilizadas pelos clientes.

    Objetivo:
        Contar a frequência de cada forma de pagamento utilizando
        value_counts() e calcular o percentual de cada uma sobre o total.

    Parâmetros:
        dados (pandas.DataFrame): DataFrame já tratado.

    Retorno:
        pandas.Series: Percentual de utilização de cada forma de pagamento.
    """
    # normalize=True faz o value_counts() retornar percentuais em vez de
    # valores absolutos
    percentual_pagamento = dados["forma_pagamento"].value_counts(normalize=True) * 100

    print("\n" + "=" * 60)
    print("PERCENTUAL DE VENDAS POR FORMA DE PAGAMENTO")
    print("=" * 60)
    print(percentual_pagamento.round(2))

    return percentual_pagamento


# -----------------------------------------------------------------------
# FUNÇÃO: filtrar_vendas_de_alto_valor
# -----------------------------------------------------------------------
def filtrar_vendas_de_alto_valor(dados, valor_minimo=500):
    """
    Filtra as vendas cujo valor total é maior ou igual a um valor mínimo.

    Objetivo:
        Demonstrar o uso de filtros booleanos no Pandas, retornando apenas
        as vendas consideradas de "alto valor" para a empresa.

    Parâmetros:
        dados (pandas.DataFrame): DataFrame já tratado.
        valor_minimo (float): Valor mínimo da venda para ser considerada de
        alto valor. Valor padrão: 500.

    Retorno:
        pandas.DataFrame: Subconjunto do DataFrame apenas com vendas de
        alto valor, ordenado do maior para o menor valor.
    """
    # Filtro booleano: mantém apenas as linhas em que a condição é True
    vendas_alto_valor = dados[dados["valor_total_venda"] >= valor_minimo]

    # Ordenando as vendas filtradas da maior para a menor
    vendas_alto_valor = vendas_alto_valor.sort_values(by="valor_total_venda", ascending=False)

    print(f"\nQuantidade de vendas com valor total >= R$ {valor_minimo}: "
          f"{vendas_alto_valor.shape[0]}")

    return vendas_alto_valor


# -----------------------------------------------------------------------
# FUNÇÃO: criar_pasta_graficos
# -----------------------------------------------------------------------
def criar_pasta_graficos(nome_pasta):
    """
    Cria a pasta onde os gráficos serão salvos, caso ela não exista.

    Objetivo:
        Organizar o projeto, mantendo todos os gráficos gerados dentro de
        uma pasta específica, em vez de espalhados na raiz do projeto.

    Parâmetros:
        nome_pasta (str): Nome da pasta a ser criada.

    Retorno:
        None.
    """
    # os.path.exists verifica se a pasta já existe antes de tentar criá-la
    if not os.path.exists(nome_pasta):
        os.makedirs(nome_pasta)
        print(f"\nPasta '{nome_pasta}' criada para armazenar os gráficos.")


# -----------------------------------------------------------------------
# FUNÇÃO: gerar_grafico_barras_categoria
# -----------------------------------------------------------------------
def gerar_grafico_barras_categoria(faturamento_por_categoria):
    """
    Gera um gráfico de barras com o faturamento por categoria de produto.

    Objetivo:
        Visualizar de forma simples quais categorias geram mais
        faturamento para o e-commerce.

    Parâmetros:
        faturamento_por_categoria (pandas.Series): Faturamento total,
        agrupado por categoria de produto.

    Retorno:
        None. O gráfico é salvo como imagem na pasta de gráficos.
    """
    plt.figure(figsize=(10, 6))

    # plot de barras a partir dos dados já agrupados e ordenados
    faturamento_por_categoria.plot(kind="bar", color="steelblue")

    plt.title("Faturamento Total por Categoria de Produto")
    plt.xlabel("Categoria")
    plt.ylabel("Faturamento (R$)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    caminho_grafico = os.path.join(PASTA_GRAFICOS, "faturamento_por_categoria.png")
    plt.savefig(caminho_grafico)
    plt.close()  # fecha a figura para liberar memória

    print(f"Gráfico salvo em: {caminho_grafico}")


# -----------------------------------------------------------------------
# FUNÇÃO: gerar_grafico_linha_vendas_mensais
# -----------------------------------------------------------------------
def gerar_grafico_linha_vendas_mensais(dados):
    """
    Gera um gráfico de linha com o faturamento total por mês.

    Objetivo:
        Visualizar a evolução do faturamento ao longo dos meses do ano,
        permitindo identificar tendências de crescimento ou queda.

    Parâmetros:
        dados (pandas.DataFrame): DataFrame já tratado, contendo a coluna
        "mes_venda".

    Retorno:
        None. O gráfico é salvo como imagem na pasta de gráficos.
    """
    # Agrupando o faturamento total por mês
    faturamento_mensal = dados.groupby("mes_venda")["valor_total_venda"].sum()

    plt.figure(figsize=(10, 6))
    faturamento_mensal.plot(kind="line", marker="o", color="darkorange")

    plt.title("Evolução do Faturamento Mensal")
    plt.xlabel("Mês")
    plt.ylabel("Faturamento (R$)")
    plt.xticks(range(1, 13))
    plt.grid(True)
    plt.tight_layout()

    caminho_grafico = os.path.join(PASTA_GRAFICOS, "faturamento_mensal.png")
    plt.savefig(caminho_grafico)
    plt.close()

    print(f"Gráfico salvo em: {caminho_grafico}")


# -----------------------------------------------------------------------
# FUNÇÃO: gerar_histograma_avaliacoes
# -----------------------------------------------------------------------
def gerar_histograma_avaliacoes(dados):
    """
    Gera um histograma com a distribuição das avaliações dos clientes.

    Objetivo:
        Visualizar como as notas de avaliação (1 a 5) estão distribuídas
        entre os clientes.

    Parâmetros:
        dados (pandas.DataFrame): DataFrame já tratado, contendo a coluna
        "avaliacao_cliente".

    Retorno:
        None. O gráfico é salvo como imagem na pasta de gráficos.
    """
    plt.figure(figsize=(10, 6))

    # bins define a quantidade de "faixas" do histograma
    plt.hist(dados["avaliacao_cliente"], bins=5, color="mediumseagreen",
             edgecolor="black")

    plt.title("Distribuição das Avaliações dos Clientes")
    plt.xlabel("Avaliação (1 a 5)")
    plt.ylabel("Quantidade de Vendas")
    plt.tight_layout()

    caminho_grafico = os.path.join(PASTA_GRAFICOS, "distribuicao_avaliacoes.png")
    plt.savefig(caminho_grafico)
    plt.close()

    print(f"Gráfico salvo em: {caminho_grafico}")


# -----------------------------------------------------------------------
# FUNÇÃO: gerar_boxplot_valor_venda
# -----------------------------------------------------------------------
def gerar_boxplot_valor_venda(dados):
    """
    Gera um boxplot do valor total das vendas por categoria de produto.

    Objetivo:
        Visualizar a dispersão e possíveis valores discrepantes (outliers)
        do valor das vendas em cada categoria de produto.

    Parâmetros:
        dados (pandas.DataFrame): DataFrame já tratado.

    Retorno:
        None. O gráfico é salvo como imagem na pasta de gráficos.
    """
    plt.figure(figsize=(10, 6))

    # Criando uma lista de valores de venda para cada categoria de produto
    categorias = dados["categoria_produto"].unique()
    dados_por_categoria = [
        dados[dados["categoria_produto"] == categoria]["valor_total_venda"]
        for categoria in categorias
    ]

    plt.boxplot(dados_por_categoria, tick_labels=categorias)

    plt.title("Distribuição do Valor de Venda por Categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Valor Total da Venda (R$)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    caminho_grafico = os.path.join(PASTA_GRAFICOS, "boxplot_valor_venda.png")
    plt.savefig(caminho_grafico)
    plt.close()

    print(f"Gráfico salvo em: {caminho_grafico}")


# -----------------------------------------------------------------------
# FUNÇÃO: exibir_conclusoes
# -----------------------------------------------------------------------
def exibir_conclusoes(faturamento_por_categoria, vendas_por_regiao):
    """
    Exibe as principais conclusões obtidas com a análise dos dados.

    Objetivo:
        Resumir, em linguagem simples, os principais insights encontrados
        durante a análise, como a categoria mais vendida e a região com
        mais vendas.

    Parâmetros:
        faturamento_por_categoria (pandas.Series): Faturamento por
        categoria, já ordenado.
        vendas_por_regiao (pandas.Series): Quantidade de vendas por
        região, já ordenado.

    Retorno:
        None. A função apenas imprime as conclusões no console.
    """
    # idxmax() retorna o índice (nome) do maior valor da série
    categoria_mais_lucrativa = faturamento_por_categoria.idxmax()
    regiao_com_mais_vendas = vendas_por_regiao.idxmax()

    print("\n" + "=" * 60)
    print("CONCLUSÕES DA ANÁLISE")
    print("=" * 60)
    print(f"- A categoria de produto mais lucrativa foi: {categoria_mais_lucrativa}")
    print(f"- A região com maior número de vendas foi: {regiao_com_mais_vendas}")
    print("- Os gráficos gerados estão disponíveis na pasta 'graficos/'.")
    print("- Este projeto demonstra o uso de leitura de dados, limpeza,")
    print("  criação de colunas, agrupamentos, filtros e visualizações.")


# -----------------------------------------------------------------------
# FUNÇÃO PRINCIPAL: main
# -----------------------------------------------------------------------
def main():
    """
    Função principal do projeto.

    Objetivo:
        Orquestrar a execução de todas as etapas da análise de dados, na
        ordem correta: carregar dados, exibir informações, limpar dados,
        criar colunas, calcular estatísticas, realizar análises
        específicas e, por fim, gerar os gráficos e as conclusões.

    Parâmetros:
        Nenhum.

    Retorno:
        None.
    """
    print("INICIANDO PROJETO DE ANÁLISE DE VENDAS DE E-COMMERCE")

    # Etapa 1: Carregar os dados do arquivo CSV
    dados_vendas = carregar_dados(NOME_ARQUIVO_CSV)

    # Etapa 2: Exibir informações iniciais sobre o dataset
    exibir_informacoes_dataset(dados_vendas)

    # Etapa 3: Remover linhas duplicadas
    dados_vendas = remover_duplicados(dados_vendas)

    # Etapa 4: Tratar valores nulos
    dados_vendas = tratar_valores_nulos(dados_vendas)

    # Etapa 5: Criar novas colunas úteis para a análise
    dados_vendas = criar_colunas(dados_vendas)

    # Etapa 6: Calcular estatísticas descritivas gerais
    calcular_estatisticas_descritivas(dados_vendas)

    # Etapa 7: Analisar faturamento por categoria de produto
    faturamento_por_categoria = analisar_vendas_por_categoria(dados_vendas)

    # Etapa 8: Analisar quantidade de vendas por região
    vendas_por_regiao = analisar_vendas_por_regiao(dados_vendas)

    # Etapa 9: Analisar formas de pagamento utilizadas
    analisar_forma_pagamento(dados_vendas)

    # Etapa 10: Filtrar vendas de alto valor (exemplo de uso de filtros)
    vendas_alto_valor = filtrar_vendas_de_alto_valor(dados_vendas, valor_minimo=500)
    print("\nExemplo das 5 vendas de maior valor:")
    print(vendas_alto_valor[["id_venda", "categoria_produto", "valor_total_venda"]].head())

    # Etapa 11: Criar a pasta onde os gráficos serão salvos
    criar_pasta_graficos(PASTA_GRAFICOS)

    # Etapa 12: Gerar os gráficos da análise
    gerar_grafico_barras_categoria(faturamento_por_categoria)
    gerar_grafico_linha_vendas_mensais(dados_vendas)
    gerar_histograma_avaliacoes(dados_vendas)
    gerar_boxplot_valor_venda(dados_vendas)

    # Etapa 13: Exibir as conclusões finais da análise
    exibir_conclusoes(faturamento_por_categoria, vendas_por_regiao)

    print("\nPROJETO FINALIZADO COM SUCESSO!")


# Ponto de entrada do programa: o código dentro do main() só é executado
# quando este arquivo é rodado diretamente (e não quando é importado por
# outro script)
if __name__ == "__main__":
    main()

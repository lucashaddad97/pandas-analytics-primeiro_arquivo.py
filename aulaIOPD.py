import pandas
import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)
url = 'https://raw.githubusercontent.com/alura-cursos/Pandas/main/superstore_data.csv'
url_2 = 'https://raw.githubusercontent.com/alura-cursos/Pandas/refs/heads/main/superstore_data_ponto_virgula.csv'
dados_primeira_linha = pd.read_csv(url,nrows=5)

dados_mercado = pd.read_csv(url)
dados_sem_virgula = pd.read_csv(url_2, sep=';')
dados_selecao = pd.read_csv(url_2,sep=';', usecols=["Id","Year_Birth", "Income"])
dados_selecao.to_csv("clientes_mercado.csv", index=False)
clientes_mercado = pd.read_csv("clientes_mercado.csv")
# print(clientes_mercado)




#print(dados_mercado)

#print(dados_mercado, 5)
# print(dados_sem_virgula.head(5))
#print(dados_primeira_linha)
# print(dados_selecao)


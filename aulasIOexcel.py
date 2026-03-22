import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)

url = 'https://github.com/alura-cursos/Pandas/blob/main/emissoes_CO2.xlsx?raw=True'
dados_co2 = pd.read_excel(url)
# print(dados_co2)



percapita = pd.read_excel(url, sheet_name="emissoes_percapita" )
# print(percapita)
# print(percapita.head(5))
fontes = pd.read_excel(url, sheet_name="fontes")
# print(fontes.head(5))

# intervalor = pd.read_excel(url, sheet_name="emissoes_C02",usecols="A:D")
# print(intervalor.head(5))

# intervalor_2 = pd.read_excel(url, sheet_name="emissoes_C02",usecols="A:D",nrows=10)
# print(intervalor_2.head(5))

percapita.to_excel("co2_percapita.xlsx",index=False)
dados_percapita = pd.read_excel("co2_percapita.xlsx")
print(dados_percapita)
import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)


# dados_paciente = pd.read_json("pacientes.json")
# print(dados_paciente)

daodos_paciente2 = pd.read_json("pacientes_2.json")
# print(daodos_paciente2)

df_noramlizado = pd.json_normalize(daodos_paciente2["Pacientes"])
# print(df_noramlizado)
df_noramlizado.to_json("historico_pacientes_normalizado.json")

pd.read_json("historico_pacientes_normalizado.json")
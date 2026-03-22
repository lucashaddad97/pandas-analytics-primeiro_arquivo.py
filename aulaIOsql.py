import sqlalchemy
from sqlalchemy import create_engine, MetaData, Table, inspect, text

import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)

# banco em memória
engine = create_engine('sqlite:///:memory:')

url = "https://raw.githubusercontent.com/alura-cursos/Pandas/refs/heads/main/clientes_banco.csv"
dados = pd.read_csv(url)
# print(dados.head())

dados.to_sql('clientes', con=engine, if_exists='replace', index=False)
inspector = inspect(engine)
# print(inspector)

# print(inspector.get_table_names())

query = "SELECT * FROM clientes where Categoria_de_renda = 'Empregado'"
empregados = pd.read_sql_query(query, con=engine)
empregados.to_sql('empregado', con=engine, if_exists='replace', index=False)
pd.read_sql_query("SELECT * FROM empregado", con=engine)
pd.read_sql_query("SELECT ID_Cliente, Grau_escolaridade,Rendimento_anual FROM empregado", con=engine)
empregados001 = pd.read_sql_query("SELECT ID_Cliente, Grau_escolaridade,Rendimento_anual FROM empregado", con=engine)
# print(empregados001)

# print(empregados)

query1 =pd.read_sql_query("SELECT * FROM clientes", con=engine)
# print(query1)


with engine.connect() as conn:
    conn.execute(text("DELETE FROM clientes WHERE ID_Cliente = 5008804"))
    conn.commit()

# esse é o comando para olhar
query2 = pd.read_sql_query("SELECT * FROM clientes", con=engine)
# print(query2)



# esse é o comnado para alterar
with engine.connect() as conn:
    conn.execute(text("UPDATE Clientes SET Grau_escolaridade = 'Ensino Superior' WHERE ID_Cliente = 5008808 "))
    conn.commit()

query3 = pd.read_sql_query("SELECT * FROM clientes", con=engine)
print(query3)







# print("Banco criado com sucesso!")

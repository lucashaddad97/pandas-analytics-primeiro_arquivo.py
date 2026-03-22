import sqlalchemy
from sqlalchemy import create_engine, MetaData, Table, inspect, text

import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)

# banco em memória
engine = create_engine('sqlite:///:memory:')

url = "https://raw.githubusercontent.com/alura-cursos/Pandas/refs/heads/main/clientes_banco.csv"
dados = pd.read_csv(url)
dados.to_sql('clientes', con=engine, if_exists='replace', index=False)
inspector = inspect(engine)


#ATUALIZAÇAO DO RENDIMENTO ANUAL DO CLIENTE ID 6840104
with engine.connect() as conn:
    conn.execute(text("UPDATE clientes SET Rendimento_anual = 300000 WHERE ID_Cliente = 6840104 "))
    conn.commit()

query1 = pd.read_sql_query("SELECT * FROM clientes WHERE ID_Cliente = 6840104", con=engine)
# print(query1)


# DELETE DO CLIENTE ID 5008809
with engine.connect() as conn:
    conn.execute(text("DELETE FROM clientes WHERE ID_Cliente = 5008809 "))
    conn.commit()
#
# print(pd.read_sql_query("SELECT * FROM clientes WHERE ID_Cliente = 5008809 ", con=engine))

#INSERIR

with engine.connect() as conn:
    conn.execute(text("""
            INSERT INTO clientes (
                ID_Cliente,
                Idade,
                Grau_escolaridade,
                Estado_civil,
                Tamanho_familia,
                Categoria_de_renda,
                Ocupacao,
                Anos_empregado,
                Rendimento_anual,
                Tem_carro,
                Moradia
            ) VALUES (
                6850985,
                33,
                'Doutorado',
                'Solteiro',
                1,
                'Empregado',
                'TI',
                2,
                290000,
                0,
                'Casa/apartamento próprio'
            )
        """))
    conn.commit()
print(pd.read_sql_query("SELECT * FROM clientes WHERE ID_Cliente = 6850985 ", con=engine))


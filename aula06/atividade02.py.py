# pip install sqlalchemy pymysql
from sqlalchemy import create_engine
from dotenv import load_dotenv #necessário para trabalhar com .env
import pandas as pd 
import os 

load_dotenv()

host = os.getenv('DB_HOST')
user = os.getenv('DB_USER')
password = os.getenv('DB_PASSWORD')
database = os.getenv('DB_DATABASE')

'''
host = 'localhost'
user = 'root'
password = ''
database = 'bd_pedidos'
'''
engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

# conectando no banco
try:
    df_clientes = pd.read_sql('tb_clientes', engine)
    df_itens = pd.read_sql('tb_itens', engine)
    df_pedidos = pd.read_sql('tb_pedidos', engine)
    df_produtos = pd.read_sql('tb_produtos', engine)

    #print(df_clientes.head())  # teste a conexão
    #print(df_itens.head()) 
    #print(df_pedidos.head()) 
    #print(df_produtos.head()) 
except Exception as e:
    print(f'Falha na conexão {e}')

# Juntando os dataframes
try:
    df_merge1 = pd.merge(df_pedidos, df_clientes, on='codigo_cliente')
    #print(df_merge1)
    df_merge2 = pd.merge(df_merge1, df_itens , on='codigo_pedido')
    #print(df_merge2)
    df_final = pd.merge(df_merge2, df_produtos , on='codigo_produto')
    #print(df_final)
    
    """
    filtro = (
        (df_final['cidade'] == 'Sao Paulo')
    )
    """
    filtro = df_final['cidade'].isin(['Sao Paulo', 'Curitiba'])
    df_filtrado = df_final[filtro]

    df_cidade = df_final[filtro]
    #print(df_cidade)
    print(
        df_cidade[[
            'nome', 'sobrenome',
            'cidade', 'codigo_pedido', 'data_pedido', 'produto',
            'valor'
        ]]
    ) 

except Exception as e:
    print(f'Erro tratamento dos dados {e}')



# ######  ATENÇÃO  #######:
# Quando os nomes das colunas são diferentes é necessário informar o parâmetro "left on" e "right_on", como no exemplo abaixo.
# No exemplo, left on é o nome do campo da primeira tabela e right_on é o nome do campo da segunda.
#
# df_merge = pd.merge(
#     df_clientes,
#     df_pedidos,
#     left_on='codigo_cliente',
#     right_on='cliente_codigo'
# )
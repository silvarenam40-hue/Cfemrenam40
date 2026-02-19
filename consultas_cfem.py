import os
import pandas as pd
from sqlalchemy import create_engine

# Usa variável de ambiente para a string de conexão (boa prática para deploy)
DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://renam_user:n7GfrTdCcnlF2ZSwk9vPyRjZgL10xmYl@dpg-d6blkj95pdvs73b9abt0-a.oregon-postgres.render.com/renam')
engine = create_engine(DATABASE_URL)

# 1. Conferir os dados importados
def conferir_dados():
    return pd.read_sql('SELECT * FROM cfem_arrecadacao LIMIT 10', engine)

# 2. Total arrecadado por ano
def total_arrecadado_por_ano():
    return pd.read_sql('SELECT ano, SUM(valor_recolhido) AS total FROM cfem_arrecadacao GROUP BY ano', engine)

# 3. Arrecadação por município (top 10)
def top_municipios():
    return pd.read_sql('SELECT municipio, SUM(valor_recolhido) AS total FROM cfem_arrecadacao GROUP BY municipio ORDER BY total DESC LIMIT 10', engine)

if __name__ == "__main__":
    print('Primeiras 10 linhas:')
    print(conferir_dados())
    print('\nTotal arrecadado por ano:')
    print(total_arrecadado_por_ano())
    print('\nTop 10 municípios por arrecadação:')
    print(top_municipios())

import pandas as pd
from sqlalchemy import create_engine
from cfem_model import Base, CFEMArrecadacao

# Configure sua string de conexão PostgreSQL
# Exemplo: 'postgresql://usuario:senha@endereco:porta/nome_do_banco'
DATABASE_URL = 'postgresql://renam_user:n7GfrTdCcnlF2ZSwk9vPyRjZgL10xmYl@dpg-d6blkj95pdvs73b9abt0-a.oregon-postgres.render.com/renam'

engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)

# Carregar o CSV
csv_path = 'CFEM_Arrecadacao_2021_2026.csv'
df = pd.read_csv(csv_path, encoding='latin1', sep=';')

# Ajustar nomes das colunas para o modelo
col_map = {
    'Ano': 'ano',
    'Mês': 'mes',
    'Processo': 'processo',
    'AnoDoProcesso': 'ano_do_processo',
    'Tipo_PF_PJ': 'tipo_pf_pj',
    'CPF_CNPJ': 'cpf_cnpj',
    'Substância': 'substancia',
    'UF': 'uf',
    'CodigoMunicipio': 'codigo_municipio',
    'Município': 'municipio',
    'QuantidadeComercializada': 'quantidade_comercializada',
    'UnidadeDeMedida': 'unidade_de_medida',
    'ValorRecolhido': 'valor_recolhido',
    'DataCriacao': 'data_criacao'
}
df = df.rename(columns=col_map)

# Converter data_criacao para datetime
if 'data_criacao' in df.columns:
    df['data_criacao'] = pd.to_datetime(df['data_criacao'], errors='coerce', dayfirst=True, format='%d/%m/%Y %H:%M')

# Importar para o banco
with engine.connect() as conn:
    df.to_sql('cfem_arrecadacao', conn, if_exists='append', index=False)

print('Importação concluída!')

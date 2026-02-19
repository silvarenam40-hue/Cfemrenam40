from sqlalchemy import create_engine, Column, Integer, String, Float, TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class CFEMArrecadacao(Base):
    __tablename__ = 'cfem_arrecadacao'
    id = Column(Integer, primary_key=True)
    ano = Column(Integer)
    mes = Column(Integer)
    processo = Column(String(20))
    ano_do_processo = Column(Integer)
    tipo_pf_pj = Column(String(2))
    cpf_cnpj = Column(String(20))
    substancia = Column(String(50))
    uf = Column(String(2))
    codigo_municipio = Column(String(10))
    municipio = Column(String(50))
    quantidade_comercializada = Column(Float)
    unidade_de_medida = Column(String(5))
    valor_recolhido = Column(Float)
    data_criacao = Column(TIMESTAMP)

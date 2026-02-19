-- Script SQL para criação da tabela no PostgreSQL
CREATE TABLE cfem_arrecadacao (
    id SERIAL PRIMARY KEY,
    ano INTEGER,
    mes INTEGER,
    processo VARCHAR(20),
    ano_do_processo INTEGER,
    tipo_pf_pj VARCHAR(2),
    cpf_cnpj VARCHAR(20),
    substancia VARCHAR(50),
    uf VARCHAR(2),
    codigo_municipio VARCHAR(10),
    municipio VARCHAR(50),
    quantidade_comercializada FLOAT,
    unidade_de_medida VARCHAR(5),
    valor_recolhido FLOAT,
    data_criacao TIMESTAMP
);
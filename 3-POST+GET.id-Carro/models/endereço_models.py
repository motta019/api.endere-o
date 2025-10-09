# Importa o objeto db de 'db', que fornece as funcionalidades do SQLAlchemy para interagir com o banco de dados
from db import db  

# Define a classe Endereco que representa a tabela 'enderecos' no banco de dados
class Endereco(db.Model):  
    # Define o nome da tabela no banco de dados
    __tablename__ = 'enderecos'  

    # Define as colunas da tabela 'enderecos'
    id = db.Column(db.Integer, primary_key=True)  # Coluna para o ID do endereço, chave primária
    logradouro = db.Column(db.String(120), nullable=False)  # Coluna para o logradouro, não pode ser nulo
    bairro = db.Column(db.String(80), nullable=False)  # Coluna para o bairro, não pode ser nulo
    cidade = db.Column(db.String(80), nullable=False)  # Coluna para a cidade, não pode ser nulo
    estado = db.Column(db.String(2), nullable=False)  # Coluna para o estado (sigla), não pode ser nulo
    cep = db.Column(db.String(9), nullable=False)  # Coluna para o CEP, não pode ser nulo

    # Método para retornar os dados do endereço como um dicionário
    def json(self):  
        return {
            'id': self.id,  # ID do endereço
            'logradouro': self.logradouro,  # Logradouro do endereço
            'bairro': self.bairro,  # Bairro do endereço
            'cidade': self.cidade,  # Cidade do endereço
            'estado': self.estado,  # Estado do endereço
            'cep': self.cep  # CEP do endereço
        }

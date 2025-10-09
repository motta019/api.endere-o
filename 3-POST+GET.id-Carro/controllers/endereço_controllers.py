from models.endereco_models import Endereco  # Importa o modelo Endereco
from db import db  # Importa a conexão com o banco de dados
import json
from flask import make_response, request

# Função para obter todos os endereços
def get_enderecos():
    enderecos = Endereco.query.all()  # Busca todos os endereços no banco de dados
    response = make_response(
        json.dumps({
            'mensagem': 'Lista de endereços.',
            'dados': [endereco.json() for endereco in enderecos]  # Converte os objetos de endereço para JSON
        }, ensure_ascii=False, sort_keys=False)  # Mantém caracteres especiais corretamente formatados
    )
    response.headers['Content-Type'] = 'application/json'  # Define o tipo de conteúdo como JSON
    return response

# Função para obter um endereço específico por ID
def get_endereco_by_id(endereco_id):
    endereco = Endereco.query.get(endereco_id)  # Busca o endereço pelo ID

    if endereco:  # Verifica se o endereço foi encontrado
        response = make_response(
            json.dumps({
                'mensagem': 'Endereço encontrado.',
                'dados': endereco.json()  # Converte os dados do endereço para formato JSON
            }, ensure_ascii=False, sort_keys=False)
        )
        response.headers['Content-Type'] = 'application/json'  # Garante que o tipo da resposta seja JSON
        return response
    else:
        # Se o endereço não for encontrado, retorna erro com código 404
        response = make_response(
            json.dumps({'mensagem': 'Endereço não encontrado.', 'dados': {}}, ensure_ascii=False),
            404  # Código HTTP 404 para "Não encontrado"
        )
        response.headers['Content-Type'] = 'application/json'  # Define que a resposta é em JSON
        return response

# Função para criar um novo endereço
def create_endereco(endereco_data):
    # Valida se todos os campos obrigatórios foram fornecidos
    if not all(key in endereco_data for key in ['logradouro', 'bairro', 'cidade', 'estado', 'cep']):
        response = make_response(
            json.dumps({'mensagem': 'Dados inválidos. Logradouro, bairro, cidade, estado e CEP são obrigatórios.'}, ensure_ascii=False),
            400  # Código HTTP 400 para requisição inválida
        )
        response.headers['Content-Type'] = 'application/json'  # Garante que a resposta seja em JSON
        return response
    
    # Se os dados forem válidos, cria o novo endereço
    novo_endereco = Endereco(
        logradouro=endereco_data['logradouro'],
        bairro=endereco_data['bairro'],
        cidade=endereco_data['cidade'],
        estado=endereco_data['estado'],
        cep=endereco_data['cep']
    )
    
    db.session.add(novo_endereco)  # Adiciona o novo endereço ao banco de dados
    db.session.commit()  # Confirma a transação no banco

    # Resposta de sucesso com os dados do novo endereço
    response = make_response(
        json.dumps({
            'mensagem': 'Endereço cadastrado com sucesso.',
            'endereco': novo_endereco.json()  # Retorna os dados do endereço cadastrado
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'  # Define que a resposta é em JSON
    return response

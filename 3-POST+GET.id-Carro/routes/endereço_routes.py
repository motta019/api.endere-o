from flask import Blueprint, request  
from controllers.endereco_controllers import get_enderecos, create_endereco, get_endereco_by_id 

# Define um Blueprint para as rotas de "Endereço"
endereco_routes = Blueprint('endereco_routes', __name__)  

# Rota para listar todos os endereços (GET)
@endereco_routes.route('/Endereco', methods=['GET'])
def enderecos_get():
    return get_enderecos()

# Rota para buscar um endereço pelo ID (GET)
@endereco_routes.route('/Endereco/<int:endereco_id>', methods=['GET'])
def endereco_get_by_id(endereco_id):
    return get_endereco_by_id(endereco_id)

# Rota para criar um novo endereço (POST)
@endereco_routes.route('/Endereco', methods=['POST'])
def enderecos_post():
    return create_endereco(request.json)

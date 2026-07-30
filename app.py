from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

# Banco simples em arquivo JSON
DB_FILE = 'usuarios.json'

def carregar_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    return []

def salvar_db(dados):
    with open(DB_FILE, 'w') as f:
        json.dump(dados, f)

@app.route('/', methods=['GET'])
def home():
    return jsonify({"api": "Clipador - Usuários", "versao": "1.0.0"})

@app.route('/api/usuarios', methods=['GET'])
def listar():
    return jsonify(carregar_db())

@app.route('/api/usuarios', methods=['POST'])
def cadastrar():
    data = request.json
    usuarios = carregar_db()
    
    # Verifica se email já existe
    for u in usuarios:
        if u['email'] == data.get('email'):
            return jsonify({"erro": "Email já cadastrado"}), 400
    
    usuario = {
        "id": len(usuarios) + 1,
        "nome": data.get('nome'),
        "email": data.get('email'),
        "senha": data.get('senha'),
        "tipo": data.get('tipo', 'profissional'),
        "profissao": data.get('profissao', ''),
        "celular": data.get('celular', ''),
        "criado_em": str(__import__('datetime').datetime.now())
    }
    usuarios.append(usuario)
    salvar_db(usuarios)
    return jsonify(usuario), 201

@app.route('/api/usuarios/<int:id>', methods=['GET'])
def buscar(id):
    usuarios = carregar_db()
    for u in usuarios:
        if u['id'] == id:
            return jsonify(u)
    return jsonify({"erro": "Usuário não encontrado"}), 404

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
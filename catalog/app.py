"""
Microserviço 2: Catálogo de Produtos
Porta: 5001
Rotas:
  GET  /produtos        → lista todos os produtos
  GET  /produtos/<id>   → retorna um produto específico
"""

from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

PRODUTOS = [
    {"id": 1, "nome": "Tênis Runner Pro",      "preco": 299.90, "estoque": 15, "categoria": "Calçados",    "imagem": "👟"},
    {"id": 2, "nome": "Camiseta Urban",         "preco":  89.90, "estoque": 30, "categoria": "Roupas",      "imagem": "👕"},
    {"id": 3, "nome": "Mochila Explorer 30L",   "preco": 189.90, "estoque":  8, "categoria": "Acessórios",  "imagem": "🎒"},
    {"id": 4, "nome": "Óculos Sport UV400",     "preco": 149.90, "estoque": 20, "categoria": "Acessórios",  "imagem": "🕶️"},
    {"id": 5, "nome": "Calça Jogger Flex",      "preco": 129.90, "estoque": 25, "categoria": "Roupas",      "imagem": "👖"},
    {"id": 6, "nome": "Boné Snapback Classic",  "preco":  59.90, "estoque": 40, "categoria": "Acessórios",  "imagem": "🧢"},
]

@app.route("/produtos", methods=["GET"])
def listar_produtos():
    return jsonify({"status": "ok", "servico": "catalogo", "produtos": PRODUTOS})

@app.route("/produtos/<int:produto_id>", methods=["GET"])
def obter_produto(produto_id):
    produto = next((p for p in PRODUTOS if p["id"] == produto_id), None)
    if not produto:
        return jsonify({"status": "erro", "mensagem": "Produto não encontrado"}), 404
    return jsonify({"status": "ok", "servico": "catalogo", "produto": produto})

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "servico": "catalogo", "porta": 5001})

if __name__ == "__main__":
    print("🛍️  Catálogo de Produtos rodando na porta 5001")
    app.run(port=5001, debug=False)

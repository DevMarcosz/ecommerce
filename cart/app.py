"""
Microserviço 3: Carrinho de Compras
Porta: 5002
Rotas:
  GET    /carrinho              → retorna o carrinho atual
  POST   /carrinho/adicionar    → adiciona item ao carrinho
  DELETE /carrinho/remover/<id> → remove item do carrinho
"""

from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Carrinho em memória (simples para fins didáticos)
carrinho = {}

@app.route("/carrinho", methods=["GET"])
def ver_carrinho():
    itens = list(carrinho.values())
    total = sum(i["preco"] * i["quantidade"] for i in itens)
    return jsonify({
        "status": "ok",
        "servico": "carrinho",
        "itens": itens,
        "total": round(total, 2),
        "quantidade_itens": sum(i["quantidade"] for i in itens),
    })

@app.route("/carrinho/adicionar", methods=["POST"])
def adicionar_item():
    dados = request.get_json()
    if not dados or "produto_id" not in dados:
        return jsonify({"status": "erro", "mensagem": "produto_id é obrigatório"}), 400

    pid = dados["produto_id"]
    nome = dados.get("nome", "Produto")
    preco = float(dados.get("preco", 0))
    qtd = int(dados.get("quantidade", 1))
    imagem = dados.get("imagem", "📦")

    if pid in carrinho:
        carrinho[pid]["quantidade"] += qtd
    else:
        carrinho[pid] = {"produto_id": pid, "nome": nome, "preco": preco, "quantidade": qtd, "imagem": imagem}

    return jsonify({"status": "ok", "servico": "carrinho", "mensagem": "Item adicionado", "item": carrinho[pid]})

@app.route("/carrinho/remover/<int:produto_id>", methods=["DELETE"])
def remover_item(produto_id):
    if produto_id not in carrinho:
        return jsonify({"status": "erro", "mensagem": "Item não encontrado no carrinho"}), 404
    removido = carrinho.pop(produto_id)
    return jsonify({"status": "ok", "servico": "carrinho", "mensagem": "Item removido", "item": removido})

@app.route("/carrinho/limpar", methods=["DELETE"])
def limpar_carrinho():
    carrinho.clear()
    return jsonify({"status": "ok", "servico": "carrinho", "mensagem": "Carrinho limpo"})

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "servico": "carrinho", "porta": 5002})

if __name__ == "__main__":
    print("🛒  Carrinho de Compras rodando na porta 5002")
    app.run(port=5002, debug=False)

"""
Microserviço 1: Orquestrador
Porta: 5000
Responsabilidade: coordenar os serviços de Catálogo (5001) e Carrinho (5002).
Rotas:
  GET  /                           → status geral (health de todos os serviços)
  GET  /loja/produtos              → delega ao Catálogo
  GET  /loja/produtos/<id>         → delega ao Catálogo
  GET  /loja/carrinho              → delega ao Carrinho
  POST /loja/carrinho/adicionar    → valida produto no Catálogo, depois adiciona no Carrinho
  DELETE /loja/carrinho/remover/<id> → delega ao Carrinho
  DELETE /loja/carrinho/limpar     → delega ao Carrinho
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

CATALOGO_URL = "http://localhost:5001"
CARRINHO_URL = "http://localhost:5002"

def get(url):
    try:
        r = requests.get(url, timeout=3)
        return r.json(), r.status_code
    except Exception as e:
        return {"status": "erro", "mensagem": f"Serviço indisponível: {e}"}, 503

def post(url, payload):
    try:
        r = requests.post(url, json=payload, timeout=3)
        return r.json(), r.status_code
    except Exception as e:
        return {"status": "erro", "mensagem": f"Serviço indisponível: {e}"}, 503

def delete(url):
    try:
        r = requests.delete(url, timeout=3)
        return r.json(), r.status_code
    except Exception as e:
        return {"status": "erro", "mensagem": f"Serviço indisponível: {e}"}, 503


# ── Health geral ──────────────────────────────────────────────────────────────
@app.route("/", methods=["GET"])
def status():
    catalogo, _ = get(f"{CATALOGO_URL}/health")
    carrinho, _ = get(f"{CARRINHO_URL}/health")
    todos_ok = catalogo.get("status") == "ok" and carrinho.get("status") == "ok"
    return jsonify({
        "status": "ok" if todos_ok else "degradado",
        "servico": "orquestrador",
        "porta": 5000,
        "dependencias": {
            "catalogo": catalogo,
            "carrinho": carrinho,
        }
    })

# ── Catálogo ──────────────────────────────────────────────────────────────────
@app.route("/loja/produtos", methods=["GET"])
def listar_produtos():
    dados, code = get(f"{CATALOGO_URL}/produtos")
    return jsonify(dados), code

@app.route("/loja/produtos/<int:produto_id>", methods=["GET"])
def obter_produto(produto_id):
    dados, code = get(f"{CATALOGO_URL}/produtos/{produto_id}")
    return jsonify(dados), code

# ── Carrinho ──────────────────────────────────────────────────────────────────
@app.route("/loja/carrinho", methods=["GET"])
def ver_carrinho():
    dados, code = get(f"{CARRINHO_URL}/carrinho")
    return jsonify(dados), code

@app.route("/loja/carrinho/adicionar", methods=["POST"])
def adicionar_ao_carrinho():
    """Orquestra: valida produto no Catálogo → adiciona no Carrinho."""
    body = request.get_json() or {}
    produto_id = body.get("produto_id")

    if not produto_id:
        return jsonify({"status": "erro", "mensagem": "produto_id é obrigatório"}), 400

    # 1) Consulta o Catálogo para obter dados reais do produto
    prod_dados, prod_code = get(f"{CATALOGO_URL}/produtos/{produto_id}")
    if prod_code != 200:
        return jsonify({"status": "erro", "mensagem": "Produto não encontrado no catálogo"}), 404

    produto = prod_dados["produto"]
    if produto["estoque"] < 1:
        return jsonify({"status": "erro", "mensagem": "Produto sem estoque"}), 409

    # 2) Manda ao Carrinho com dados enriquecidos
    payload = {
        "produto_id": produto["id"],
        "nome":       produto["nome"],
        "preco":      produto["preco"],
        "imagem":     produto["imagem"],
        "quantidade": int(body.get("quantidade", 1)),
    }
    carr_dados, carr_code = post(f"{CARRINHO_URL}/carrinho/adicionar", payload)
    return jsonify(carr_dados), carr_code

@app.route("/loja/carrinho/remover/<int:produto_id>", methods=["DELETE"])
def remover_do_carrinho(produto_id):
    dados, code = delete(f"{CARRINHO_URL}/carrinho/remover/{produto_id}")
    return jsonify(dados), code

@app.route("/loja/carrinho/limpar", methods=["DELETE"])
def limpar_carrinho():
    dados, code = delete(f"{CARRINHO_URL}/carrinho/limpar")
    return jsonify(dados), code


if __name__ == "__main__":
    print("🎯  Orquestrador rodando na porta 5000")
    app.run(port=5000, debug=False)

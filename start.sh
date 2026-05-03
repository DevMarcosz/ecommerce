#!/bin/bash
# ─────────────────────────────────────────────
#  start.sh  –  Inicia os 3 microserviços
# ─────────────────────────────────────────────

echo "📦 Instalando dependências..."
pip install -r requirements.txt -q

echo ""
echo "🚀 Iniciando microserviços..."

# Catálogo (5001)
python catalog/app.py &
PID_CATALOGO=$!
echo "  ✅ Catálogo     → http://localhost:5001  (PID $PID_CATALOGO)"

# Carrinho (5002)
python cart/app.py &
PID_CARRINHO=$!
echo "  ✅ Carrinho     → http://localhost:5002  (PID $PID_CARRINHO)"

sleep 1

# Orquestrador (5000)
python orchestrator/app.py &
PID_ORCH=$!
echo "  ✅ Orquestrador → http://localhost:5000  (PID $PID_ORCH)"

echo ""
echo "─────────────────────────────────────────────"
echo "  Rotas disponíveis via Orquestrador:"
echo "  GET    /                              → status"
echo "  GET    /loja/produtos                 → listar produtos"
echo "  GET    /loja/produtos/{id}            → detalhe do produto"
echo "  GET    /loja/carrinho                 → ver carrinho"
echo "  POST   /loja/carrinho/adicionar       → adicionar item"
echo "  DELETE /loja/carrinho/remover/{id}    → remover item"
echo "  DELETE /loja/carrinho/limpar          → limpar carrinho"
echo "─────────────────────────────────────────────"
echo "  Pressione Ctrl+C para encerrar todos."
echo ""

# Aguarda qualquer processo terminar
wait

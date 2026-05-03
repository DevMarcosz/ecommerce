# 🛍️ Mini E-commerce com Microserviços

Projeto demonstrativo de arquitetura de microserviços com **Python + Flask**.

## Arquitetura

```
           ┌─────────────────────────────────────┐
           │   Cliente (browser / Postman / curl) │
           └───────────────────┬─────────────────┘
                               │  HTTP :5000
                   ┌───────────▼───────────┐
                   │   ORQUESTRADOR        │  ← Serviço 1
                   │   orchestrator/app.py │
                   └─────┬─────────┬───────┘
                HTTP :5001│         │HTTP :5002
          ┌───────────────▼──┐  ┌───▼──────────────┐
          │  CATÁLOGO        │  │  CARRINHO         │
          │  catalog/app.py  │  │  cart/app.py      │
          │  Serviço 2       │  │  Serviço 3        │
          └──────────────────┘  └───────────────────┘
```

## Serviços

| # | Serviço       | Porta | Arquivo                  |
|---|---------------|-------|--------------------------|
| 1 | Orquestrador  | 5000  | `orchestrator/app.py`    |
| 2 | Catálogo      | 5001  | `catalog/app.py`         |
| 3 | Carrinho      | 5002  | `cart/app.py`            |

## Rotas

### Orquestrador `:5000` (único ponto de entrada)

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Status de todos os serviços |
| GET | `/loja/produtos` | Lista todos os produtos |
| GET | `/loja/produtos/{id}` | Detalhe de um produto |
| GET | `/loja/carrinho` | Ver carrinho |
| POST | `/loja/carrinho/adicionar` | Adicionar item ao carrinho |
| DELETE | `/loja/carrinho/remover/{id}` | Remover item do carrinho |
| DELETE | `/loja/carrinho/limpar` | Limpar carrinho |

### Catálogo `:5001` (interno)
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/produtos` | Lista produtos |
| GET | `/produtos/{id}` | Detalhe do produto |
| GET | `/health` | Health check |

### Carrinho `:5002` (interno)
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/carrinho` | Ver carrinho |
| POST | `/carrinho/adicionar` | Adicionar item |
| DELETE | `/carrinho/remover/{id}` | Remover item |
| DELETE | `/carrinho/limpar` | Limpar carrinho |
| GET | `/health` | Health check |

## Como executar

```bash
# 1. Instale as dependências
pip install -r requirements.txt

# 2. Inicie todos os serviços de uma vez
bash start.sh

# ─── ou inicie cada um manualmente ───

python catalog/app.py       # terminal 1
python cart/app.py          # terminal 2
python orchestrator/app.py  # terminal 3
```

## Exemplos com curl

```bash
# Ver status geral
curl http://localhost:5000/

# Listar produtos
curl http://localhost:5000/loja/produtos

# Ver produto específico
curl http://localhost:5000/loja/produtos/1

# Adicionar ao carrinho
curl -X POST http://localhost:5000/loja/carrinho/adicionar \
  -H "Content-Type: application/json" \
  -d '{"produto_id": 1, "quantidade": 2}'

# Ver carrinho
curl http://localhost:5000/loja/carrinho

# Remover item
curl -X DELETE http://localhost:5000/loja/carrinho/remover/1

# Limpar carrinho
curl -X DELETE http://localhost:5000/loja/carrinho/limpar
```

## Conceitos demonstrados

- **Separação de responsabilidades**: cada serviço cuida de um domínio específico.
- **Orquestração**: o serviço 1 coordena chamadas entre os demais, valida regras de negócio (estoque) antes de delegar.
- **Comunicação via HTTP/REST**: serviços se comunicam por APIs padronizadas.
- **Health checks**: cada serviço expõe `/health` para monitoramento.
- **Independência**: cada serviço pode ser iniciado, parado e escalado de forma independente.

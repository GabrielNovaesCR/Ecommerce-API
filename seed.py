import requests
import random

BASE_URL = "http://127.0.0.1:8000"

# --- DADOS ---
produtos = [
    {"name": "Notebook Dell G15", "description": "i5, RTX 3050", "price": 4500.00, "in_stock": True},
    {"name": "Mouse Razer Viper", "description": "Ultraleve 69g", "price": 350.00, "in_stock": True},
    {"name": "Monitor Samsung Odissey", "description": "24 pol, 144hz", "price": 1100.00, "in_stock": True},
    {"name": "Cadeira Gamer DX", "description": "Preta e Vermelha", "price": 890.00, "in_stock": False}
]

clientes = [
    {"name": "Ana Clara", "email": "ana.clara@email.com", "phone": "(11) 91234-5678"},
    {"name": "Bruno Mars", "email": "bruno.cantor@musica.com", "phone": "(21) 99876-5432"},
    {"name": "Carla Perez", "email": "carla.perez@danca.com", "phone": "(71) 95555-4444"}
]

# --- FUNÇÕES ---

def popular_banco():
    print("🔄 Iniciando população do banco...")

    # 1. Criar Produtos
    print("\n📦 Cadastrando Produtos...")
    for p in produtos:
        requests.post(f"{BASE_URL}/products/", json=p)

    # 2. Criar Clientes
    print("\n👥 Cadastrando Clientes...")
    client_ids = []
    for c in clientes:
        req = requests.post(f"{BASE_URL}/clients/", json=c)
        if req.status_code == 200:
            data = req.json()
            client_ids.append(data['id'])
            print(f"   -> Cliente {data['name']} criado (ID: {data['id']})")

    # 3. Criar uma Venda Teste (Se houver clientes)
    if client_ids:
        print("\n💰 Criando uma Venda Teste...")
        venda = {
            "client_id": client_ids[0], # Pega o ID do primeiro cliente
            "total_amount": 4850.00,    # Simulando compra de Notebook + Mouse
            "status": "Aprovado"
        }
        requests.post(f"{BASE_URL}/sales/", json=venda)
        print("   -> Venda criada com sucesso!")

    print("\n✅ Tudo pronto! Atualize seu site.")

if __name__ == "__main__":
    try:
        popular_banco()
    except Exception as e:
        print(f"❌ Erro: O servidor está rodando? ({e})")
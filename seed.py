import requests

# URL da sua API
API_URL = "http://127.0.0.1:8000/products/"

produtos = [
    {"name": "Teclado Mecânico Keychron", "description": "Switch Brown, RGB, Wireless", "price": 650.00, "in_stock": True},
    {"name": "Cadeira Ergonômica", "description": "Apoio lombar e mesh respirável", "price": 1200.00, "in_stock": True},
    {"name": "SSD NVMe 1TB Samsung", "description": "Leitura 3500MB/s", "price": 400.00, "in_stock": True},
    {"name": "PlayStation 5", "description": "Versão Digital com God of War", "price": 3900.00, "in_stock": False},
    {"name": "Webcam 4K", "description": "Foco automático e HDR", "price": 320.00, "in_stock": True},
    {"name": "Echo Dot 5", "description": "Assistente virtual com relógio", "price": 280.00, "in_stock": True}
]

print("📦 Cadastrando produtos...")

for produto in produtos:
    try:
        response = requests.post(API_URL, json=produto)
        if response.status_code == 200:
            print(f"✅ {produto['name']} cadastrado!")
        else:
            print(f"❌ Erro ao cadastrar {produto['name']}: {response.text}")
    except Exception as e:
        print(f"❌ Erro de conexão: {e}")

print("🚀 Concluído! Atualize seu site.")
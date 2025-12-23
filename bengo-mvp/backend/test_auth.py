import requests
import json

BASE_URL = "http://localhost:8000/api/v1"

print("🧪 TESTANDO SISTEMA DE USUÁRIOS SAAS")
print("=" * 50)

# 1. Testar login do administrador
print("\n1. 🔐 Testando login do administrador...")
login_data = {
    "email": "admin@bengo.com",
    "password": "Admin123!"
}

try:
    response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
    if response.status_code == 200:
        token = response.json()["access_token"]
        print(f"✅ Login bem-sucedido!")
        print(f"   Token JWT: {token[:50]}...")
        
        headers = {"Authorization": f"Bearer {token}"}
        
        # 2. Testar endpoint protegido
        print("\n2. 👤 Obtendo perfil do usuário...")
        profile_response = requests.get(f"{BASE_URL}/auth/me", headers=headers)
        if profile_response.status_code == 200:
            user_data = profile_response.json()
            print(f"✅ Perfil obtido com sucesso!")
            print(f"   Username: {user_data['username']}")
            print(f"   Email: {user_data['email']}")
            print(f"   Superusuário: {user_data['is_superuser']}")
        
        # 3. Testar criação de trade
        print("\n3. 📈 Criando trade de teste...")
        trade_data = {
            "symbol": "BTC/USDT",
            "direction": "BUY",
            "entry_price": 45000.50,
            "quantity": 0.1
        }
        
        trade_response = requests.post(f"{BASE_URL}/trades/", json=trade_data, headers=headers)
        if trade_response.status_code == 201:
            trade = trade_response.json()
            print(f"✅ Trade criado com sucesso!")
            print(f"   Trade ID: {trade['id']}")
            print(f"   Par: {trade['symbol']}")
            print(f"   Direção: {trade['direction']}")
        
        # 4. Testar API Key
        print("\n4. 🔑 Testando API Key do administrador...")
        api_key_response = requests.get(f"{BASE_URL}/users/1/api-keys", headers=headers)
        if api_key_response.status_code == 200:
            api_keys = api_key_response.json()
            if api_keys:
                print(f"✅ API Keys encontradas: {len(api_keys)}")
                for key in api_keys:
                    print(f"   - {key['name']}: {key['key'][:20]}...")
    
    else:
        print(f"❌ Falha no login: {response.status_code}")
        print(response.text)
        
except Exception as e:
    print(f"❌ Erro durante testes: {e}")

print("\n" + "=" * 50)
print("🧪 TESTES COMPLETOS")
print("=" * 50)

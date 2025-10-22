"""
Script de exemplo para testar a API
Execute: python test_api.py
"""

import requests
import json

BASE_URL = "http://localhost:8000"


def print_response(title, response):
    """Imprime a resposta de forma formatada"""
    print(f"\n{'='*60}")
    print(f"📍 {title}")
    print(f"{'='*60}")
    print(f"Status: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except:
        print(f"Response: {response.text}")


def test_api():
    """Testa os endpoints da API"""

    # 1. Verificar se a API está rodando
    try:
        response = requests.get(f"{BASE_URL}/health")
        print_response("1. Health Check", response)
    except requests.exceptions.ConnectionError:
        print("\n❌ Erro: API não está rodando!")
        print("Execute: python main.py")
        return

    # 2. Registrar um novo usuário
    user_data = {
        "nome": "João Silva",
        "email": "joao@example.com",
        "senha": "senha123"
    }

    response = requests.post(f"{BASE_URL}/auth/registro", json=user_data)
    print_response("2. Registro de Usuário", response)

    if response.status_code != 201:
        print("\n⚠️  Usuário já pode estar cadastrado, tentando login...")

    # 3. Fazer login
    login_data = {
        "email": "joao@example.com",
        "senha": "senha123"
    }

    response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
    print_response("3. Login", response)

    if response.status_code != 200:
        print("\n❌ Erro no login!")
        return

    token = response.json()["access_token"]
    print(f"\n🔑 Token obtido: {token[:50]}...")

    # 4. Buscar informações do usuário atual
    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = requests.get(f"{BASE_URL}/usuarios/me", headers=headers)
    print_response("4. Buscar Usuário Atual", response)

    if response.status_code == 200:
        user_id = response.json()["id"]

        # 5. Buscar usuário por ID
        response = requests.get(f"{BASE_URL}/usuarios/{user_id}", headers=headers)
        print_response(f"5. Buscar Usuário por ID ({user_id})", response)

    # 6. Testar requisição sem autenticação (deve falhar)
    response = requests.get(f"{BASE_URL}/usuarios/me")
    print_response("6. Teste sem Autenticação (deve falhar)", response)

    print(f"\n{'='*60}")
    print("✅ Testes concluídos!")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    print("""
    🧪 Script de Teste - Atenas API
    ================================

    Este script irá:
    1. Verificar se a API está rodando
    2. Registrar um novo usuário
    3. Fazer login e obter token JWT
    4. Buscar informações do usuário
    5. Testar autenticação

    Certifique-se de que a API está rodando: python main.py
    """)

    input("Pressione ENTER para iniciar os testes...")
    test_api()


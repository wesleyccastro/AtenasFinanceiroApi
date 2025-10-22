# 📚 Exemplos de Uso da API

Este documento contém exemplos práticos de como usar a Atenas API em diferentes linguagens e ferramentas.

## 📑 Índice

- [Python](#-python)
- [JavaScript/Node.js](#-javascriptnodejs)
- [cURL](#-curl)
- [Postman](#-postman)
- [HTTPie](#-httpie)

---

## 🐍 Python

### Usando requests

```python
import requests

BASE_URL = "http://localhost:8000"

# 1. Registrar usuário
response = requests.post(
    f"{BASE_URL}/auth/registro",
    json={
        "nome": "Maria Santos",
        "email": "maria@example.com",
        "senha": "senha123"
    }
)
print(f"Registro: {response.status_code}")
print(response.json())

# 2. Fazer login
response = requests.post(
    f"{BASE_URL}/auth/login",
    json={
        "email": "maria@example.com",
        "senha": "senha123"
    }
)
token = response.json()["access_token"]
print(f"Token: {token}")

# 3. Buscar usuário atual (com autenticação)
headers = {"Authorization": f"Bearer {token}"}
response = requests.get(f"{BASE_URL}/usuarios/me", headers=headers)
print(f"Usuário: {response.json()}")

# 4. Buscar usuário por ID
user_id = response.json()["id"]
response = requests.get(f"{BASE_URL}/usuarios/{user_id}", headers=headers)
print(f"Usuário por ID: {response.json()}")
```

### Usando httpx (async)

```python
import httpx
import asyncio

async def main():
    BASE_URL = "http://localhost:8000"

    async with httpx.AsyncClient() as client:
        # Registro
        response = await client.post(
            f"{BASE_URL}/auth/registro",
            json={
                "nome": "João Silva",
                "email": "joao@example.com",
                "senha": "senha123"
            }
        )
        print(response.json())

        # Login
        response = await client.post(
            f"{BASE_URL}/auth/login",
            json={
                "email": "joao@example.com",
                "senha": "senha123"
            }
        )
        token = response.json()["access_token"]

        # Buscar usuário
        headers = {"Authorization": f"Bearer {token}"}
        response = await client.get(f"{BASE_URL}/usuarios/me", headers=headers)
        print(response.json())

asyncio.run(main())
```

---

## 🟨 JavaScript/Node.js

### Usando fetch (Node.js 18+)

```javascript
const BASE_URL = "http://localhost:8000";

async function exemploAPI() {
  try {
    // 1. Registrar usuário
    let response = await fetch(`${BASE_URL}/auth/registro`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        nome: "Pedro Oliveira",
        email: "pedro@example.com",
        senha: "senha123"
      })
    });
    let data = await response.json();
    console.log("Registro:", data);

    // 2. Fazer login
    response = await fetch(`${BASE_URL}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        email: "pedro@example.com",
        senha: "senha123"
      })
    });
    data = await response.json();
    const token = data.access_token;
    console.log("Token obtido:", token);

    // 3. Buscar usuário atual
    response = await fetch(`${BASE_URL}/usuarios/me`, {
      headers: { Authorization: `Bearer ${token}` }
    });
    data = await response.json();
    console.log("Usuário:", data);

  } catch (error) {
    console.error("Erro:", error);
  }
}

exemploAPI();
```

### Usando axios

```javascript
const axios = require('axios');

const BASE_URL = "http://localhost:8000";

async function exemploAPI() {
  try {
    // 1. Registrar usuário
    let response = await axios.post(`${BASE_URL}/auth/registro`, {
      nome: "Ana Costa",
      email: "ana@example.com",
      senha: "senha123"
    });
    console.log("Registro:", response.data);

    // 2. Fazer login
    response = await axios.post(`${BASE_URL}/auth/login`, {
      email: "ana@example.com",
      senha: "senha123"
    });
    const token = response.data.access_token;
    console.log("Token:", token);

    // 3. Configurar axios com token
    const api = axios.create({
      baseURL: BASE_URL,
      headers: { Authorization: `Bearer ${token}` }
    });

    // 4. Buscar usuário
    response = await api.get("/usuarios/me");
    console.log("Usuário:", response.data);

  } catch (error) {
    console.error("Erro:", error.response?.data || error.message);
  }
}

exemploAPI();
```

---

## 🌐 cURL

### Registrar usuário

```bash
curl -X POST "http://localhost:8000/auth/registro" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Carlos Silva",
    "email": "carlos@example.com",
    "senha": "senha123"
  }'
```

### Fazer login

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "carlos@example.com",
    "senha": "senha123"
  }'
```

**Resposta:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Buscar usuário atual (com token)

```bash
TOKEN="seu_token_aqui"

curl -X GET "http://localhost:8000/usuarios/me" \
  -H "Authorization: Bearer $TOKEN"
```

### Buscar usuário por ID

```bash
TOKEN="seu_token_aqui"
USER_ID=1

curl -X GET "http://localhost:8000/usuarios/$USER_ID" \
  -H "Authorization: Bearer $TOKEN"
```

### Script bash completo

```bash
#!/bin/bash

BASE_URL="http://localhost:8000"

# 1. Registrar
echo "1. Registrando usuário..."
curl -s -X POST "$BASE_URL/auth/registro" \
  -H "Content-Type: application/json" \
  -d '{"nome":"Teste User","email":"teste@example.com","senha":"senha123"}' \
  | jq '.'

# 2. Login
echo -e "\n2. Fazendo login..."
RESPONSE=$(curl -s -X POST "$BASE_URL/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email":"teste@example.com","senha":"senha123"}')

TOKEN=$(echo $RESPONSE | jq -r '.access_token')
echo "Token: $TOKEN"

# 3. Buscar usuário
echo -e "\n3. Buscando usuário..."
curl -s -X GET "$BASE_URL/usuarios/me" \
  -H "Authorization: Bearer $TOKEN" \
  | jq '.'
```

---

## 📮 Postman

### Configurar Environment

1. Crie um novo Environment chamado "Atenas API"
2. Adicione as variáveis:
   - `base_url`: `http://localhost:8000`
   - `token`: (deixe vazio, será preenchido automaticamente)

### Collection: Registrar Usuário

**Request:**
- Method: `POST`
- URL: `{{base_url}}/auth/registro`
- Body (JSON):
```json
{
  "nome": "{{$randomFullName}}",
  "email": "{{$randomEmail}}",
  "senha": "senha123"
}
```

### Collection: Login

**Request:**
- Method: `POST`
- URL: `{{base_url}}/auth/login`
- Body (JSON):
```json
{
  "email": "usuario@example.com",
  "senha": "senha123"
}
```

**Tests (para salvar o token automaticamente):**
```javascript
if (pm.response.code === 200) {
    const response = pm.response.json();
    pm.environment.set("token", response.access_token);
    console.log("Token salvo:", response.access_token);
}
```

### Collection: Buscar Usuário Atual

**Request:**
- Method: `GET`
- URL: `{{base_url}}/usuarios/me`
- Authorization: Bearer Token
- Token: `{{token}}`

---

## 🔧 HTTPie

HTTPie é uma ferramenta de linha de comando mais amigável que cURL.

### Instalar HTTPie

```bash
pip install httpie
```

### Registrar usuário

```bash
http POST localhost:8000/auth/registro \
  nome="Lucas Ferreira" \
  email="lucas@example.com" \
  senha="senha123"
```

### Fazer login

```bash
http POST localhost:8000/auth/login \
  email="lucas@example.com" \
  senha="senha123"
```

### Buscar usuário (com token)

```bash
http GET localhost:8000/usuarios/me \
  "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

### Usando variáveis

```bash
# Fazer login e salvar token
TOKEN=$(http POST localhost:8000/auth/login \
  email="lucas@example.com" \
  senha="senha123" \
  | jq -r '.access_token')

# Usar o token
http GET localhost:8000/usuarios/me \
  "Authorization: Bearer $TOKEN"
```

---

## 🔒 Tratamento de Erros

### Exemplo em Python

```python
import requests

def registrar_usuario(nome, email, senha):
    try:
        response = requests.post(
            "http://localhost:8000/auth/registro",
            json={"nome": nome, "email": email, "senha": senha}
        )
        response.raise_for_status()  # Levanta exceção para códigos 4xx/5xx
        return response.json()
    except requests.exceptions.HTTPError as e:
        if response.status_code == 400:
            print(f"Erro: {response.json()['detail']}")
        elif response.status_code == 500:
            print("Erro interno do servidor")
        else:
            print(f"Erro HTTP: {e}")
    except requests.exceptions.ConnectionError:
        print("Erro: Não foi possível conectar à API")
    except Exception as e:
        print(f"Erro inesperado: {e}")
    return None

# Uso
result = registrar_usuario("João", "joao@example.com", "senha123")
if result:
    print(f"Usuário registrado: {result}")
```

### Exemplo em JavaScript

```javascript
async function registrarUsuario(nome, email, senha) {
  try {
    const response = await fetch("http://localhost:8000/auth/registro", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ nome, email, senha })
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || "Erro ao registrar usuário");
    }

    return await response.json();
  } catch (error) {
    console.error("Erro:", error.message);
    return null;
  }
}

// Uso
registrarUsuario("João", "joao@example.com", "senha123")
  .then(user => {
    if (user) {
      console.log("Usuário registrado:", user);
    }
  });
```

---

## 📊 Códigos de Status HTTP

| Código | Significado | Quando acontece |
|--------|-------------|-----------------|
| 200 | OK | Requisição bem-sucedida |
| 201 | Created | Usuário registrado com sucesso |
| 400 | Bad Request | Dados inválidos ou email já cadastrado |
| 401 | Unauthorized | Token inválido ou credenciais incorretas |
| 403 | Forbidden | Usuário inativo |
| 404 | Not Found | Usuário não encontrado |
| 500 | Internal Server Error | Erro no servidor |

---

## 💡 Dicas

1. **Armazene o token de forma segura** - Não exponha em logs ou código versionado
2. **Trate expiração do token** - Implemente refresh token se necessário
3. **Use HTTPS em produção** - Nunca use HTTP para tráfego de produção
4. **Valide dados no cliente** - Reduza requisições desnecessárias
5. **Implemente retry logic** - Para falhas temporárias de rede

---

## 🎯 Próximos Passos

- Explore a documentação interativa: http://localhost:8000/docs
- Execute o script de teste: `python test_api.py`
- Consulte o README.md para mais informações


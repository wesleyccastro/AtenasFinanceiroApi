# Atenas API

API RESTful desenvolvida com FastAPI para autenticação e gerenciamento de usuários, utilizando MySQL como banco de dados.

## 🚀 Características

- ✅ Registro de usuários
- ✅ Login com JWT (JSON Web Token)
- ✅ Autenticação Bearer Token
- ✅ Criptografia de senhas com bcrypt
- ✅ Estrutura organizada (Model, Repository, Service, Controller)
- ✅ Conexão com MySQL (sem ORM)
- ✅ Documentação automática com Swagger/OpenAPI
- ✅ Validação de dados com Pydantic

## 📋 Pré-requisitos

- Python 3.8+
- MySQL 8.0+
- pip

## 🔧 Instalação

1. **Clone o repositório**

```bash
git clone <url-do-repositorio>
cd AtenasAPI
```

2. **Crie um ambiente virtual**

```bash
python -m venv venv
```

3. **Ative o ambiente virtual**

Windows:
```bash
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

4. **Instale as dependências**

```bash
pip install -r requirements.txt
```

5. **Configure o banco de dados**

Crie um arquivo `.env` na raiz do projeto (use `.env.example` como base):

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=sua_senha
DB_NAME=atenas_db

SECRET_KEY=sua-chave-secreta-aqui-mude-em-producao
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

6. **Crie o banco de dados**

Execute o script SQL:

```bash
mysql -u root -p < database/create_tables.sql
```

Ou manualmente no MySQL:

```sql
mysql -u root -p
source database/create_tables.sql
```

## ▶️ Executando a aplicação

```bash
python main.py
```

Ou usando uvicorn diretamente:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

A API estará disponível em: `http://localhost:8000`

## 📚 Documentação

Após iniciar a aplicação, acesse:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🛣️ Endpoints

### Autenticação

#### Registrar usuário
```http
POST /auth/registro
Content-Type: application/json

{
  "nome": "João Silva",
  "email": "joao@example.com",
  "senha": "senha123"
}
```

#### Login
```http
POST /auth/login
Content-Type: application/json

{
  "email": "joao@example.com",
  "senha": "senha123"
}
```

Resposta:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
}
```

### Usuários (requer autenticação)

#### Buscar usuário atual
```http
GET /usuarios/me
Authorization: Bearer {seu_token}
```

#### Buscar usuário por ID
```http
GET /usuarios/{id}
Authorization: Bearer {seu_token}
```

## 🏗️ Estrutura do Projeto

```
AtenasAPI/
├── app/
│   ├── config/
│   │   ├── __init__.py
│   │   ├── database.py       # Conexão com MySQL
│   │   └── settings.py       # Configurações da aplicação
│   ├── controllers/
│   │   ├── __init__.py
│   │   ├── auth_controller.py    # Rotas de autenticação
│   │   └── user_controller.py    # Rotas de usuários
│   ├── models/
│   │   ├── __init__.py
│   │   └── user.py           # Models e schemas do usuário
│   ├── repositories/
│   │   ├── __init__.py
│   │   └── user_repository.py    # Acesso ao banco de dados
│   ├── services/
│   │   ├── __init__.py
│   │   └── user_service.py   # Lógica de negócio
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── dependencies.py   # Dependencies do FastAPI
│   │   └── security.py       # Funções de segurança (JWT, hash)
│   └── __init__.py
├── database/
│   └── create_tables.sql     # Script de criação das tabelas
├── .gitignore
├── main.py                   # Arquivo principal da aplicação
├── requirements.txt          # Dependências do projeto
└── README.md
```

## 🔒 Segurança

- Senhas são criptografadas usando bcrypt
- Autenticação via JWT (JSON Web Token)
- Tokens expiram após 30 minutos (configurável)
- Validação de entrada de dados com Pydantic
- Proteção contra SQL Injection usando prepared statements

## 🧪 Testando a API

### Usando cURL

**Registrar:**
```bash
curl -X POST "http://localhost:8000/auth/registro" \
  -H "Content-Type: application/json" \
  -d '{"nome":"João Silva","email":"joao@example.com","senha":"senha123"}'
```

**Login:**
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email":"joao@example.com","senha":"senha123"}'
```

**Buscar usuário atual:**
```bash
curl -X GET "http://localhost:8000/usuarios/me" \
  -H "Authorization: Bearer SEU_TOKEN_AQUI"
```

### Usando Python

```python
import requests

# Registrar
response = requests.post(
    "http://localhost:8000/auth/registro",
    json={
        "nome": "João Silva",
        "email": "joao@example.com",
        "senha": "senha123"
    }
)
print(response.json())

# Login
response = requests.post(
    "http://localhost:8000/auth/login",
    json={
        "email": "joao@example.com",
        "senha": "senha123"
    }
)
token = response.json()["access_token"]

# Buscar usuário atual
response = requests.get(
    "http://localhost:8000/usuarios/me",
    headers={"Authorization": f"Bearer {token}"}
)
print(response.json())
```

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues e pull requests.

## 📝 Licença

Este projeto está sob a licença MIT.


# 🏗️ Arquitetura da Atenas API

Este documento descreve a arquitetura e organização do projeto Atenas API.

## 📐 Visão Geral

A Atenas API segue uma arquitetura em camadas (Layered Architecture) com separação clara de responsabilidades:

```
┌─────────────────────────────────────────────────────────┐
│                      CLIENT                             │
│            (Browser, Mobile App, etc.)                  │
└────────────────────┬────────────────────────────────────┘
                     │ HTTP/REST
                     ▼
┌─────────────────────────────────────────────────────────┐
│                   CONTROLLERS                           │
│         (Rotas HTTP, Validação de Input)                │
│    - auth_controller.py                                 │
│    - user_controller.py                                 │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                    SERVICES                             │
│           (Lógica de Negócio, Regras)                   │
│    - user_service.py                                    │
│    - Autenticação JWT                                   │
│    - Hash de senhas                                     │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                  REPOSITORIES                           │
│          (Acesso a Dados, Queries SQL)                  │
│    - user_repository.py                                 │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                   DATABASE                              │
│                 (MySQL 8.0+)                            │
│    - Tabela: usuarios                                   │
└─────────────────────────────────────────────────────────┘
```

## 📁 Estrutura de Diretórios

```
AtenasAPI/
│
├── app/                          # Código principal da aplicação
│   ├── __init__.py
│   │
│   ├── config/                   # Configurações
│   │   ├── __init__.py
│   │   ├── database.py          # Conexão com MySQL
│   │   └── settings.py          # Variáveis de ambiente
│   │
│   ├── models/                   # Modelos de domínio e schemas
│   │   ├── __init__.py
│   │   └── user.py              # User, UserCreate, UserResponse, Token
│   │
│   ├── repositories/             # Camada de acesso a dados
│   │   ├── __init__.py
│   │   └── user_repository.py   # CRUD de usuários no banco
│   │
│   ├── services/                 # Lógica de negócio
│   │   ├── __init__.py
│   │   └── user_service.py      # Autenticação, registro, etc.
│   │
│   ├── controllers/              # Endpoints HTTP/REST
│   │   ├── __init__.py
│   │   ├── auth_controller.py   # /auth/registro, /auth/login
│   │   └── user_controller.py   # /usuarios/*
│   │
│   └── utils/                    # Utilitários
│       ├── __init__.py
│       ├── security.py          # JWT, hash de senhas
│       └── dependencies.py      # Dependencies do FastAPI
│
├── database/                     # Scripts de banco de dados
│   └── create_tables.sql        # DDL das tabelas
│
├── main.py                       # Ponto de entrada da aplicação
├── requirements.txt              # Dependências Python
├── setup.py                      # Script de setup inicial
├── test_api.py                   # Script de teste da API
│
├── Dockerfile                    # Imagem Docker da API
├── docker-compose.yml            # Orquestração Docker
├── .dockerignore                 # Arquivos ignorados no build
├── .gitignore                    # Arquivos ignorados no Git
│
└── Documentação/
    ├── README.md                 # Documentação principal
    ├── QUICK_START.md            # Guia de início rápido
    ├── EXAMPLES.md               # Exemplos de uso
    ├── DOCKER.md                 # Guia Docker
    └── ARCHITECTURE.md           # Este arquivo
```

## 🔄 Fluxo de Requisição

### 1. Registro de Usuário

```
┌─────────┐     POST /auth/registro     ┌──────────────────┐
│         │ ────────────────────────────>│                  │
│ Client  │  {nome, email, senha}        │ AuthController   │
│         │                              │                  │
└─────────┘                              └────────┬─────────┘
     ▲                                            │
     │                                            ▼
     │                                   ┌──────────────────┐
     │                                   │                  │
     │                                   │  UserService     │
     │                                   │  - Valida dados  │
     │                                   │  - Hash senha    │
     │                                   │                  │
     │                                   └────────┬─────────┘
     │                                            │
     │                                            ▼
     │                                   ┌──────────────────┐
     │                                   │                  │
     │                                   │ UserRepository   │
     │                                   │  - INSERT SQL    │
     │                                   │                  │
     │                                   └────────┬─────────┘
     │                                            │
     │                                            ▼
     │                                   ┌──────────────────┐
     │                                   │                  │
     │                                   │   MySQL DB       │
     │                                   │                  │
     │                                   └────────┬─────────┘
     │                                            │
     │         UserResponse                       │
     │ <──────────────────────────────────────────┘
     │  {id, nome, email, ...}
```

### 2. Login

```
┌─────────┐     POST /auth/login        ┌──────────────────┐
│         │ ────────────────────────────>│                  │
│ Client  │  {email, senha}              │ AuthController   │
│         │                              │                  │
└─────────┘                              └────────┬─────────┘
     ▲                                            │
     │                                            ▼
     │                                   ┌──────────────────┐
     │                                   │                  │
     │                                   │  UserService     │
     │                                   │  - Busca user    │
     │                                   │  - Verifica pwd  │
     │                                   │  - Gera JWT      │
     │                                   │                  │
     │                                   └────────┬─────────┘
     │                                            │
     │                                            ▼
     │                                   ┌──────────────────┐
     │                                   │  security.py     │
     │                                   │  - create_token  │
     │                                   └────────┬─────────┘
     │                                            │
     │         Token JWT                          │
     │ <──────────────────────────────────────────┘
     │  {access_token, token_type}
```

### 3. Requisição Autenticada

```
┌─────────┐   GET /usuarios/me          ┌──────────────────┐
│         │ ────────────────────────────>│                  │
│ Client  │  Authorization: Bearer JWT   │ UserController   │
│         │                              │                  │
└─────────┘                              └────────┬─────────┘
     ▲                                            │
     │                                            ▼
     │                                   ┌──────────────────┐
     │                                   │ dependencies.py  │
     │                                   │ - Valida JWT     │
     │                                   │ - Decode token   │
     │                                   │ - Busca user     │
     │                                   └────────┬─────────┘
     │                                            │
     │                                            ▼
     │         UserResponse                ┌──────────────────┐
     │ <───────────────────────────────────│  UserService     │
     │  {id, nome, email, ...}             │                  │
                                           └──────────────────┘
```

## 🎯 Responsabilidades das Camadas

### Controllers (Camada de Apresentação)

**Responsabilidades:**
- Receber requisições HTTP
- Validar dados de entrada (via Pydantic)
- Chamar services apropriados
- Retornar respostas HTTP
- Tratamento de erros HTTP

**Não deve:**
- ❌ Conter lógica de negócio
- ❌ Acessar banco de dados diretamente
- ❌ Manipular dados complexos

### Services (Camada de Negócio)

**Responsabilidades:**
- Implementar regras de negócio
- Orquestrar operações entre repositories
- Validações de negócio
- Transformação de dados
- Geração de tokens JWT
- Hash de senhas

**Não deve:**
- ❌ Conhecer detalhes de HTTP
- ❌ Escrever SQL diretamente
- ❌ Acessar banco sem repository

### Repositories (Camada de Dados)

**Responsabilidades:**
- Executar queries SQL
- CRUD de entidades
- Mapeamento objeto-relacional manual
- Transações de banco de dados

**Não deve:**
- ❌ Conter lógica de negócio
- ❌ Validar dados (apenas SQL)
- ❌ Conhecer sobre JWT ou HTTP

### Models (Camada de Domínio)

**Responsabilidades:**
- Definir estrutura de dados
- Validação de tipos (Pydantic)
- Schemas de entrada/saída
- Representação do domínio

## 🔐 Segurança

### Autenticação JWT

```python
# Fluxo de autenticação
1. Usuário faz login
2. Service verifica credenciais
3. Service gera token JWT assinado
4. Token é retornado ao cliente
5. Cliente envia token em requisições futuras
6. Dependency valida token e extrai usuário
```

### Hash de Senhas

```python
# Usando bcrypt
- Registro: senha → bcrypt.hash() → hash armazenado
- Login: senha → bcrypt.verify(senha, hash) → True/False
```

## 📊 Modelo de Dados

### Tabela: usuarios

```sql
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL,
    ativo BOOLEAN DEFAULT TRUE,
    criado_em DATETIME NOT NULL,
    atualizado_em DATETIME NOT NULL,
    INDEX idx_email (email),
    INDEX idx_ativo (ativo)
);
```

### Relacionamentos (Futuro)

```
usuarios (1) ──── (N) posts
usuarios (1) ──── (N) comentarios
usuarios (N) ──── (N) roles
```

## 🔧 Tecnologias

| Tecnologia | Versão | Uso |
|------------|--------|-----|
| Python | 3.11+ | Linguagem principal |
| FastAPI | 0.104+ | Framework web |
| Pydantic | 2.5+ | Validação de dados |
| MySQL | 8.0+ | Banco de dados |
| mysql-connector | 8.2+ | Driver MySQL |
| python-jose | 3.3+ | JWT |
| passlib | 1.7+ | Hash de senhas (bcrypt) |
| uvicorn | 0.24+ | Servidor ASGI |

## 🚀 Padrões de Projeto

### Dependency Injection

```python
# FastAPI usa DI nativamente
@router.get("/me")
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user
```

### Repository Pattern

```python
# Abstrai acesso a dados
class UserRepository:
    def find_by_email(self, email: str) -> Optional[User]:
        # SQL aqui
```

### Service Layer

```python
# Encapsula lógica de negócio
class UserService:
    def __init__(self):
        self.user_repository = UserRepository()

    def register_user(self, user_create: UserCreate):
        # Lógica de negócio
```

## 📈 Escalabilidade

### Horizontal Scaling

- Use load balancer (Nginx, HAProxy)
- Stateless API (JWT no cliente)
- Cache com Redis (futuro)
- CDN para assets estáticos

### Vertical Scaling

- Otimize queries SQL
- Adicione índices no banco
- Use connection pooling
- Configure workers do uvicorn

### Database

- Read replicas para leitura
- Sharding por usuário
- Particionamento de tabelas
- Backup incremental

## 🧪 Testabilidade

A arquitetura em camadas facilita testes:

```python
# Test Controller
def test_register_endpoint():
    response = client.post("/auth/registro", json=data)
    assert response.status_code == 201

# Test Service
def test_register_user():
    user = user_service.register_user(user_create)
    assert user.email == "test@example.com"

# Test Repository
def test_find_by_email():
    user = user_repository.find_by_email("test@example.com")
    assert user is not None
```

## 🔄 Futuras Melhorias

- [ ] Refresh tokens
- [ ] Rate limiting
- [ ] Logging estruturado
- [ ] Metrics (Prometheus)
- [ ] Cache com Redis
- [ ] Background tasks (Celery)
- [ ] WebSockets
- [ ] GraphQL
- [ ] Testes automatizados
- [ ] CI/CD pipeline

## 📚 Referências

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
- [Repository Pattern](https://martinfowler.com/eaaCatalog/repository.html)


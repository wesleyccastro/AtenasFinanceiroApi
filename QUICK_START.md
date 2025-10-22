# 🚀 Guia Rápido - Atenas API

## Configuração Rápida

### 1. Instalar dependências

```bash
pip install -r requirements.txt
```

### 2. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
# Database Configuration
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=sua_senha_mysql
DB_NAME=atenas_db

# JWT Configuration
SECRET_KEY=gere-uma-chave-secreta-forte-aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Dica**: Para gerar uma SECRET_KEY segura, use:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 3. Criar o banco de dados

**Opção 1 - Via linha de comando:**
```bash
mysql -u root -p < database/create_tables.sql
```

**Opção 2 - Manualmente no MySQL:**
```sql
mysql -u root -p
# Dentro do MySQL:
source database/create_tables.sql;
# ou copie e cole o conteúdo do arquivo
```

**Opção 3 - Via MySQL Workbench:**
- Abra o arquivo `database/create_tables.sql`
- Execute o script

### 4. Executar a aplicação

```bash
python main.py
```

A API estará disponível em: **http://localhost:8000**

### 5. Testar a API

Acesse a documentação interativa:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📝 Teste Rápido

### 1. Registrar um usuário

```bash
curl -X POST "http://localhost:8000/auth/registro" \
  -H "Content-Type: application/json" \
  -d "{\"nome\":\"João Silva\",\"email\":\"joao@example.com\",\"senha\":\"senha123\"}"
```

### 2. Fazer login

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"joao@example.com\",\"senha\":\"senha123\"}"
```

Você receberá um token JWT como resposta.

### 3. Buscar suas informações

```bash
curl -X GET "http://localhost:8000/usuarios/me" \
  -H "Authorization: Bearer SEU_TOKEN_AQUI"
```

## 🔧 Solução de Problemas

### Erro de conexão com MySQL

- Verifique se o MySQL está rodando
- Confirme as credenciais no arquivo `.env`
- Teste a conexão manualmente: `mysql -u root -p`

### Erro "Table doesn't exist"

- Execute o script de criação das tabelas: `mysql -u root -p < database/create_tables.sql`

### Erro de importação de módulos

- Certifique-se de que está no ambiente virtual ativado
- Reinstale as dependências: `pip install -r requirements.txt`

### Porta 8000 já em uso

```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

## 📚 Endpoints Disponíveis

| Método | Endpoint | Descrição | Autenticação |
|--------|----------|-----------|--------------|
| POST | `/auth/registro` | Registrar novo usuário | ❌ |
| POST | `/auth/login` | Login e obter token | ❌ |
| GET | `/usuarios/me` | Buscar usuário atual | ✅ |
| GET | `/usuarios/{id}` | Buscar usuário por ID | ✅ |

## 🎯 Próximos Passos

- ✅ API funcionando
- 📖 Consulte o `README.md` para documentação completa
- 🔒 Lembre-se de mudar a `SECRET_KEY` em produção
- 🚀 Considere adicionar testes automatizados
- 📊 Configure logs para produção


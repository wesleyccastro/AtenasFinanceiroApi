# 🐳 Guia Docker - Atenas API

Este guia mostra como executar a Atenas API usando Docker e Docker Compose.

## 📋 Pré-requisitos

- Docker instalado (versão 20.10+)
- Docker Compose instalado (versão 2.0+)

### Instalar Docker

**Windows/Mac:**
- Baixe e instale o Docker Desktop: https://www.docker.com/products/docker-desktop

**Linux:**
```bash
# Ubuntu/Debian
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Adicionar usuário ao grupo docker
sudo usermod -aG docker $USER
```

## 🚀 Executando com Docker Compose

### 1. Clonar o repositório

```bash
git clone <url-do-repositorio>
cd AtenasAPI
```

### 2. Configurar variáveis de ambiente (opcional)

Crie um arquivo `.env` na raiz do projeto:

```env
DB_PASSWORD=sua_senha_mysql
DB_NAME=atenas_db
SECRET_KEY=sua-chave-secreta-forte
```

Se não criar, serão usados os valores padrão.

### 3. Iniciar os containers

```bash
docker-compose up -d
```

Este comando irá:
- ✅ Criar o container do MySQL
- ✅ Criar o banco de dados automaticamente
- ✅ Executar o script SQL para criar as tabelas
- ✅ Iniciar a API FastAPI

### 4. Verificar os logs

```bash
# Ver logs de todos os serviços
docker-compose logs -f

# Ver logs apenas da API
docker-compose logs -f api

# Ver logs apenas do MySQL
docker-compose logs -f mysql
```

### 5. Acessar a API

A API estará disponível em:
- **API**: http://localhost:8000
- **Swagger**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🛠️ Comandos Úteis

### Parar os containers

```bash
docker-compose stop
```

### Parar e remover os containers

```bash
docker-compose down
```

### Parar e remover containers + volumes (apaga dados do banco)

```bash
docker-compose down -v
```

### Reiniciar os containers

```bash
docker-compose restart
```

### Reconstruir as imagens

```bash
docker-compose build --no-cache
docker-compose up -d
```

### Executar comandos dentro do container

```bash
# Acessar o shell do container da API
docker-compose exec api bash

# Acessar o MySQL
docker-compose exec mysql mysql -u root -p

# Ver processos em execução
docker-compose ps
```

### Ver uso de recursos

```bash
docker stats
```

## 🔍 Troubleshooting

### Erro: "port is already allocated"

A porta 8000 ou 3306 já está em uso. Opções:

1. **Parar o serviço que está usando a porta:**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

2. **Mudar a porta no docker-compose.yml:**
```yaml
api:
  ports:
    - "8080:8000"  # Usar porta 8080 no host
```

### Erro: "connection refused" ao conectar no MySQL

O container da API pode estar tentando conectar antes do MySQL estar pronto. O docker-compose já tem healthcheck configurado, mas se o problema persistir:

```bash
# Reiniciar o container da API
docker-compose restart api
```

### Ver erros detalhados

```bash
# Logs completos
docker-compose logs --tail=100

# Inspecionar container
docker inspect atenas_api
docker inspect atenas_mysql
```

### Limpar tudo (reset completo)

```bash
# Para todos os containers e remove volumes
docker-compose down -v

# Remove imagens não utilizadas
docker image prune -a

# Subir novamente
docker-compose up -d --build
```

## 📊 Estrutura dos Containers

```
┌─────────────────────────────────────────┐
│         Docker Compose Network          │
│                                         │
│  ┌─────────────┐      ┌─────────────┐  │
│  │             │      │             │  │
│  │  MySQL      │◄─────┤  FastAPI    │  │
│  │  Container  │      │  Container  │  │
│  │             │      │             │  │
│  │  Port: 3306 │      │  Port: 8000 │  │
│  │             │      │             │  │
│  └─────────────┘      └─────────────┘  │
│       │                      │         │
│       │ Volume              │         │
│       ▼                      │         │
│  ┌─────────────┐             │         │
│  │             │             │         │
│  │ mysql_data  │             │         │
│  │  (persist)  │             │         │
│  │             │             │         │
│  └─────────────┘             │         │
│                              │         │
└──────────────────────────────┼─────────┘
                               │
                               ▼
                        http://localhost:8000
```

## 🔒 Segurança em Produção

Para ambiente de produção, considere:

### 1. Usar arquivo .env seguro

```env
# .env (não versionar!)
DB_PASSWORD=SenhaForteDoBancoDeDados123!
SECRET_KEY=$(python -c "import secrets; print(secrets.token_urlsafe(32))")
```

### 2. Usar secrets do Docker (Docker Swarm)

```yaml
secrets:
  db_password:
    file: ./secrets/db_password.txt
  secret_key:
    file: ./secrets/secret_key.txt

services:
  api:
    secrets:
      - db_password
      - secret_key
```

### 3. Configurar SSL/TLS

Use um reverse proxy como Nginx ou Traefik:

```yaml
services:
  nginx:
    image: nginx:alpine
    ports:
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - api
```

### 4. Limitar recursos

```yaml
services:
  api:
    deploy:
      resources:
        limits:
          cpus: '0.5'
          memory: 512M
        reservations:
          cpus: '0.25'
          memory: 256M
```

## 📦 Build e Deploy

### Build manual da imagem

```bash
docker build -t atenas-api:latest .
```

### Executar a imagem manualmente

```bash
docker run -d \
  -p 8000:8000 \
  -e DB_HOST=host.docker.internal \
  -e DB_USER=root \
  -e DB_PASSWORD=senha \
  -e DB_NAME=atenas_db \
  -e SECRET_KEY=sua-chave \
  --name atenas-api \
  atenas-api:latest
```

### Push para Docker Hub

```bash
# Login
docker login

# Tag
docker tag atenas-api:latest seu-usuario/atenas-api:latest

# Push
docker push seu-usuario/atenas-api:latest
```

## 🧪 Testar a API no Docker

```bash
# Health check
curl http://localhost:8000/health

# Registrar usuário
curl -X POST http://localhost:8000/auth/registro \
  -H "Content-Type: application/json" \
  -d '{"nome":"Teste Docker","email":"teste@docker.com","senha":"senha123"}'

# Login
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"teste@docker.com","senha":"senha123"}'
```

Ou use o script de teste:

```bash
# Se tiver Python instalado no host
python test_api.py

# Ou dentro do container
docker-compose exec api python test_api.py
```

## 📝 Backup do Banco de Dados

### Fazer backup

```bash
docker-compose exec mysql mysqldump -u root -p atenas_db > backup.sql
```

### Restaurar backup

```bash
docker-compose exec -T mysql mysql -u root -p atenas_db < backup.sql
```

## 🎯 Próximos Passos

- ✅ API rodando em Docker
- 🔄 Configure CI/CD para builds automáticos
- 🚀 Use Kubernetes para orquestração em produção
- 📊 Adicione monitoring (Prometheus, Grafana)
- 📝 Configure logs centralizados (ELK Stack)

## 📚 Recursos Adicionais

- [Documentação Docker](https://docs.docker.com/)
- [Documentação Docker Compose](https://docs.docker.com/compose/)
- [Best Practices Docker](https://docs.docker.com/develop/dev-best-practices/)


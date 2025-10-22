# 📚 Índice da Documentação - Atenas API

Este é o índice central de toda a documentação da Atenas API. Use este guia para navegar pela documentação.

## 🚀 Começando

### Para Iniciantes

1. **[README.md](README.md)** - Comece aqui!
   - Visão geral do projeto
   - Características principais
   - Instalação básica
   - Documentação completa

2. **[QUICK_START.md](QUICK_START.md)** - Guia Rápido
   - Configuração rápida (5 minutos)
   - Primeiros passos
   - Teste rápido da API
   - Solução de problemas comuns

3. **[setup.py](setup.py)** - Script de Setup
   - Configuração interativa
   - Criação do arquivo .env
   - Teste de conexão com banco

## 🐳 Docker

4. **[DOCKER.md](DOCKER.md)** - Guia Docker Completo
   - Instalação do Docker
   - Docker Compose
   - Comandos úteis
   - Troubleshooting
   - Deploy com Docker
   - Segurança em produção

5. **[Dockerfile](Dockerfile)** - Configuração da Imagem
   - Build da imagem Docker
   - Otimizações

6. **[docker-compose.yml](docker-compose.yml)** - Orquestração
   - Configuração de serviços
   - MySQL + API
   - Volumes e networks

## 🏗️ Arquitetura

7. **[ARCHITECTURE.md](ARCHITECTURE.md)** - Arquitetura do Sistema
   - Visão geral da arquitetura
   - Estrutura de diretórios
   - Fluxo de requisições
   - Responsabilidades das camadas
   - Padrões de projeto
   - Escalabilidade
   - Tecnologias utilizadas

## 💻 Desenvolvimento

### Código Fonte

8. **[main.py](main.py)** - Ponto de Entrada
   - Configuração do FastAPI
   - CORS
   - Rotas principais

9. **app/** - Código Principal
   - **config/** - Configurações
     - `database.py` - Conexão MySQL
     - `settings.py` - Variáveis de ambiente

   - **models/** - Modelos de Domínio
     - `user.py` - Schemas Pydantic

   - **repositories/** - Camada de Dados
     - `user_repository.py` - CRUD SQL

   - **services/** - Lógica de Negócio
     - `user_service.py` - Autenticação, registro

   - **controllers/** - Endpoints HTTP
     - `auth_controller.py` - /auth/*
     - `user_controller.py` - /usuarios/*

   - **utils/** - Utilitários
     - `security.py` - JWT, hash
     - `dependencies.py` - FastAPI deps

### Banco de Dados

10. **[database/create_tables.sql](database/create_tables.sql)** - Schema SQL
    - Criação do banco
    - Tabela de usuários
    - Índices

## 📖 Exemplos e Testes

11. **[EXAMPLES.md](EXAMPLES.md)** - Exemplos de Uso
    - Python (requests, httpx)
    - JavaScript (fetch, axios)
    - cURL
    - Postman
    - HTTPie
    - Tratamento de erros

12. **[test_api.py](test_api.py)** - Script de Teste
    - Testes automatizados
    - Verificação de endpoints
    - Exemplos práticos

## 🤝 Contribuindo

13. **[CONTRIBUTING.md](CONTRIBUTING.md)** - Guia de Contribuição
    - Como contribuir
    - Padrões de código
    - Conventional Commits
    - Pull Requests
    - Reportar bugs
    - Sugerir melhorias

## 📦 Dependências

14. **[requirements.txt](requirements.txt)** - Dependências Python
    - FastAPI
    - Uvicorn
    - MySQL Connector
    - JWT (python-jose)
    - bcrypt (passlib)
    - Pydantic

## 🔍 Referência Rápida

### Estrutura do Projeto

```
AtenasAPI/
├── 📁 app/                    # Código da aplicação
│   ├── config/               # Configurações
│   ├── controllers/          # Endpoints HTTP
│   ├── models/               # Schemas Pydantic
│   ├── repositories/         # Acesso a dados
│   ├── services/             # Lógica de negócio
│   └── utils/                # Utilitários
├── 📁 database/              # Scripts SQL
├── 📄 main.py                # Entry point
├── 🐳 Dockerfile             # Imagem Docker
├── 🐳 docker-compose.yml     # Orquestração
└── 📚 Documentação           # Arquivos .md
```

### Endpoints da API

| Endpoint | Método | Descrição | Auth |
|----------|--------|-----------|------|
| `/` | GET | Root | ❌ |
| `/health` | GET | Health check | ❌ |
| `/auth/registro` | POST | Registrar usuário | ❌ |
| `/auth/login` | POST | Login | ❌ |
| `/usuarios/me` | GET | Usuário atual | ✅ |
| `/usuarios/{id}` | GET | Usuário por ID | ✅ |

### Tecnologias

| Tech | Versão | Uso |
|------|--------|-----|
| Python | 3.11+ | Backend |
| FastAPI | 0.104+ | Framework |
| MySQL | 8.0+ | Database |
| JWT | - | Auth |
| bcrypt | - | Hash |
| Docker | - | Container |

## 🎯 Por Onde Começar?

### Você quer...

#### 🆕 Começar rapidamente?
→ Leia o [QUICK_START.md](QUICK_START.md)

#### 🐳 Usar Docker?
→ Leia o [DOCKER.md](DOCKER.md)

#### 📖 Ver exemplos de código?
→ Leia o [EXAMPLES.md](EXAMPLES.md)

#### 🏗️ Entender a arquitetura?
→ Leia o [ARCHITECTURE.md](ARCHITECTURE.md)

#### 🤝 Contribuir?
→ Leia o [CONTRIBUTING.md](CONTRIBUTING.md)

#### 📚 Documentação completa?
→ Leia o [README.md](README.md)

## 📝 Tutoriais Passo a Passo

### 1. Setup Local (Sem Docker)

```
1. README.md (Pré-requisitos)
2. QUICK_START.md (Setup)
3. test_api.py (Testar)
4. EXAMPLES.md (Usar)
```

### 2. Setup com Docker

```
1. DOCKER.md (Instalação Docker)
2. DOCKER.md (docker-compose up)
3. test_api.py (Testar)
4. EXAMPLES.md (Usar)
```

### 3. Desenvolvimento

```
1. ARCHITECTURE.md (Entender estrutura)
2. CONTRIBUTING.md (Padrões)
3. Código fonte (Implementar)
4. CONTRIBUTING.md (PR)
```

## 🔗 Links Externos

### Documentação Oficial

- [FastAPI](https://fastapi.tiangolo.com/)
- [Pydantic](https://docs.pydantic.dev/)
- [MySQL](https://dev.mysql.com/doc/)
- [Docker](https://docs.docker.com/)
- [JWT.io](https://jwt.io/)

### Tutoriais

- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [MySQL Tutorial](https://www.mysqltutorial.org/)
- [Docker Tutorial](https://docs.docker.com/get-started/)

### Ferramentas

- [Postman](https://www.postman.com/)
- [HTTPie](https://httpie.io/)
- [Insomnia](https://insomnia.rest/)
- [MySQL Workbench](https://www.mysql.com/products/workbench/)

## 🆘 Suporte

### Problemas Comuns

- **API não inicia**: [QUICK_START.md - Troubleshooting](QUICK_START.md#-solução-de-problemas)
- **Erro de conexão MySQL**: [DOCKER.md - Troubleshooting](DOCKER.md#-troubleshooting)
- **Erro de autenticação**: [EXAMPLES.md - Tratamento de Erros](EXAMPLES.md#-tratamento-de-erros)

### Como Buscar Ajuda

1. Verifique a documentação relevante
2. Procure em issues do GitHub
3. Execute `python test_api.py` para diagnóstico
4. Abra uma issue com detalhes

## 📊 Diagrama de Navegação

```
                    ┌─────────────────┐
                    │  README.md      │
                    │  (INÍCIO)       │
                    └────────┬────────┘
                             │
                ┌────────────┼────────────┐
                │            │            │
                ▼            ▼            ▼
      ┌──────────────┐ ┌──────────┐ ┌──────────────┐
      │ QUICK_START  │ │ DOCKER   │ │ ARCHITECTURE │
      └──────┬───────┘ └────┬─────┘ └──────┬───────┘
             │              │              │
             ▼              ▼              ▼
      ┌──────────┐   ┌──────────┐   ┌──────────┐
      │ setup.py │   │ docker-  │   │ Código   │
      │          │   │ compose  │   │ Fonte    │
      └──────┬───┘   └────┬─────┘   └────┬─────┘
             │            │              │
             └────────────┼──────────────┘
                          │
                          ▼
                   ┌──────────────┐
                   │  EXAMPLES    │
                   │  test_api.py │
                   └──────┬───────┘
                          │
                          ▼
                   ┌──────────────┐
                   │ CONTRIBUTING │
                   │ (Opcional)   │
                   └──────────────┘
```

## 🎓 Aprendizado

### Nível Iniciante

1. README.md - Visão geral
2. QUICK_START.md - Setup básico
3. EXAMPLES.md - Usar a API
4. test_api.py - Experimentar

### Nível Intermediário

1. ARCHITECTURE.md - Entender estrutura
2. Código fonte - Explorar
3. DOCKER.md - Deploy
4. Modificar endpoints

### Nível Avançado

1. CONTRIBUTING.md - Padrões
2. Implementar features
3. Otimizações
4. Escalabilidade

## 📅 Mantendo-se Atualizado

- Verifique o CHANGELOG (quando disponível)
- Acompanhe releases no GitHub
- Leia as notas de atualização
- Participe das discussões

## 🎉 Conclusão

Esta documentação cobre todos os aspectos da Atenas API, desde a instalação até contribuições. Use este índice como seu guia de referência!

**Boa sorte com seu projeto! 🚀**

---

*Última atualização: Veja o commit mais recente*


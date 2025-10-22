# 🤝 Guia de Contribuição

Obrigado por considerar contribuir com a Atenas API! Este documento fornece diretrizes para contribuir com o projeto.

## 📋 Índice

- [Código de Conduta](#código-de-conduta)
- [Como Contribuir](#como-contribuir)
- [Padrões de Código](#padrões-de-código)
- [Commits](#commits)
- [Pull Requests](#pull-requests)
- [Reportar Bugs](#reportar-bugs)
- [Sugerir Melhorias](#sugerir-melhorias)

## 📜 Código de Conduta

Este projeto adere a um código de conduta. Ao participar, você deve respeitar este código.

### Nossas Promessas

- Ser acolhedor e inclusivo
- Respeitar pontos de vista diferentes
- Aceitar críticas construtivas
- Focar no que é melhor para a comunidade

## 🚀 Como Contribuir

### 1. Fork o Repositório

```bash
# Clone seu fork
git clone https://github.com/seu-usuario/AtenasAPI.git
cd AtenasAPI
```

### 2. Configure o Ambiente

```bash
# Crie um ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Instale dependências
pip install -r requirements.txt
```

### 3. Crie uma Branch

```bash
# Sempre crie uma branch para suas mudanças
git checkout -b feature/minha-nova-feature
# ou
git checkout -b fix/correcao-bug
```

### 4. Faça suas Mudanças

- Escreva código limpo e legível
- Siga os padrões do projeto
- Adicione testes se aplicável
- Atualize a documentação

### 5. Commit

```bash
git add .
git commit -m "feat: adiciona nova funcionalidade X"
```

### 6. Push

```bash
git push origin feature/minha-nova-feature
```

### 7. Abra um Pull Request

Vá para o repositório no GitHub e abra um Pull Request.

## 🎨 Padrões de Código

### Python Style Guide

Seguimos a [PEP 8](https://pep8.org/) com algumas exceções:

```python
# ✅ BOM
def calcular_total(items: List[Item]) -> float:
    """Calcula o total dos items."""
    return sum(item.preco for item in items)

# ❌ RUIM
def calc(i):
    return sum([x.p for x in i])
```

### Estrutura de Arquivos

```python
# Ordem de imports
# 1. Standard library
import os
import sys
from datetime import datetime

# 2. Third-party
from fastapi import FastAPI
from pydantic import BaseModel

# 3. Local
from app.models.user import User
from app.services.user_service import UserService
```

### Nomenclatura

```python
# Classes: PascalCase
class UserService:
    pass

# Funções/métodos: snake_case
def get_user_by_email():
    pass

# Constantes: UPPER_CASE
MAX_RETRY_ATTEMPTS = 3

# Variáveis: snake_case
user_email = "test@example.com"
```

### Type Hints

```python
# ✅ Use type hints
def create_user(name: str, email: str) -> User:
    pass

# ❌ Evite sem types
def create_user(name, email):
    pass
```

### Docstrings

```python
def authenticate_user(email: str, password: str) -> Optional[User]:
    """
    Autentica um usuário usando email e senha.

    Args:
        email: Email do usuário
        password: Senha em texto plano

    Returns:
        User se autenticado, None caso contrário

    Raises:
        ValueError: Se email ou senha forem inválidos
    """
    pass
```

## 📝 Commits

### Formato de Commit

Usamos [Conventional Commits](https://www.conventionalcommits.org/):

```
<tipo>(<escopo>): <descrição>

[corpo opcional]

[rodapé opcional]
```

### Tipos

- `feat`: Nova funcionalidade
- `fix`: Correção de bug
- `docs`: Documentação
- `style`: Formatação (sem mudança de código)
- `refactor`: Refatoração
- `test`: Testes
- `chore`: Tarefas de manutenção

### Exemplos

```bash
# Feature
git commit -m "feat(auth): adiciona login com Google"

# Fix
git commit -m "fix(database): corrige conexão com MySQL"

# Docs
git commit -m "docs(readme): atualiza instruções de instalação"

# Refactor
git commit -m "refactor(user-service): simplifica lógica de validação"

# Test
git commit -m "test(auth): adiciona testes de autenticação JWT"
```

### Breaking Changes

```bash
git commit -m "feat(api): muda estrutura de resposta

BREAKING CHANGE: campo 'user_id' renomeado para 'id'"
```

## 🔀 Pull Requests

### Checklist

Antes de abrir um PR, certifique-se de:

- [ ] Código segue os padrões do projeto
- [ ] Testes passam (se aplicável)
- [ ] Documentação foi atualizada
- [ ] Commits seguem o padrão
- [ ] Branch está atualizada com main
- [ ] Não há conflitos

### Template de PR

```markdown
## Descrição
Breve descrição das mudanças

## Tipo de Mudança
- [ ] Bug fix
- [ ] Nova feature
- [ ] Breaking change
- [ ] Documentação

## Como Testar
1. Passo 1
2. Passo 2
3. ...

## Screenshots (se aplicável)

## Checklist
- [ ] Código revisado
- [ ] Testes adicionados
- [ ] Documentação atualizada
```

### Revisão de Código

- Seja respeitoso e construtivo
- Explique o "porquê" das sugestões
- Aprove quando estiver satisfeito
- Solicite mudanças se necessário

## 🐛 Reportar Bugs

### Antes de Reportar

1. Verifique se o bug já foi reportado
2. Teste na versão mais recente
3. Colete informações do sistema

### Template de Bug Report

```markdown
**Descrição do Bug**
Descrição clara e concisa do bug.

**Como Reproduzir**
1. Vá para '...'
2. Clique em '...'
3. Veja o erro

**Comportamento Esperado**
O que deveria acontecer.

**Screenshots**
Se aplicável, adicione screenshots.

**Ambiente:**
 - OS: [e.g. Windows 10]
 - Python: [e.g. 3.11]
 - Versão: [e.g. 1.0.0]

**Contexto Adicional**
Qualquer outra informação relevante.
```

## 💡 Sugerir Melhorias

### Template de Feature Request

```markdown
**Sua feature está relacionada a um problema?**
Descrição clara do problema.

**Descreva a solução**
O que você gostaria que acontecesse.

**Alternativas Consideradas**
Outras soluções que você considerou.

**Contexto Adicional**
Screenshots, mockups, etc.
```

## 🏗️ Áreas para Contribuir

### Backend

- [ ] Novas features de autenticação
- [ ] Otimizações de performance
- [ ] Melhoria de queries SQL
- [ ] Novos endpoints

### Documentação

- [ ] Melhorar README
- [ ] Adicionar tutoriais
- [ ] Traduzir documentação
- [ ] Exemplos de código

### Testes

- [ ] Testes unitários
- [ ] Testes de integração
- [ ] Testes de performance
- [ ] Testes de segurança

### DevOps

- [ ] CI/CD pipeline
- [ ] Docker improvements
- [ ] Kubernetes configs
- [ ] Monitoring

### Segurança

- [ ] Auditorias de segurança
- [ ] Implementar 2FA
- [ ] Rate limiting
- [ ] CORS melhorado

## 📚 Recursos

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Python Style Guide](https://pep8.org/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub Flow](https://guides.github.com/introduction/flow/)

## ❓ Dúvidas

Se tiver dúvidas:

1. Verifique a documentação
2. Procure em issues existentes
3. Abra uma issue de discussão
4. Entre em contato com os mantenedores

## 🙏 Agradecimentos

Obrigado por contribuir com a Atenas API! Toda contribuição, grande ou pequena, é muito apreciada.

---

**Happy Coding! 🚀**


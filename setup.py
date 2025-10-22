"""
Script de configuração inicial da Atenas API
Execute: python setup.py
"""

import os
import secrets
import sys


def create_env_file():
    """Cria o arquivo .env com configurações padrão"""

    if os.path.exists('.env'):
        print("\n⚠️  Arquivo .env já existe!")
        resposta = input("Deseja sobrescrever? (s/N): ").lower()
        if resposta != 's':
            print("❌ Operação cancelada.")
            return False

    print("\n📝 Configurando arquivo .env...")
    print("=" * 60)

    # Coleta informações do usuário
    print("\n🗄️  CONFIGURAÇÕES DO BANCO DE DADOS")
    db_host = input("Host do MySQL (padrão: localhost): ").strip() or "localhost"
    db_port = input("Porta do MySQL (padrão: 3306): ").strip() or "3306"
    db_user = input("Usuário do MySQL (padrão: root): ").strip() or "root"
    db_password = input("Senha do MySQL: ").strip()
    db_name = input("Nome do banco (padrão: atenas_db): ").strip() or "atenas_db"

    print("\n🔐 CONFIGURAÇÕES DE SEGURANÇA")
    print("Gerando SECRET_KEY segura...")
    secret_key = secrets.token_urlsafe(32)
    print(f"✅ SECRET_KEY gerada: {secret_key[:20]}...")

    token_expire = input("Tempo de expiração do token em minutos (padrão: 30): ").strip() or "30"

    # Cria o arquivo .env
    env_content = f"""# Database Configuration
DB_HOST={db_host}
DB_PORT={db_port}
DB_USER={db_user}
DB_PASSWORD={db_password}
DB_NAME={db_name}

# JWT Configuration
SECRET_KEY={secret_key}
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES={token_expire}
"""

    try:
        with open('.env', 'w', encoding='utf-8') as f:
            f.write(env_content)
        print("\n✅ Arquivo .env criado com sucesso!")
        return True
    except Exception as e:
        print(f"\n❌ Erro ao criar arquivo .env: {e}")
        return False


def check_requirements():
    """Verifica se as dependências estão instaladas"""
    print("\n📦 Verificando dependências...")

    try:
        import fastapi
        import uvicorn
        import jose
        import passlib
        import mysql.connector
        import pydantic
        import dotenv

        print("✅ Todas as dependências estão instaladas!")
        return True
    except ImportError as e:
        print(f"\n⚠️  Dependências não instaladas!")
        print(f"Execute: pip install -r requirements.txt")
        return False


def test_database_connection():
    """Testa a conexão com o banco de dados"""
    print("\n🔌 Testando conexão com o banco de dados...")

    try:
        from dotenv import load_dotenv
        import mysql.connector

        load_dotenv()

        connection = mysql.connector.connect(
            host=os.getenv('DB_HOST'),
            port=os.getenv('DB_PORT'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD')
        )

        if connection.is_connected():
            print("✅ Conexão com MySQL estabelecida!")

            # Verifica se o banco de dados existe
            cursor = connection.cursor()
            cursor.execute(f"SHOW DATABASES LIKE '{os.getenv('DB_NAME')}'")
            result = cursor.fetchone()

            if result:
                print(f"✅ Banco de dados '{os.getenv('DB_NAME')}' já existe!")
            else:
                print(f"\n⚠️  Banco de dados '{os.getenv('DB_NAME')}' não encontrado!")
                print(f"Execute o script SQL: mysql -u root -p < database/create_tables.sql")

            cursor.close()
            connection.close()
            return True

    except Exception as e:
        print(f"❌ Erro ao conectar ao MySQL: {e}")
        print("\nVerifique:")
        print("1. MySQL está rodando")
        print("2. Credenciais no arquivo .env estão corretas")
        return False


def main():
    """Função principal"""
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║                                                        ║
    ║              🚀 SETUP - ATENAS API                     ║
    ║                                                        ║
    ║   Script de configuração inicial da aplicação         ║
    ║                                                        ║
    ╚════════════════════════════════════════════════════════╝
    """)

    # Passo 1: Verificar dependências
    if not check_requirements():
        print("\n📌 Instale as dependências primeiro:")
        print("   pip install -r requirements.txt")
        sys.exit(1)

    # Passo 2: Criar arquivo .env
    print("\n" + "=" * 60)
    resposta = input("\nDeseja configurar o arquivo .env? (S/n): ").lower()
    if resposta != 'n':
        if not create_env_file():
            sys.exit(1)

    # Passo 3: Testar conexão com banco
    print("\n" + "=" * 60)
    resposta = input("\nDeseja testar a conexão com o banco de dados? (S/n): ").lower()
    if resposta != 'n':
        test_database_connection()

    # Finalização
    print("\n" + "=" * 60)
    print("\n✨ Setup concluído!")
    print("\n📚 Próximos passos:")
    print("   1. Crie o banco de dados:")
    print("      mysql -u root -p < database/create_tables.sql")
    print("   ")
    print("   2. Execute a aplicação:")
    print("      python main.py")
    print("   ")
    print("   3. Acesse a documentação:")
    print("      http://localhost:8000/docs")
    print("   ")
    print("   4. Teste a API:")
    print("      python test_api.py")
    print("\n" + "=" * 60 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Setup cancelado pelo usuário.")
        sys.exit(0)


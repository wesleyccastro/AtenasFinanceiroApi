from typing import Optional, List
from app.config.database import db
from app.models.user import User
from datetime import datetime


class UserRepository:
    """Repository para operações de banco de dados relacionadas a usuários"""

    def __init__(self):
        self.db = db

    def create(self, user: User) -> int:
        """Cria um novo usuário no banco de dados"""
        query = """
            INSERT INTO usuarios (nome, email, senha, ativo, criado_em, atualizado_em)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        now = datetime.now()
        params = (
            user.nome,
            user.email,
            user.senha,
            user.ativo,
            now,
            now
        )
        user_id = self.db.execute_query(query, params)
        return user_id

    def find_by_email(self, email: str) -> Optional[User]:
        """Busca um usuário por email"""
        query = """
            SELECT id, nome, email, senha, ativo, criado_em, atualizado_em
            FROM usuarios
            WHERE email = %s
        """
        result = self.db.fetch_one(query, (email,))

        if result:
            return User(
                id=result['id'],
                nome=result['nome'],
                email=result['email'],
                senha=result['senha'],
                ativo=result['ativo'],
                criado_em=result['criado_em'],
                atualizado_em=result['atualizado_em']
            )
        return None

    def find_by_id(self, user_id: int) -> Optional[User]:
        """Busca um usuário por ID"""
        query = """
            SELECT id, nome, email, senha, ativo, criado_em, atualizado_em
            FROM usuarios
            WHERE id = %s
        """
        result = self.db.fetch_one(query, (user_id,))

        if result:
            return User(
                id=result['id'],
                nome=result['nome'],
                email=result['email'],
                senha=result['senha'],
                ativo=result['ativo'],
                criado_em=result['criado_em'],
                atualizado_em=result['atualizado_em']
            )
        return None

    def find_all(self) -> List[User]:
        """Retorna todos os usuários"""
        query = """
            SELECT id, nome, email, senha, ativo, criado_em, atualizado_em
            FROM usuarios
            ORDER BY criado_em DESC
        """
        results = self.db.fetch_all(query)

        users = []
        for result in results:
            users.append(User(
                id=result['id'],
                nome=result['nome'],
                email=result['email'],
                senha=result['senha'],
                ativo=result['ativo'],
                criado_em=result['criado_em'],
                atualizado_em=result['atualizado_em']
            ))
        return users

    def update(self, user_id: int, user: User) -> bool:
        """Atualiza um usuário"""
        query = """
            UPDATE usuarios
            SET nome = %s, email = %s, senha = %s, ativo = %s, atualizado_em = %s
            WHERE id = %s
        """
        params = (
            user.nome,
            user.email,
            user.senha,
            user.ativo,
            datetime.now(),
            user_id
        )
        self.db.execute_query(query, params)
        return True

    def delete(self, user_id: int) -> bool:
        """Deleta um usuário (soft delete - marca como inativo)"""
        query = """
            UPDATE usuarios
            SET ativo = %s, atualizado_em = %s
            WHERE id = %s
        """
        params = (False, datetime.now(), user_id)
        self.db.execute_query(query, params)
        return True

    def email_exists(self, email: str) -> bool:
        """Verifica se um email já está cadastrado"""
        query = "SELECT COUNT(*) as count FROM usuarios WHERE email = %s"
        result = self.db.fetch_one(query, (email,))
        return result['count'] > 0


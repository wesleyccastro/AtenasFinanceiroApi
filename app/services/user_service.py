from typing import Optional
from datetime import timedelta
from fastapi import HTTPException, status
from app.models.user import User, UserCreate, UserLogin, UserResponse, Token
from app.repositories.user_repository import UserRepository
from app.utils.security import get_password_hash, verify_password, create_access_token
from app.config.settings import settings


class UserService:
    """Service com a lógica de negócio para usuários"""

    def __init__(self):
        self.user_repository = UserRepository()

    def register_user(self, user_create: UserCreate) -> UserResponse:
        """Registra um novo usuário"""
        # Verifica se o email já existe
        if self.user_repository.email_exists(user_create.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email já cadastrado"
            )

        # Cria o objeto User com senha hasheada
        user = User(
            nome=user_create.nome,
            email=user_create.email,
            senha=get_password_hash(user_create.senha),
            ativo=True
        )

        # Salva no banco de dados
        user_id = self.user_repository.create(user)

        # Busca o usuário criado
        created_user = self.user_repository.find_by_id(user_id)

        if not created_user:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Erro ao criar usuário"
            )

        # Retorna o usuário sem a senha
        return UserResponse(
            id=created_user.id,
            nome=created_user.nome,
            email=created_user.email,
            ativo=created_user.ativo,
            criado_em=created_user.criado_em,
            atualizado_em=created_user.atualizado_em
        )

    def authenticate_user(self, user_login: UserLogin) -> Token:
        """Autentica um usuário e retorna o token JWT"""
        # Busca o usuário por email
        user = self.user_repository.find_by_email(user_login.email)

        # Verifica se o usuário existe e a senha está correta
        if not user or not verify_password(user_login.senha, user.senha):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email ou senha incorretos",
                headers={"WWW-Authenticate": "Bearer"}
            )

        # Verifica se o usuário está ativo
        if not user.ativo:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Usuário inativo"
            )

        # Cria o token JWT
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.email},
            expires_delta=access_token_expires
        )

        return Token(access_token=access_token, token_type="bearer")

    def get_user_by_email(self, email: str) -> Optional[UserResponse]:
        """Busca um usuário por email"""
        user = self.user_repository.find_by_email(email)

        if not user:
            return None

        return UserResponse(
            id=user.id,
            nome=user.nome,
            email=user.email,
            ativo=user.ativo,
            criado_em=user.criado_em,
            atualizado_em=user.atualizado_em
        )

    def get_user_by_id(self, user_id: int) -> Optional[UserResponse]:
        """Busca um usuário por ID"""
        user = self.user_repository.find_by_id(user_id)

        if not user:
            return None

        return UserResponse(
            id=user.id,
            nome=user.nome,
            email=user.email,
            ativo=user.ativo,
            criado_em=user.criado_em,
            atualizado_em=user.atualizado_em
        )


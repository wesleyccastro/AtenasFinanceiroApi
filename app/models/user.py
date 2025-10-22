from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class User(BaseModel):
    """Modelo de domínio do Usuário"""
    id: Optional[int] = None
    nome: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    senha: str
    ativo: bool = True
    criado_em: Optional[datetime] = None
    atualizado_em: Optional[datetime] = None


class UserCreate(BaseModel):
    """Schema para criação de usuário"""
    nome: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    senha: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    """Schema para login de usuário"""
    email: EmailStr
    senha: str


class UserResponse(BaseModel):
    """Schema para resposta de usuário (sem senha)"""
    id: int
    nome: str
    email: str
    ativo: bool
    criado_em: Optional[datetime] = None
    atualizado_em: Optional[datetime] = None


class Token(BaseModel):
    """Schema para resposta de token JWT"""
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """Schema para dados do token"""
    email: Optional[str] = None


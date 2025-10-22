from fastapi import APIRouter, HTTPException, status
from app.models.user import UserCreate, UserLogin, UserResponse, Token
from app.services.user_service import UserService


router = APIRouter(prefix="/auth", tags=["Autenticação"])
user_service = UserService()


@router.post("/registro", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_create: UserCreate):
    """
    Registra um novo usuário no sistema

    - **nome**: Nome completo do usuário (mínimo 3 caracteres)
    - **email**: Email válido do usuário
    - **senha**: Senha do usuário (mínimo 6 caracteres)
    """
    try:
        user = user_service.register_user(user_create)
        return user
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao registrar usuário: {str(e)}"
        )


@router.post("/login", response_model=Token)
async def login(user_login: UserLogin):
    """
    Realiza o login do usuário e retorna um token JWT

    - **email**: Email do usuário
    - **senha**: Senha do usuário
    """
    try:
        token = user_service.authenticate_user(user_login)
        return token
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao fazer login: {str(e)}"
        )


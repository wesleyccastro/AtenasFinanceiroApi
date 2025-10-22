from fastapi import APIRouter, Depends, HTTPException, status
from app.models.user import UserResponse
from app.services.user_service import UserService
from app.utils.dependencies import get_current_user


router = APIRouter(prefix="/usuarios", tags=["Usuários"])
user_service = UserService()


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: UserResponse = Depends(get_current_user)):
    """
    Retorna as informações do usuário autenticado

    Requer autenticação via token JWT no header:
    Authorization: Bearer {token}
    """
    return current_user


@router.get("/{user_id}", response_model=UserResponse)
async def get_user_by_id(
    user_id: int,
    current_user: UserResponse = Depends(get_current_user)
):
    """
    Busca um usuário por ID

    Requer autenticação via token JWT no header:
    Authorization: Bearer {token}
    """
    user = user_service.get_user_by_id(user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado"
        )

    return user


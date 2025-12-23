# backend/app/api/users.py
"""
👥 ROTAS DE USUÁRIOS
🎯 Endpoints para gerenciamento de usuários
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.session import get_db
from services.user_service import UserService
from schemas.user import UserResponse

router = APIRouter(prefix="/api/v1/users", tags=["users"])

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: int,
    user_service: UserService = Depends(lambda db=Depends(get_db): UserService(db))
):
    """
    👤 Obter informações de um usuário específico
    
    - Retorna dados públicos do usuário
    - Inclui estatísticas
    """
    user = user_service.get_user_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=404,
            detail="Usuário não encontrado"
        )
    
    # Converter para schema de resposta
    return UserResponse.from_orm(user)

@router.get("/")
async def list_users(
    skip: int = 0,
    limit: int = 100,
    user_service: UserService = Depends(lambda db=Depends(get_db): UserService(db))
):
    """
    📋 Listar usuários (apenas admin)
    
    - Apenas superusuários podem listar todos os usuários
    - Por enquanto, retorna apenas usuário demo
    """
    # Por enquanto, retorna apenas informações básicas
    return {
        "message": "Lista de usuários (apenas admin)",
        "total": 1,
        "users": [
            {
                "id": 1,
                "email": "demo@bengo.com",
                "name": "Usuário Demo",
                "subscription_plan": "free",
                "is_active": True
            }
        ]
    }

@router.get("/me/stats")
async def get_my_stats(
    user_service: UserService = Depends(lambda db=Depends(get_db): UserService(db))
):
    """
    📊 Obter estatísticas do usuário atual
    
    - Total de trades
    - Taxa de vitória
    - Lucro total
    - Saldo atual
    """
    # Por enquanto, retorna estatísticas do usuário demo
    user = user_service.get_user_by_id(1)  # ID 1 = demo
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    
    return {
        "user_id": user.id,
        "email": user.email,
        "name": user.name,
        "stats": {
            "balance": user.balance,
            "total_trades": user.total_trades,
            "winning_trades": user.winning_trades,
            "win_rate": user.win_rate,
            "total_profit": user.total_profit,
            "subscription_plan": user.subscription_plan,
            "is_trial_active": user.is_trial_active,
            "is_subscription_active": user.is_subscription_active
        }
    }

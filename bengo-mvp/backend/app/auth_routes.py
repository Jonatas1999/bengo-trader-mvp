# backend/app/auth_routes.py
"""
🔐 ROTAS DE AUTENTICAÇÃO BENGOTRADER
🎯 Endpoints para login, registro, etc.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from datetime import timedelta
from .auth import (
    UserCreate, UserInDB, Token,
    authenticate_user, create_access_token,
    get_current_user, get_user_mock, get_password_hash
)

router = APIRouter(prefix="/api/v1/auth", tags=["authentication"])

# Configurações
ACCESS_TOKEN_EXPIRE_MINUTES = 30

@router.post("/login", response_model=Token)
async def login(login_data: LoginRequest):
    """
    🔑 Login de usuário
    
    Args:
        login_data: Email e senha
        
    Returns:
        Token JWT para autenticação
    """
    # Autenticar usuário
    user = authenticate_user(login_data.email, login_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Criar token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/register", response_model=Token)
async def register(user_data: UserCreate):
    """
    📝 Registrar novo usuário
    
    Args:
        user_data: Dados do novo usuário
        
    Returns:
        Token JWT após registro
    """
    # Verificar se usuário já existe (mock)
    existing_user = get_user_mock(user_data.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email já registrado",
        )
    
    # Criar novo usuário (mock - em produção, salvar no banco)
    new_user = UserInDB(
        id=2,  # Próximo ID
        email=user_data.email,
        name=user_data.name or user_data.email.split('@')[0],
        hashed_password=get_password_hash(user_data.password),
        created_at=datetime.now(),
        is_active=True
    )
    
    # Criar token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": new_user.email}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me")
async def read_users_me(current_user: UserInDB = Depends(get_current_user)):
    """
    👤 Obter informações do usuário atual
    
    Returns:
        Dados do usuário logado
    """
    return {
        "id": current_user.id,
        "email": current_user.email,
        "name": current_user.name,
        "created_at": current_user.created_at,
        "is_active": current_user.is_active
    }

@router.get("/test")
async def auth_test():
    """
    🧪 Teste do endpoint de autenticação
    """
    return {"message": "Auth endpoint working"}

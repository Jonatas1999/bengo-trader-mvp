# backend/app/api/auth.py
"""
🔐 ROTAS DE AUTENTICAÇÃO
🎯 Endpoints para login, registro, etc.
"""

from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from database.session import get_db
from schemas.user import UserCreate, UserLogin, Token, UserResponse
from services.user_service import UserService, ACCESS_TOKEN_EXPIRE_MINUTES

router = APIRouter(prefix="/api/v1/auth", tags=["authentication"])

# Configuração OAuth2
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

@router.post("/register", response_model=Token)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    📝 Registrar novo usuário
    
    - Cria uma nova conta
    - 7 dias de trial grátis
    - Saldo inicial de demonstração
    """
    try:
        user_service = UserService(db)
        
        # Criar usuário
        user = user_service.create_user(user_data)
        
        # Criar token de acesso
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = user_service.create_access_token(
            data={"sub": str(user.id)},  # Subject é o user_id
            expires_delta=access_token_expires
        )
        
        return {
            "access_token": access_token,
            "token_type": "bearer"
        }
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao registrar usuário: {str(e)}"
        )

@router.post("/login", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    🔑 Login de usuário
    
    - Autentica com email/senha
    - Retorna token JWT
    """
    user_service = UserService(db)
    
    # Autenticar usuário
    user = user_service.authenticate_user(form_data.username, form_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Verificar se conta está ativa
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Conta desativada"
        )
    
    # Criar token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = user_service.create_access_token(
        data={"sub": str(user.id)},
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.get("/me", response_model=UserResponse)
async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    """
    👤 Obter informações do usuário atual
    
    - Retorna dados do usuário logado
    - Inclui estatísticas e status de assinatura
    """
    user_service = UserService(db)
    
    # Obter usuário do token
    user = user_service.get_current_user(token)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido ou expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Converter para schema de resposta
    return UserResponse.from_orm(user)

@router.get("/test")
async def auth_test():
    """
    🧪 Teste do endpoint de autenticação
    """
    return {"message": "Auth endpoint working", "status": "online"}

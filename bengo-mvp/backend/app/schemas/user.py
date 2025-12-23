# backend/app/schemas/user.py
"""
📋 ESQUEMAS DE USUÁRIO
🎯 Schemas Pydantic para validação de dados de usuário
"""

from pydantic import BaseModel, EmailStr, validator
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    """Base para schemas de usuário"""
    email: EmailStr
    name: Optional[str] = None

class UserCreate(UserBase):
    """Schema para criação de usuário"""
    password: str
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 6:
            raise ValueError('A senha deve ter pelo menos 6 caracteres')
        return v

class UserLogin(BaseModel):
    """Schema para login de usuário"""
    email: EmailStr
    password: str

class UserUpdate(BaseModel):
    """Schema para atualização de usuário"""
    name: Optional[str] = None
    password: Optional[str] = None

class UserInDB(UserBase):
    """Schema para usuário no banco de dados"""
    id: int
    is_active: bool
    is_superuser: bool
    subscription_plan: str
    balance: float
    total_trades: int
    winning_trades: int
    total_profit: float
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        orm_mode = True

class UserResponse(UserInDB):
    """Schema para resposta de usuário (sem dados sensíveis)"""
    win_rate: float
    is_trial_active: bool
    is_subscription_active: bool

class Token(BaseModel):
    """Schema para token JWT"""
    access_token: str
    token_type: str

class TokenData(BaseModel):
    """Dados dentro do token JWT"""
    user_id: Optional[int] = None
    email: Optional[str] = None

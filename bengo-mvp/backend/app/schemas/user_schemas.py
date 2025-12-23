from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional, List
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('A senha deve ter pelo menos 8 caracteres')
        if not any(c.isupper() for c in v):
            raise ValueError('A senha deve conter pelo menos uma letra maiúscula')
        if not any(c.isdigit() for c in v):
            raise ValueError('A senha deve conter pelo menos um número')
        return v

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    full_name: Optional[str] = None
    password: Optional[str] = None

class UserInDB(UserBase):
    id: int
    uuid: str
    is_active: bool
    is_superuser: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class UserResponse(UserInDB):
    pass

# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

class TokenData(BaseModel):
    user_id: Optional[int] = None

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

# API Key Schemas
class APIKeyBase(BaseModel):
    name: str = "Default Key"

class APIKeyCreate(APIKeyBase):
    pass

class APIKeyResponse(APIKeyBase):
    id: int
    key: str
    user_id: int
    is_active: bool
    created_at: datetime
    last_used: Optional[datetime]
    
    class Config:
        from_attributes = True

# Trade Schemas
class TradeBase(BaseModel):
    symbol: str
    direction: str
    entry_price: float
    quantity: float
    
    @validator('direction')
    def validate_direction(cls, v):
        if v.upper() not in ['BUY', 'SELL']:
            raise ValueError('Direction must be BUY or SELL')
        return v.upper()

class TradeCreate(TradeBase):
    pass

class TradeUpdate(BaseModel):
    exit_price: Optional[float] = None
    status: Optional[str] = None
    result: Optional[str] = None

class TradeResponse(TradeBase):
    id: int
    uuid: str
    user_id: int
    exit_price: Optional[float]
    profit_loss: Optional[float]
    profit_loss_pct: Optional[float]
    status: str
    result: Optional[str]
    entry_time: datetime
    exit_time: Optional[datetime]
    created_at: datetime
    
    class Config:
        from_attributes = True

# Stats Schemas
class UserStats(BaseModel):
    total_trades: int
    winning_trades: int
    losing_trades: int
    win_rate: float
    total_profit: float
    best_trade: Optional[TradeResponse]
    worst_trade: Optional[TradeResponse]
    avg_profit_per_trade: float

# backend/app/schemas/trade.py
"""
📋 ESQUEMAS DE TRADE
🎯 Schemas Pydantic para validação de dados de trade
"""

from pydantic import BaseModel, validator
from datetime import datetime
from typing import Optional
from enum import Enum

class TradeStatus(str, Enum):
    PENDING = "PENDING"
    OPEN = "OPEN"
    CLOSED = "CLOSED"
    WIN = "WIN"
    LOSS = "LOSS"
    CANCELLED = "CANCELLED"

class TradeDirection(str, Enum):
    BUY = "BUY"
    SELL = "SELL"

class TradeBase(BaseModel):
    """Base para schemas de trade"""
    symbol: str
    direction: TradeDirection
    entry_price: float
    quantity: float = 1.0
    
    @validator('entry_price')
    def validate_entry_price(cls, v):
        if v <= 0:
            raise ValueError('Preço de entrada deve ser positivo')
        return v
    
    @validator('quantity')
    def validate_quantity(cls, v):
        if v <= 0:
            raise ValueError('Quantidade deve ser positiva')
        return v

class TradeCreate(TradeBase):
    """Schema para criação de trade"""
    exit_price: Optional[float] = None
    profit: Optional[float] = None
    status: TradeStatus = TradeStatus.OPEN
    broker: Optional[str] = "deriv"
    timeframe: Optional[str] = None
    strategy: Optional[str] = None
    
    @validator('exit_price')
    def validate_exit_price(cls, v, values):
        if v is not None and v <= 0:
            raise ValueError('Preço de saída deve ser positivo')
        return v

class TradeUpdate(BaseModel):
    """Schema para atualização de trade"""
    exit_price: Optional[float] = None
    profit: Optional[float] = None
    status: Optional[TradeStatus] = None
    notes: Optional[str] = None

class TradeInDB(TradeBase):
    """Schema para trade no banco de dados"""
    id: int
    user_id: int
    exit_price: Optional[float]
    profit: Optional[float]
    status: TradeStatus
    broker: Optional[str]
    timeframe: Optional[str]
    strategy: Optional[str]
    entry_time: datetime
    exit_time: Optional[datetime]
    created_at: datetime
    updated_at: Optional[datetime]
    source: Optional[str]
    notes: Optional[str]
    
    class Config:
        orm_mode = True

class TradeResponse(TradeInDB):
    """Schema para resposta de trade (com cálculos)"""
    is_profitable: Optional[bool] = None
    duration_seconds: Optional[float] = None
    roi: Optional[float] = None
    
    @classmethod
    def from_orm(cls, obj):
        """Converte ORM para schema com cálculos"""
        # Criar dicionário base
        data = super().from_orm(obj)
        
        # Adicionar propriedades calculadas
        data['is_profitable'] = obj.is_profitable
        data['duration_seconds'] = obj.duration_seconds
        data['roi'] = obj.roi
        
        return cls(**data)

class TradeSummary(BaseModel):
    """Resumo estatístico de trades"""
    total_trades: int
    winning_trades: int
    losing_trades: int
    win_rate: float
    total_profit: float
    avg_profit: float
    best_trade: Optional[dict]
    worst_trade: Optional[dict]

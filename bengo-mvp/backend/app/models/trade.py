# backend/app/models/trade.py
"""
📊 MODELO DE TRADE
🎯 Tabela para armazenar trades executados
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Enum
from sqlalchemy.sql import func
import enum

from database.base import Base

class TradeStatus(enum.Enum):
    """Status possíveis de um trade"""
    PENDING = "PENDING"
    OPEN = "OPEN"
    CLOSED = "CLOSED"
    WIN = "WIN"
    LOSS = "LOSS"
    CANCELLED = "CANCELLED"

class TradeDirection(enum.Enum):
    """Direção do trade"""
    BUY = "BUY"
    SELL = "SELL"

class Trade(Base):
    __tablename__ = "trades"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True, nullable=False)  # ID do usuário
    
    # Informações do trade
    symbol = Column(String(50), nullable=False)  # Ex: EURUSD, BTCUSDT
    direction = Column(Enum(TradeDirection), nullable=False)
    entry_price = Column(Float, nullable=False)
    exit_price = Column(Float, nullable=True)
    profit = Column(Float, nullable=True)  # Lucro/prejuízo
    quantity = Column(Float, nullable=False, default=1.0)
    status = Column(Enum(TradeStatus), default=TradeStatus.OPEN)
    
    # Metadados
    broker = Column(String(50), default="deriv")  # deriv, binance, etc.
    timeframe = Column(String(20), nullable=True)  # 1m, 5m, 1h, etc.
    strategy = Column(String(100), nullable=True)  # Estratégia usada
    
    # Timestamps
    entry_time = Column(DateTime, server_default=func.now())
    exit_time = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Auditoria
    source = Column(String(50), default="mt4")  # mt4, manual, api, etc.
    notes = Column(String(500), nullable=True)
    
    def __repr__(self):
        return f"<Trade(id={self.id}, symbol={self.symbol}, status={self.status}, profit={self.profit})>"
    
    @property
    def is_profitable(self) -> bool:
        """Verifica se o trade foi lucrativo"""
        return self.profit is not None and self.profit > 0
    
    @property
    def duration_seconds(self) -> Optional[float]:
        """Calcula duração do trade em segundos"""
        if self.entry_time and self.exit_time:
            return (self.exit_time - self.entry_time).total_seconds()
        return None
    
    @property
    def roi(self) -> Optional[float]:
        """Calcula ROI (Return on Investment)"""
        if self.profit is not None and self.quantity and self.entry_price:
            investment = self.quantity * self.entry_price
            if investment > 0:
                return (self.profit / investment) * 100
        return None

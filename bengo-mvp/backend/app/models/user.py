# backend/app/models/user.py
"""
👤 MODELO DE USUÁRIO
🎯 Tabela para armazenar usuários do sistema
"""

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float
from sqlalchemy.sql import func
from database.base import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    name = Column(String(100), nullable=True)
    
    # Status da conta
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    
    # Sistema de assinatura (simples para MVP)
    subscription_plan = Column(String(50), default="free")  # free, pro
    trial_ends_at = Column(DateTime, nullable=True)
    subscription_ends_at = Column(DateTime, nullable=True)
    
    # Métricas do usuário
    balance = Column(Float, default=0.0)
    total_trades = Column(Integer, default=0)
    winning_trades = Column(Integer, default=0)
    total_profit = Column(Float, default=0.0)
    
    # Timestamps
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    def __repr__(self):
        return f"<User(id={self.id}, email={self.email}, plan={self.subscription_plan})>"
    
    @property
    def win_rate(self) -> float:
        """Calcula taxa de vitória do usuário"""
        if self.total_trades == 0:
            return 0.0
        return (self.winning_trades / self.total_trades) * 100
    
    @property
    def is_trial_active(self) -> bool:
        """Verifica se o trial ainda está ativo"""
        if not self.trial_ends_at:
            return False
        from datetime import datetime
        return datetime.now() < self.trial_ends_at
    
    @property
    def is_subscription_active(self) -> bool:
        """Verifica se a assinatura está ativa"""
        if self.subscription_plan == "free":
            return True  # Free sempre ativo
        if not self.subscription_ends_at:
            return False
        from datetime import datetime
        return datetime.now() < self.subscription_ends_at

# backend/app/services/trade_service.py
"""
📈 SERVIÇO DE TRADES
🎯 Lógica de negócio para gerenciamento de trades
"""

from datetime import datetime
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import desc

from models.trade import Trade
from schemas.trade import TradeCreate, TradeUpdate

class TradeService:
    """Serviço para operações com trades"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_trade(self, user_id: int, trade_data: TradeCreate) -> Trade:
        """Cria um novo trade para um usuário"""
        # Verificar limites do plano do usuário (implementar depois)
        
        # Criar novo trade
        new_trade = Trade(
            user_id=user_id,
            symbol=trade_data.symbol,
            direction=trade_data.direction,
            entry_price=trade_data.entry_price,
            exit_price=trade_data.exit_price,
            profit=trade_data.profit,
            quantity=trade_data.quantity,
            status=trade_data.status,
            broker=trade_data.broker or "deriv"
        )
        
        self.db.add(new_trade)
        self.db.commit()
        self.db.refresh(new_trade)
        
        return new_trade
    
    def get_trade(self, trade_id: int) -> Optional[Trade]:
        """Obtém um trade específico por ID"""
        return self.db.query(Trade).filter(Trade.id == trade_id).first()
    
    def get_user_trades(self, user_id: int, skip: int = 0, limit: int = 100) -> List[Trade]:
        """Obtém todos os trades de um usuário"""
        return (
            self.db.query(Trade)
            .filter(Trade.user_id == user_id)
            .order_by(desc(Trade.created_at))
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_trade_summary(self, user_id: int) -> Dict[str, Any]:
        """Calcula resumo estatístico dos trades de um usuário"""
        trades = self.get_user_trades(user_id, limit=1000)  # Limite razoável
        
        if not trades:
            return {
                "total_trades": 0,
                "winning_trades": 0,
                "losing_trades": 0,
                "win_rate": 0.0,
                "total_profit": 0.0,
                "avg_profit": 0.0,
                "best_trade": None,
                "worst_trade": None
            }
        
        # Calcular estatísticas
        winning_trades = [t for t in trades if t.status == "WIN"]
        losing_trades = [t for t in trades if t.status == "LOSS"]
        
        total_profit = sum(t.profit or 0 for t in trades)
        
        # Encontrar melhor e pior trade
        if trades:
            best_trade = max(trades, key=lambda t: t.profit or 0)
            worst_trade = min(trades, key=lambda t: t.profit or 0)
        else:
            best_trade = worst_trade = None
        
        return {
            "total_trades": len(trades),
            "winning_trades": len(winning_trades),
            "losing_trades": len(losing_trades),
            "win_rate": (len(winning_trades) / len(trades)) * 100 if trades else 0.0,
            "total_profit": total_profit,
            "avg_profit": total_profit / len(trades) if trades else 0.0,
            "best_trade": {
                "id": best_trade.id if best_trade else None,
                "symbol": best_trade.symbol if best_trade else None,
                "profit": best_trade.profit if best_trade else 0.0,
                "date": best_trade.created_at.isoformat() if best_trade else None
            } if best_trade else None,
            "worst_trade": {
                "id": worst_trade.id if worst_trade else None,
                "symbol": worst_trade.symbol if worst_trade else None,
                "profit": worst_trade.profit if worst_trade else 0.0,
                "date": worst_trade.created_at.isoformat() if worst_trade else None
            } if worst_trade else None
        }
    
    def update_trade(self, trade_id: int, trade_data: TradeUpdate) -> Optional[Trade]:
        """Atualiza um trade existente"""
        trade = self.get_trade(trade_id)
        if not trade:
            return None
        
        # Atualizar campos
        for field, value in trade_data.dict(exclude_unset=True).items():
            setattr(trade, field, value)
        
        trade.updated_at = datetime.now()
        
        self.db.commit()
        self.db.refresh(trade)
        return trade
    
    def delete_trade(self, trade_id: int) -> bool:
        """Exclui um trade"""
        trade = self.get_trade(trade_id)
        if not trade:
            return False
        
        self.db.delete(trade)
        self.db.commit()
        return True

# Função factory para injeção de dependência
def get_trade_service(db: Session) -> TradeService:
    return TradeService(db)

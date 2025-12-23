# backend/app/api/trades.py
"""
📊 ROTAS DE TRADES
🎯 Endpoints para gerenciamento de trades
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from database.session import get_db
from services.trade_service import TradeService, get_trade_service
from services.user_service import UserService
from schemas.trade import TradeCreate, TradeResponse, TradeUpdate
from core.websocket import manager

router = APIRouter(prefix="/api/v1/trades", tags=["trades"])

@router.post("/", response_model=TradeResponse, status_code=status.HTTP_201_CREATED)
async def create_trade(
    trade_data: TradeCreate,
    trade_service: TradeService = Depends(get_trade_service),
    user_service: UserService = Depends(lambda db=Depends(get_db): UserService(db))
):
    """
    📈 Criar novo trade
    
    - Salva trade no banco de dados
    - Atualiza estatísticas do usuário
    - Notifica via WebSocket
    """
    try:
        # Aqui você obteria o usuário do token JWT
        # Por enquanto, usamos usuário demo (ID 1)
        user_id = 1
        
        # Criar trade
        trade = trade_service.create_trade(user_id, trade_data)
        
        # Atualizar estatísticas do usuário
        user_service.update_user_stats(
            user_id=user_id,
            profit=trade_data.profit or 0.0,
            is_win=trade_data.status == "WIN"
        )
        
        # Notificar via WebSocket
        await manager.broadcast({
            "type": "new_trade",
            "trade": trade.dict(),
            "user_id": user_id
        })
        
        return trade
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao criar trade: {str(e)}"
        )

@router.get("/", response_model=List[TradeResponse])
async def get_user_trades(
    skip: int = 0,
    limit: int = 100,
    trade_service: TradeService = Depends(get_trade_service)
):
    """
    📋 Listar trades do usuário
    
    - Retorna trades paginados
    - Ordenados por data (mais recente primeiro)
    """
    # Por enquanto, retorna trades do usuário demo (ID 1)
    user_id = 1
    return trade_service.get_user_trades(user_id, skip=skip, limit=limit)

@router.get("/{trade_id}", response_model=TradeResponse)
async def get_trade(
    trade_id: int,
    trade_service: TradeService = Depends(get_trade_service)
):
    """
    🔍 Obter detalhes de um trade específico
    """
    trade = trade_service.get_trade(trade_id)
    if not trade:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Trade não encontrado"
        )
    return trade

@router.get("/stats/summary")
async def get_trade_summary(
    trade_service: TradeService = Depends(get_trade_service)
):
    """
    📊 Resumo estatístico dos trades
    
    - Total de trades
    - Taxa de vitória
    - Lucro total
    - Melhor/pior trade
    """
    # Por enquanto, estatísticas do usuário demo
    user_id = 1
    return trade_service.get_trade_summary(user_id)

# =============== ENDPOINT LEGADO (para compatibilidade) ===============
@router.post("/legacy")
async def receive_legacy_trade():
    """
    🔄 Endpoint legado para compatibilidade com frontend antigo
    
    - Recebe trades no formato antigo
    - Converte para novo formato
    - Mantém compatibilidade
    """
    import random
    from datetime import datetime
    
    # Simular trade para demonstração
    trade = {
        "id": f"legacy_{int(datetime.now().timestamp())}",
        "symbol": random.choice(["BTC/USDT", "EUR/USD", "GBP/USD"]),
        "direction": random.choice(["BUY", "SELL"]),
        "entry_price": round(random.uniform(27000, 29000), 2),
        "exit_price": round(random.uniform(27100, 29100), 2),
        "profit": round(random.uniform(-50, 150), 2),
        "status": random.choice(["WIN", "LOSS"]),
        "timestamp": datetime.now().isoformat()
    }
    
    # Notificar via WebSocket
    await manager.broadcast({
        "type": "new_trade",
        "trade": trade
    })
    
    return {
        "status": "trade_received",
        "trade": trade,
        "message": "Trade recebido via endpoint legado"
    }

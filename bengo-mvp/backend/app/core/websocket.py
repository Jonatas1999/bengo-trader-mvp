# backend/app/core/websocket.py
"""
🔌 GERENCIADOR WEBSOCKET
🎯 Gerencia conexões WebSocket para dashboard em tempo real
"""

from fastapi import WebSocket
from typing import List
import json
import logging

logger = logging.getLogger(__name__)

class ConnectionManager:
    """Gerenciador de conexões WebSocket"""
    
    def __init__(self):
        self.active_connections: List[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        """Aceita nova conexão WebSocket"""
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(f"✅ WebSocket conectado. Total: {len(self.active_connections)}")
    
    def disconnect(self, websocket: WebSocket):
        """Remove conexão WebSocket"""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        logger.info(f"❌ WebSocket desconectado. Total: {len(self.active_connections)}")
    
    async def send_personal_message(self, message: dict, websocket: WebSocket):
        """Envia mensagem para um cliente específico"""
        try:
            await websocket.send_json(message)
        except Exception as e:
            logger.error(f"Erro ao enviar mensagem pessoal: {e}")
            self.disconnect(websocket)
    
    async def send_to_user(self, user_id: int, message: dict):
        """
        Envia mensagem para todos os WebSockets de um usuário específico
        
        Nota: Para implementar isso, precisamos rastrear qual WebSocket
        pertence a qual usuário. Por enquanto, envia para todos.
        """
        await self.broadcast(message)
    
    async def broadcast(self, message: dict):
        """Envia mensagem para todos os clientes conectados"""
        disconnected = []
        
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                logger.error(f"Erro ao broadcast: {e}")
                disconnected.append(connection)
        
        # Remover conexões com erro
        for connection in disconnected:
            self.disconnect(connection)
    
    async def notify_new_trade(self, trade_data: dict, user_id: int):
        """Notifica todos os clientes sobre novo trade"""
        message = {
            "type": "new_trade",
            "trade": trade_data,
            "user_id": user_id,
            "timestamp": trade_data.get("created_at")
        }
        await self.broadcast(message)
    
    async def notify_balance_update(self, user_id: int, new_balance: float):
        """Notifica atualização de saldo"""
        message = {
            "type": "balance_update",
            "user_id": user_id,
            "balance": new_balance,
            "timestamp": datetime.now().isoformat()
        }
        await self.broadcast(message)
    
    async def notify_stats_update(self, user_id: int, stats: dict):
        """Notifica atualização de estatísticas"""
        message = {
            "type": "stats_update",
            "user_id": user_id,
            "stats": stats,
            "timestamp": datetime.now().isoformat()
        }
        await self.broadcast(message)

# Instância global do gerenciador
manager = ConnectionManager()

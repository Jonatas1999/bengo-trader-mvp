# backend/app/main.py
"""
🚀 BENGO TRADER API PRINCIPAL
🎯 Sistema completo com autenticação, usuários e trades
💖 Por: Benjamim & Vitoria
"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import logging

# Importar rotas
from api import auth, trades, users
from database.session import get_db, engine
from database.base import Base
from core.websocket import ConnectionManager

# Criar tabelas no banco de dados
Base.metadata.create_all(bind=engine)

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Criar aplicação FastAPI
app = FastAPI(
    title="BenGo Trading Platform",
    description="Plataforma completa de trading automatizado com dashboard em tempo real",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar domínios
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar rotas
app.include_router(auth.router)
app.include_router(trades.router)
app.include_router(users.router)

# Gerenciador de conexões WebSocket
manager = ConnectionManager()

# =============== ENDPOINTS PÚBLICOS ===============
@app.get("/")
async def root():
    return {
        "status": "online",
        "service": "BenGo Trading API",
        "version": "1.0.0",
        "features": [
            "Autenticação JWT",
            "Dashboard em tempo real",
            "Trades por usuário",
            "WebSocket para atualizações"
        ],
        "docs": "/docs"
    }

@app.get("/health")
async def health_check(db: Session = Depends(get_db)):
    """Verifica saúde da aplicação e conexão com banco"""
    try:
        # Testar conexão com banco
        db.execute("SELECT 1")
        return {
            "status": "healthy",
            "database": "connected",
            "service": "BenGo Trading API"
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }

# =============== ENDPOINT WEBSOCKET ===============
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    🔌 Endpoint WebSocket para dashboard em tempo real
    
    - Notifica novos trades
    - Atualiza saldo
    - Atualiza estatísticas
    """
    await manager.connect(websocket)
    try:
        await websocket.send_json({
            "type": "connection_status",
            "status": "connected",
            "message": "Conectado ao servidor WebSocket"
        })
        
        while True:
            data = await websocket.receive_text()
            
            # Responder ping
            if data == "ping":
                await websocket.send_json({
                    "type": "pong",
                    "message": "pong"
                })
                
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket)

# =============== INICIALIZAÇÃO ===============
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

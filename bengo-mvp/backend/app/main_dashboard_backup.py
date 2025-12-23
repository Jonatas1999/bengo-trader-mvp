from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uvicorn
import json
import logging

app = FastAPI()

# Configurar CORS para permitir frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080", "http://127.0.0.1:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# =============== MODELOS ===============
class LoginRequest(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    user: dict

class TradeCreate(BaseModel):
    symbol: str
    direction: str
    entry_price: float
    quantity: float

class TradeResponse(TradeCreate):
    id: int
    user_id: int
    status: str
    created_at: datetime

# =============== WEBSOCKET ===============
class ConnectionManager:
    """Gerenciador de conexões WebSocket para dashboard"""
    def __init__(self):
        self.active_connections: List[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(f"✅ WebSocket conectado. Total: {len(self.active_connections)}")
    
    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        logger.info(f"❌ WebSocket desconectado. Total: {len(self.active_connections)}")
    
    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)
    
    async def broadcast(self, message: dict):
        """Envia mensagem para todos os clientes conectados"""
        message_json = json.dumps(message)
        for connection in self.active_connections:
            try:
                await connection.send_text(message_json)
            except:
                self.disconnect(connection)

manager = ConnectionManager()

# =============== BANCO EM MEMÓRIA ===============
trades_db = []
next_id = 1

# =============== ROTAS PRINCIPAIS ===============
@app.get("/")
async def root():
    return {
        "message": "BenGo Trading Platform API",
        "version": "2.0.0",
        "status": "online",
        "docs": "/docs",
        "features": ["WebSocket", "Trades em tempo real", "Dashboard"]
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

# =============== AUTENTICAÇÃO ===============
@app.post("/api/v1/auth/login", response_model=Token)
async def login(login_data: LoginRequest):
    if login_data.email == "demo@bengo.com" and login_data.password == "Demo123!":
        return Token(
            access_token="demo_token_123",
            token_type="bearer",
            user={
                "id": 2,
                "email": "demo@bengo.com",
                "username": "demo",
                "is_superuser": False,
                "is_active": True
            }
        )
    raise HTTPException(status_code=401, detail="Credenciais inválidas")

@app.get("/api/v1/auth/test")
async def auth_test():
    return {"message": "Auth endpoint working"}

# =============== TRADES ===============
@app.post("/api/v1/trades/", response_model=TradeResponse, status_code=201)
async def create_trade(trade_data: TradeCreate):
    global next_id
    
    trade = TradeResponse(
        id=next_id,
        user_id=2,
        symbol=trade_data.symbol,
        direction=trade_data.direction,
        entry_price=trade_data.entry_price,
        quantity=trade_data.quantity,
        status="OPEN",
        created_at=datetime.now()
    )
    
    trades_db.append(trade)
    next_id += 1
    
    # 🔔 NOTIFICAR VIA WEBSOCKET (importante para o dashboard)
    await manager.broadcast({
        "type": "new_trade",
        "data": {
            "id": f"trade_{trade.id}",
            "pair": trade.symbol,
            "direction": trade.direction,
            "entry_price": trade.entry_price,
            "exit_price": None,
            "profit": 0,
            "status": "OPEN",
            "timestamp": datetime.now().isoformat()
        }
    })
    
    return trade

@app.get("/api/v1/trades/", response_model=List[TradeResponse])
async def get_trades(skip: int = 0, limit: int = 100):
    return trades_db[skip:skip+limit]

# =============== WEBSOCKET ENDPOINT (para dashboard) ===============
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        # Enviar mensagem de conexão bem-sucedida
        await websocket.send_text(json.dumps({
            "type": "connection_status",
            "status": "connected",
            "message": "Conectado ao servidor WebSocket"
        }))
        
        # Manter conexão aberta
        while True:
            data = await websocket.receive_text()
            # Responder ping (se necessário)
            if data == "ping":
                await websocket.send_text(json.dumps({
                    "type": "pong",
                    "timestamp": datetime.now().isoformat()
                }))
                
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket)

# =============== ENDPOINT LEGADO (para frontend atual) ===============
@app.post("/api/trade")
async def receive_trade():
    """Endpoint que o frontend atual chama para simular trades"""
    trade_data = {
        "id": f"trade_{next_id}",
        "pair": "BTC/USDT",
        "direction": "BUY",
        "entry_price": 27850.20,
        "exit_price": 27920.50,
        "profit": 70.30,
        "status": "WIN",
        "timestamp": datetime.now().isoformat()
    }
    
    # 🔔 NOTIFICAR TODOS OS CLIENTES VIA WEBSOCKET
    await manager.broadcast({
        "type": "new_trade",
        "data": trade_data
    })
    
    return {"status": "trade_received", "trade": trade_data}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")

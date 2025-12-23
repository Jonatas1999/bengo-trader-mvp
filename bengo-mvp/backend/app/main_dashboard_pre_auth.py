from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta
import uvicorn
import json
import logging

app = FastAPI(title="BenGo Trading Platform", description="Dashboard de trading em tempo real")

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar domínios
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

class User(BaseModel):
    id: int
    email: str
    name: Optional[str] = None
    is_active: bool = True

class Token(BaseModel):
    access_token: str
    token_type: str

# =============== WEBSOCKET ===============
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(f"WebSocket conectado. Total: {len(self.active_connections)}")
    
    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        logger.info(f"WebSocket desconectado. Total: {len(self.active_connections)}")
    
    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except:
                self.disconnect(connection)

manager = ConnectionManager()

# =============== ENDPOINTS PÚBLICOS ===============
@app.get("/")
async def root():
    return {"status": "online", "service": "BenGo Trading API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

# =============== AUTENTICAÇÃO SIMPLIFICADA ===============
USERS_DB = {
    "demo@bengo.com": {
        "id": 1,
        "email": "demo@bengo.com",
        "password": "Demo123!",
        "name": "Usuário Demo",
        "is_active": True
    }
}

@app.post("/api/v1/auth/login", response_model=Token)
async def login(login_data: LoginRequest):
    user = USERS_DB.get(login_data.email)
    
    if not user or user["password"] != login_data.password:
        raise HTTPException(status_code=401, detail="Credenciais inválidas")
    
    # Token simples (em produção, usar JWT)
    return Token(
        access_token="demo_token_" + str(user["id"]),
        token_type="bearer",
    )

# =============== TRADES ===============
trades_db = []
next_trade_id = 1

class TradeCreate(BaseModel):
    symbol: str
    direction: str
    entry_price: float
    quantity: float
    profit: Optional[float] = None
    status: str = "OPEN"

@app.post("/api/v1/trades/")
async def create_trade(trade_data: TradeCreate):
    global next_trade_id
    
    trade = {
        "id": next_trade_id,
        "symbol": trade_data.symbol,
        "direction": trade_data.direction,
        "entry_price": trade_data.entry_price,
        "quantity": trade_data.quantity,
        "profit": trade_data.profit,
        "status": trade_data.status,
        "timestamp": datetime.now().isoformat()
    }
    
    trades_db.append(trade)
    next_trade_id += 1
    
    # Notificar via WebSocket
    await manager.broadcast({
        "type": "new_trade",
        "trade": trade
    })
    
    return trade

@app.get("/api/v1/trades/")
async def get_trades(skip: int = 0, limit: int = 100):
    return trades_db[skip:skip+limit]

# =============== ENDPOINT LEGADO PARA FRONTEND ATUAL ===============
@app.post("/api/trade")
async def receive_trade():
    import random
    
    trade = {
        "id": f"trade_{len(trades_db)+1}",
        "pair": random.choice(["BTC/USDT", "EUR/USD", "GBP/USD"]),
        "direction": random.choice(["BUY", "SELL"]),
        "entry_price": round(random.uniform(27000, 29000), 2),
        "exit_price": round(random.uniform(27100, 29100), 2),
        "profit": round(random.uniform(-50, 150), 2),
        "status": random.choice(["WIN", "LOSS", "OPEN"]),
        "timestamp": datetime.now().isoformat()
    }
    
    trades_db.append(trade)
    
    # Notificar via WebSocket
    await manager.broadcast({
        "type": "new_trade",
        "trade": trade
    })
    
    return {"status": "trade_received", "trade": trade}

# =============== WEBSOCKET ENDPOINT ===============
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        await websocket.send_json({
            "type": "connection_status",
            "status": "connected",
            "message": "Conectado ao servidor WebSocket"
        })
        
        while True:
            data = await websocket.receive_text()
            if data == "ping":
                await websocket.send_json({
                    "type": "pong",
                    "timestamp": datetime.now().isoformat()
                })
                
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket)

# =============== INICIALIZAÇÃO ===============
if __name__ == "__main__":
    uvicorn.run("main_dashboard:app", host="0.0.0.0", port=8000, reload=True)

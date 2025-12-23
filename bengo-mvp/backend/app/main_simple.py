from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uvicorn

app = FastAPI()

# Modelos Pydantic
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

# Banco de dados em memória para teste
trades_db = []
next_id = 1

# =============== ROTAS BÁSICAS ===============
@app.get("/")
async def root():
    return {"message": "API BenGo SIMPLES"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

# =============== AUTENTICAÇÃO ===============
@app.post("/api/v1/auth/login", response_model=Token)
async def login(login_data: LoginRequest):
    # Credenciais de teste
    if login_data.email == "demo@bengo.com" and login_data.password == "Demo123!":
        return Token(
            access_token="test_token_demo_user",
            token_type="bearer",
            user={
                "id": 2,
                "email": "demo@bengo.com",
                "username": "demo",
                "is_superuser": False,
                "is_active": True
            }
        )
    elif login_data.email == "admin@bengo.com" and login_data.password == "Admin123!":
        return Token(
            access_token="test_token_admin_user",
            token_type="bearer",
            user={
                "id": 1,
                "email": "admin@bengo.com",
                "username": "admin",
                "is_superuser": True,
                "is_active": True
            }
        )
    else:
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

@app.get("/api/v1/auth/test")
async def auth_test():
    return {"message": "Auth working"}

@app.post("/api/v1/auth/verify-api-key")
async def verify_api_key(api_key: str):
    # API Keys de teste
    if api_key == "8138919d-3977-424f-a3bb-d3cd757c89b2":
        return {"valid": True, "user_id": 2, "username": "demo"}
    elif api_key == "25c1d373-dd91-4218-bcb8-52d988d6ef46":
        return {"valid": True, "user_id": 1, "username": "admin"}
    else:
        raise HTTPException(status_code=401, detail="API Key inválida")

# =============== TRADES ===============
@app.post("/api/v1/trades/", response_model=TradeResponse, status_code=201)
async def create_trade(trade_data: TradeCreate):
    global next_id
    
    trade = TradeResponse(
        id=next_id,
        user_id=2,  # Usuário demo
        symbol=trade_data.symbol,
        direction=trade_data.direction,
        entry_price=trade_data.entry_price,
        quantity=trade_data.quantity,
        status="OPEN",
        created_at=datetime.now()
    )
    
    trades_db.append(trade)
    next_id += 1
    
    return trade

@app.get("/api/v1/trades/", response_model=list[TradeResponse])
async def get_trades(skip: int = 0, limit: int = 100):
    return trades_db[skip:skip+limit]

@app.get("/api/v1/trades/stats/summary")
async def get_trade_stats():
    return {
        "total_trades": len(trades_db),
        "winning_trades": 0,
        "losing_trades": 0,
        "win_rate": 0.0,
        "total_profit": 0.0,
        "best_trade": None,
        "worst_trade": None,
        "avg_profit_per_trade": 0.0
    }

@app.post("/api/v1/trades/external")
async def create_trade_external(trade_data: TradeCreate, api_key: str):
    # Verificar API Key
    if api_key not in ["8138919d-3977-424f-a3bb-d3cd757c89b2", "25c1d373-dd91-4218-bcb8-52d988d6ef46"]:
        raise HTTPException(status_code=401, detail="API Key inválida")
    
    # Criar trade
    return await create_trade(trade_data)

# =============== USUÁRIOS (simples) ===============
@app.get("/api/v1/users/")
async def get_users():
    return {"message": "Users endpoint"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

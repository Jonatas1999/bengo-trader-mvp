from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta
import uvicorn
import json
import logging
from jose import JWTError, jwt
from passlib.context import CryptContext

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

# =============== CONFIGURAÇÕES JWT ===============
SECRET_KEY = "bengo_trader_super_secret_key_2024_change_in_production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 dias

# Configuração de senhas
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

# =============== MODELOS ===============
class LoginRequest(BaseModel):
    email: str
    password: str

class RegisterRequest(BaseModel):
    email: str
    password: str
    name: Optional[str] = None

class User(BaseModel):
    id: int
    email: str
    name: Optional[str] = None
    is_active: bool = True
    subscription_plan: str = "free"
    balance: float = 10000.0
    total_trades: int = 0
    winning_trades: int = 0
    total_profit: float = 0.0
    created_at: datetime

class Token(BaseModel):
    access_token: str
    token_type: str

class UserResponse(User):
    """Resposta do usuário com estatísticas calculadas"""
    win_rate: float = 0.0
    is_trial_active: bool = False
    is_subscription_active: bool = True

# =============== BANCO DE DADOS EM MEMÓRIA (MVP) ===============
users_db = {}
trades_db = []
next_user_id = 1
next_trade_id = 1

# Hash fixo para senha "Demo123!" (gerado com bcrypt)
DEMO_PASSWORD_HASH = "$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW"

# Usuário demo pré-cadastrado
users_db["demo@bengo.com"] = {
    "id": 1,
    "email": "demo@bengo.com",
    "name": "Usuário Demo",
    "password_hash": DEMO_PASSWORD_HASH,
    "is_active": True,
    "subscription_plan": "free",
    "trial_ends_at": datetime.now() + timedelta(days=7),
    "subscription_ends_at": None,
    "balance": 10000.0,
    "total_trades": 0,
    "winning_trades": 0,
    "total_profit": 0.0,
    "created_at": datetime.now()
}

# =============== FUNÇÕES DE AUTENTICAÇÃO ===============
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifica se a senha está correta"""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """Gera hash da senha"""
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Cria token JWT"""
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def authenticate_user(email: str, password: str):
    """Autentica usuário com email e senha"""
    user = users_db.get(email)
    if not user:
        return None
    if not verify_password(password, user["password_hash"]):
        return None
    return user

def get_current_user(token: str = Depends(oauth2_scheme)):
    """Obtém usuário atual a partir do token"""
    credentials_exception = HTTPException(
        status_code=401,
        detail="Token inválido ou expirado",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    # Encontrar usuário pelo ID
    user = None
    for u in users_db.values():
        if u["id"] == user_id:
            user = u
            break
    
    if user is None:
        raise credentials_exception
    
    return user

def register_user(email: str, password: str, name: Optional[str] = None):
    """Registra novo usuário"""
    global next_user_id
    
    if email in users_db:
        raise ValueError("Email já registrado")
    
    # Criar novo usuário
    new_user = {
        "id": next_user_id,
        "email": email,
        "name": name or email.split('@')[0],
        "password_hash": get_password_hash(password),
        "is_active": True,
        "subscription_plan": "free",
        "trial_ends_at": datetime.now() + timedelta(days=7),
        "subscription_ends_at": None,
        "balance": 10000.0,  # Saldo inicial
        "total_trades": 0,
        "winning_trades": 0,
        "total_profit": 0.0,
        "created_at": datetime.now()
    }
    
    users_db[email] = new_user
    next_user_id += 1
    
    return new_user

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

# =============== AUTENTICAÇÃO ===============
@app.post("/api/v1/auth/login", response_model=Token)
async def login(login_data: LoginRequest):
    """🔑 Login de usuário"""
    user = authenticate_user(login_data.email, login_data.password)
    
    if not user:
        raise HTTPException(status_code=401, detail="Email ou senha incorretos")
    
    # Criar token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["id"]},
        expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/v1/auth/register", response_model=Token)
async def register(user_data: RegisterRequest):
    """📝 Registrar novo usuário"""
    try:
        user = register_user(user_data.email, user_data.password, user_data.name)
        
        # Criar token
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user["id"]},
            expires_delta=access_token_expires
        )
        
        return {"access_token": access_token, "token_type": "bearer"}
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/v1/auth/me", response_model=UserResponse)
async def get_current_user_info(current_user: dict = Depends(get_current_user)):
    """👤 Obter informações do usuário atual"""
    # Calcular estatísticas
    win_rate = (current_user["winning_trades"] / current_user["total_trades"] * 100) if current_user["total_trades"] > 0 else 0.0
    is_trial_active = current_user.get("trial_ends_at") and datetime.now() < current_user["trial_ends_at"]
    is_subscription_active = True  # Free sempre ativo
    
    return {
        **current_user,
        "win_rate": win_rate,
        "is_trial_active": is_trial_active,
        "is_subscription_active": is_subscription_active
    }

@app.get("/api/v1/auth/test")
async def auth_test():
    """🧪 Teste do endpoint de autenticação"""
    return {"message": "Auth endpoint working"}

# =============== TRADES ===============
class TradeCreate(BaseModel):
    symbol: str
    direction: str
    entry_price: float
    quantity: float
    profit: Optional[float] = None
    status: str = "OPEN"

@app.post("/api/v1/trades/")
async def create_trade(
    trade_data: TradeCreate,
    current_user: dict = Depends(get_current_user)
):
    """📊 Criar novo trade (protegido por autenticação)"""
    global next_trade_id
    
    trade = {
        "id": next_trade_id,
        "user_id": current_user["id"],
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
    
    # Atualizar estatísticas do usuário
    current_user["total_trades"] += 1
    if trade_data.profit:
        current_user["total_profit"] += trade_data.profit
        current_user["balance"] += trade_data.profit
        if trade_data.status == "WIN":
            current_user["winning_trades"] += 1
    
    # Notificar via WebSocket
    await manager.broadcast({
        "type": "new_trade",
        "trade": trade,
        "user_id": current_user["id"]
    })
    
    return trade

@app.get("/api/v1/trades/")
async def get_trades(
    skip: int = 0,
    limit: int = 100,
    current_user: dict = Depends(get_current_user)
):
    """📋 Listar trades do usuário atual"""
    user_trades = [t for t in trades_db if t["user_id"] == current_user["id"]]
    return user_trades[skip:skip+limit]

# =============== ENDPOINT LEGADO PARA FRONTEND ATUAL ===============
@app.post("/api/trade")
async def receive_trade():
    """Endpoint que o frontend atual chama para simular trades"""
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

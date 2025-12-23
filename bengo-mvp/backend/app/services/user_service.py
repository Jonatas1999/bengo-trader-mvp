# backend/app/services/user_service.py
"""
👥 SERVIÇO DE USUÁRIOS
🎯 Lógica de negócio para gerenciamento de usuários
"""

from datetime import datetime, timedelta
from typing import Optional
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import JWTError, jwt

from models.user import User
from schemas.user import UserCreate, UserUpdate

# Configurações
SECRET_KEY = "bengo_trader_super_secret_key_2024_change_in_production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 dias

# Configuração de hash de senhas
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserService:
    """Serviço para operações com usuários"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_user(self, user_data: UserCreate) -> User:
        """Cria um novo usuário"""
        # Verificar se email já existe
        existing_user = self.get_user_by_email(user_data.email)
        if existing_user:
            raise ValueError("Email já registrado")
        
        # Criar novo usuário
        new_user = User(
            email=user_data.email,
            name=user_data.name,
            password_hash=self.get_password_hash(user_data.password),
            subscription_plan="free",
            trial_ends_at=datetime.now() + timedelta(days=7),  # 7 dias grátis
            balance=10000.0  # Saldo inicial para demonstração
        )
        
        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)
        
        return new_user
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        """Obtém usuário por email"""
        return self.db.query(User).filter(User.email == email).first()
    
    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """Obtém usuário por ID"""
        return self.db.query(User).filter(User.id == user_id).first()
    
    def authenticate_user(self, email: str, password: str) -> Optional[User]:
        """Autentica usuário com email e senha"""
        user = self.get_user_by_email(email)
        if not user:
            return None
        if not self.verify_password(password, user.password_hash):
            return None
        return user
    
    def create_access_token(self, data: dict, expires_delta: Optional[timedelta] = None):
        """Cria token JWT"""
        to_encode = data.copy()
        
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=15)
        
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return encoded_jwt
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verifica se a senha está correta"""
        return pwd_context.verify(plain_password, hashed_password)
    
    def get_password_hash(self, password: str) -> str:
        """Gera hash da senha"""
        return pwd_context.hash(password)
    
    def get_current_user(self, token: str):
        """Obtém usuário atual a partir do token"""
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            user_id: int = payload.get("sub")
            if user_id is None:
                return None
        except JWTError:
            return None
        
        return self.get_user_by_id(user_id)
    
    def update_user_stats(self, user_id: int, profit: float, is_win: bool):
        """Atualiza estatísticas do usuário após um trade"""
        user = self.get_user_by_id(user_id)
        if not user:
            return
        
        user.total_trades += 1
        user.balance += profit
        user.total_profit += profit
        
        if is_win:
            user.winning_trades += 1
        
        self.db.commit()
        self.db.refresh(user)
        return user

# Funções auxiliares para uso rápido
def get_user_service(db: Session) -> UserService:
    """Factory para obter serviço de usuários"""
    return UserService(db)

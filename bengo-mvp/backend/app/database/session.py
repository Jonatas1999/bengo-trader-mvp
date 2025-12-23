# backend/app/database/session.py
"""
🗄️ CONFIGURAÇÃO DE SESSÃO DO BANCO DE DADOS
🎯 Gerencia conexões e sessões do banco de dados
"""

from sqlalchemy.orm import Session
from .base import SessionLocal

def get_db() -> Session:
    """
    🔄 Obter sessão do banco de dados
    
    Usado como dependência no FastAPI para injetar sessão do banco
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_tables():
    """Cria todas as tabelas no banco de dados"""
    from .base import Base, engine
    Base.metadata.create_all(bind=engine)
    print("✅ Tabelas criadas com sucesso!")

def drop_tables():
    """Remove todas as tabelas do banco de dados"""
    from .base import Base, engine
    Base.metadata.drop_all(bind=engine)
    print("🗑️  Tabelas removidas com sucesso!")

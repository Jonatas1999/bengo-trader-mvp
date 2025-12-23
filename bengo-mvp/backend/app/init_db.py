import sys
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from passlib.context import CryptContext

# Adicionar o diretório pai ao path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from models.user_models import Base, User, APIKey
except ImportError as e:
    print(f"Erro de importação: {e}")
    print("Verifique se os módulos existem e estão corretos")
    sys.exit(1)

# Configuração de senha - usando pbkdf2_sha256 que é mais estável
pwd_context = CryptContext(
    schemes=["pbkdf2_sha256", "argon2", "bcrypt"],
    deprecated="auto"
)

def get_password_hash(password):
    # Forçar o uso de pbkdf2_sha256 para evitar problemas com bcrypt
    return pwd_context.hash(password, scheme="pbkdf2_sha256")

# Criar engine do banco de dados
engine = create_engine(
    "sqlite:///./bengo.db",
    connect_args={"check_same_thread": False}
)

# Criar session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def create_tables():
    """Cria todas as tabelas do banco de dados"""
    print("Criando tabelas do banco de dados...")
    Base.metadata.create_all(bind=engine)
    print("✓ Tabelas criadas com sucesso!")

def create_admin_user():
    """Cria um usuário administrador inicial"""
    db = SessionLocal()
    
    try:
        # Verificar se já existe um administrador
        existing_admin = db.query(User).filter(User.email == "admin@bengo.com").first()
        if existing_admin:
            print("Usuário administrador já existe!")
            return existing_admin
        
        # Criar usuário administrador
        admin_user = User(
            email="admin@bengo.com",
            username="admin",
            full_name="Administrador do Sistema",
            hashed_password=get_password_hash("Admin123!"),
            is_superuser=True
        )
        
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        
        # Criar API Key para o administrador
        api_key = APIKey(
            user_id=admin_user.id,
            name="Chave Administrativa"
        )
        db.add(api_key)
        db.commit()
        
        print("=" * 50)
        print("✅ USUÁRIO ADMINISTRADOR CRIADO COM SUCESSO!")
        print("=" * 50)
        print(f"📧 Email: {admin_user.email}")
        print(f"👤 Username: {admin_user.username}")
        print(f"🔑 Senha inicial: Admin123!")
        print(f"🆔 ID do usuário: {admin_user.id}")
        print(f"🔐 API Key: {api_key.key}")
        print("=" * 50)
        print("\n⚠️  IMPORTANTE: Altere a senha após o primeiro login!")
        
        return admin_user
        
    except Exception as e:
        db.rollback()
        print(f"❌ Erro ao criar usuário administrador: {e}")
        import traceback
        traceback.print_exc()
        return None
    finally:
        db.close()

def create_demo_user():
    """Cria um usuário demo para testes"""
    db = SessionLocal()
    
    try:
        # Verificar se já existe usuário demo
        existing_demo = db.query(User).filter(User.email == "demo@bengo.com").first()
        if existing_demo:
            print("Usuário demo já existe!")
            return existing_demo
        
        # Criar usuário demo
        demo_user = User(
            email="demo@bengo.com",
            username="demo",
            full_name="Usuário Demo",
            hashed_password=get_password_hash("Demo123!")
        )
        
        db.add(demo_user)
        db.commit()
        db.refresh(demo_user)
        
        # Criar API Key para o usuário demo
        api_key = APIKey(
            user_id=demo_user.id,
            name="Chave Demo"
        )
        db.add(api_key)
        db.commit()
        
        print("=" * 50)
        print("✅ USUÁRIO DEMO CRIADO COM SUCESSO!")
        print("=" * 50)
        print(f"📧 Email: {demo_user.email}")
        print(f"👤 Username: {demo_user.username}")
        print(f"🔑 Senha: Demo123!")
        print(f"🆔 ID do usuário: {demo_user.id}")
        print(f"🔐 API Key: {api_key.key}")
        print("=" * 50)
        
        return demo_user
        
    except Exception as e:
        db.rollback()
        print(f"❌ Erro ao criar usuário demo: {e}")
        import traceback
        traceback.print_exc()
        return None
    finally:
        db.close()

if __name__ == "__main__":
    print("🚀 Inicializando banco de dados do BenGo...")
    print("-" * 50)
    
    # Criar tabelas se não existirem
    create_tables()
    
    print("\n" + "-" * 50)
    print("👑 Criando usuário administrador...")
    print("-" * 50)
    
    # Criar usuário administrador
    admin = create_admin_user()
    
    print("\n" + "-" * 50)
    print("🧪 Criando usuário demo...")
    print("-" * 50)
    
    # Criar usuário demo
    demo = create_demo_user()
    
    print("\n" + "=" * 50)
    print("🎉 INICIALIZAÇÃO COMPLETA!")
    print("=" * 50)
    print("\n📋 Credenciais criadas:")
    print("   - Admin: admin@bengo.com / Admin123!")
    print("   - Demo: demo@bengo.com / Demo123!")
    print("\n⚠️  Lembre-se de alterar as senhas após o primeiro login!")

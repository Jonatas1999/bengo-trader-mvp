# Configurações da API
API_V1_STR = "/api/v1"
PROJECT_NAME = "BenGo Trading Platform"

# Database
DATABASE_URL = "sqlite:///./bengo.db"

# Security
SECRET_KEY = "your-super-secret-key-change-this-in-production-2024"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 1440  # 24 horas

# CORS
BACKEND_CORS_ORIGINS = ["http://localhost:8080", "http://127.0.0.1:8080", "http://localhost:8000"]

# API Keys
API_KEY_HEADER = "X-API-Key"

# Para compatibilidade
class Settings:
    DATABASE_URL = DATABASE_URL
    SECRET_KEY = SECRET_KEY
    ALGORITHM = ALGORITHM
    ACCESS_TOKEN_EXPIRE_MINUTES = ACCESS_TOKEN_EXPIRE_MINUTES

settings = Settings()

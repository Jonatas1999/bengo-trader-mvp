# Configurações da API BenGo
API_BASE_URL = "http://localhost:8000"
API_EMAIL = "demo@bengo.com"
API_PASSWORD = "Demo123!"
API_KEY = "8138919d-3977-424f-a3bb-d3cd757c89b2"  # API Key do usuário demo

# Configurações do robô
ROBOT_NAME = "BengoTrader_Simple"
ROBOT_VERSION = "1.0.0"
SEND_TRADES_TO_API = True
SEND_LOGS_TO_API = True

# Configurações do trading
DEFAULT_SYMBOL = "BTC/USDT"
DEFAULT_QUANTITY = 0.01
DEFAULT_DIRECTION = "BUY"

# Configurações de logging
LOG_LEVEL = "INFO"
LOG_TO_FILE = True
LOG_FILE_PATH = "bot/logs/bot.log"

# Configurações de reconexão
MAX_RECONNECTION_ATTEMPTS = 3
RECONNECTION_DELAY = 5  # segundos

# WebSocket configuration (para logs em tempo real)
WS_ENABLED = True
WS_URL = "ws://localhost:8000/ws"

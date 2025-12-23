#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
⚙️ CONFIGURAÇÕES ADAPTADAS - INTEGRAÇÃO API BENGO
🎯 Configurações originais + integração API
"""

# ===========================================================================
# 🔗 CONFIGURAÇÕES API BENGO
# ===========================================================================
API_BASE_URL = "http://localhost:8000"
API_EMAIL = "demo@bengo.com"
API_PASSWORD = "Demo123!"
API_KEY = "8138919d-3977-424f-a3bb-d3cd757c89b2"

# Modo de integração
SEND_TRADES_TO_API = True
SEND_LOGS_TO_API = True
ROBOT_NAME = "BengoTrader_Integrated"
ROBOT_VERSION = "2.0.0"

# ===========================================================================
# 📁 CAMINHOS DO SISTEMA (ORIGINAIS)
# ===========================================================================
ARQUIVO_SINAIS_MT4 = "C:/Users/Benjamim/AppData/Roaming/MetaQuotes/Terminal/Common/Files/bengo_simple.txt"
PASTA_LOGS = "logs"

# ===========================================================================
# 🔑 CONFIGURAÇÕES DERIV (ORIGINAIS)
# ===========================================================================
TOKEN_DEMO = "keVw2jaa7Jm66tA"
TOKEN_REAL = ""
APP_ID_DEMO = "1089"
APP_ID_REAL = "37269"
URL_WEBSOCKET = "wss://ws.binaryws.com/websockets/v3"

# ===========================================================================
# ⚙️ CONFIGURAÇÕES DE TRADING (ORIGINAIS)
# ===========================================================================
VALOR_OPERACAO = 2.00
EXPIRACAO_TICKS = 5
EXPIRACAO_MINUTOS = 1
TIPO_EXPIRACAO = "minutes"

# ===========================================================================
# ⏱️ CONFIGURAÇÕES DE TEMPO (ORIGINAIS)
# ===========================================================================
INTERVALO_VERIFICACAO = 1
TIMEOUT_CONEXAO = 10

# ===========================================================================
# 🎯 MODO DE OPERAÇÃO (ORIGINAIS)
# ===========================================================================
MODO_CONTA = "demo"
LOGS_DETALHADOS = True
MOSTRAR_CONSOLE = True

# ===========================================================================
# 📊 CONFIGURAÇÕES DE SEGURANÇA (ORIGINAIS)
# ===========================================================================
VERIFICAR_ARQUIVO = True
MAX_TENTATIVAS = 3

# ===========================================================================
# 🧪 FUNÇÃO PARA MOSTRAR CONFIGURAÇÕES
# ===========================================================================
def mostrar_config():
    """Mostra todas as configurações do sistema"""
    print("\n" + "="*60)
    print("⚙️ CONFIGURAÇÕES BENGOTRADER INTEGRADO")
    print("="*60)
    
    print(f"📁 Arquivo MT4: {ARQUIVO_SINAIS_MT4}")
    print(f"💰 Valor operação: {VALOR_OPERACAO}")
    print(f"⏱️  Expiração: {EXPIRACAO_TICKS} ticks")
    print(f"🔗 Modo conta: {MODO_CONTA}")
    print(f"🌐 API BenGo: {'CONECTADA' if SEND_TRADES_TO_API else 'DESCONECTADA'}")
    print(f"📊 Logs API: {'ATIVADO' if SEND_LOGS_TO_API else 'DESATIVADO'}")
    print("="*60)

if __name__ == "__main__":
    mostrar_config()

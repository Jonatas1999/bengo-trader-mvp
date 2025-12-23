#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
⚙️ CONFIGURAÇÕES SIMPLES DO BENGOTRADER
🎯 MODO CONTROLADO - APENAS O ESSENCIAL
💖 Por: Benjamim & Vitoria
"""

# ===========================================================================
# 📁 CAMINHOS DO SISTEMA
# ===========================================================================

# ⭐ ARQUIVO ONDE O MT4 ESCREVE OS SINAIS
# (MESMO DO SEU POWERShell)
ARQUIVO_SINAIS_MT4 = "C:/Users/Benjamim/AppData/Roaming/MetaQuotes/Terminal/Common/Files/bengo_simple.txt"

# ⭐ PASTA DE LOGS
PASTA_LOGS = "logs"

# ===========================================================================
# 🔑 CONFIGURAÇÕES DERIV
# ===========================================================================

# ⭐ TOKEN DA CONTA DEMO (PARA TESTES)
TOKEN_DEMO = "keVw2jaa7Jm66tA"

# ⭐ TOKEN DA CONTA REAL (VOCÊ COLOCA O SEU DEPOIS)
TOKEN_REAL = ""

# ⭐ APP IDs DA DERIV
APP_ID_DEMO = "1089"
APP_ID_REAL = "37269"

# ⭐ URL DA WEBSOCKET
URL_WEBSOCKET = "wss://ws.binaryws.com/websockets/v3"

# ===========================================================================
# ⚙️ CONFIGURAÇÕES DE TRADING
# ===========================================================================

# ⭐ VALOR FIXO DAS OPERAÇÕES (EM DÓLARES)
VALOR_OPERACAO = 2.00

# ⭐ TEMPO DE EXPIRAÇÃO (PADRÃO: 5 TICKS)
EXPIRACAO_TICKS = 5

# ⭐ TEMPO DE EXPIRAÇÃO EM MINUTOS (SE QUISER USAR MINUTOS)
EXPIRACAO_MINUTOS = 1

# ⭐ USAR TICKS OU MINUTOS? ("ticks" ou "minutes")
TIPO_EXPIRACAO = "minutes"

# ===========================================================================
# ⏱️ CONFIGURAÇÕES DE TEMPO
# ===========================================================================

# ⭐ QUANTOS SEGUNDOS ENTRE VERIFICAÇÕES DO ARQUIVO MT4
INTERVALO_VERIFICACAO = 1  # 1 segundo

# ⭐ TIMEOUT PARA CONEXÃO (SEGUNDOS)
TIMEOUT_CONEXAO = 10

# ===========================================================================
# 🎯 MODO DE OPERAÇÃO
# ===========================================================================

# ⭐ MODO DE CONTA: "demo" ou "real"
MODO_CONTA = "demo"

# ⭐ ATIVAR LOGS DETALHADOS?
LOGS_DETALHADOS = True

# ⭐ MOSTRAR INFORMAÇÕES NO CONSOLE?
MOSTRAR_CONSOLE = True

# ===========================================================================
# 📊 CONFIGURAÇÕES DE SEGURANÇA (MÍNIMAS)
# ===========================================================================

# ⭐ VERIFICAR SE ARQUIVO EXISTE ANTES DE LER
VERIFICAR_ARQUIVO = True

# ⭐ NÚMERO MÁXIMO DE TENTATIVAS DE CONEXÃO
MAX_TENTATIVAS = 3

# ===========================================================================
# 🧪 FUNÇÃO PARA MOSTRAR CONFIGURAÇÕES
# ===========================================================================
def mostrar_config():
    """Mostra todas as configurações do sistema"""
    print("\n" + "="*60)
    print("⚙️ CONFIGURAÇÕES DO BENGOTRADER SIMPLES")
    print("="*60)
    
    print(f"📁 Arquivo MT4: {ARQUIVO_SINAIS_MT4}")
    print(f"💰 Valor operação: ")
    print(f"⏱️  Expiração: {EXPIRACAO_TICKS} ticks")
    print(f"🔗 Modo conta: {MODO_CONTA}")
    
    if MODO_CONTA == "demo":
        print(f"🔑 Token: {TOKEN_DEMO[:8]}... (demo)")
    else:
        print(f"🔑 Token: {TOKEN_REAL[:8]}... (real)")
    
    print(f"📊 Logs: {'ATIVADO' if LOGS_DETALHADOS else 'DESATIVADO'}")
    print("="*60)

# ===========================================================================
# 🧪 TESTE (EXECUTAR DIRETO)
# ===========================================================================
if __name__ == "__main__":
    mostrar_config()
    print("\n✅ Configurações carregadas com sucesso!")

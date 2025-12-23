#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎯 BENGOTRADER TESTE - APENAS DASHBOARD
⚡ Testa apenas a integração com dashboard (sem Deriv)
💖 Para verificar se trades aparecem no dashboard
"""

import os
import sys
import time
from datetime import datetime

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# ============================================================================
# 🔗 INTEGRAÇÃO API BENGO
# ============================================================================
try:
    integration_path = r"C:\Users\Benjamim\bengo-mvp\bot\integration"
    if integration_path not in sys.path:
        sys.path.append(integration_path)
    
    from api_integration import send_to_api, test_connection
    API_ENABLED = True
    print("✅ INTEGRAÇÃO API BENGO CARREGADA!")
    
    if test_connection():
        print("✅ CONEXÃO COM DASHBOARD: OK")
    else:
        print("⚠️  DASHBOARD NÃO DISPONÍVEL")
        API_ENABLED = False
    
except Exception as e:
    print(f"⚠️  Integração API não carregada: {e}")
    API_ENABLED = False

# ============================================================================
# 🎯 FUNÇÃO DE LOG
# ============================================================================
def log(mensagem, tipo="INFO"):
    timestamp = datetime.now().strftime("%H:%M:%S")
    if tipo == "SUCESSO":
        print(f"[{timestamp}] ✅ {mensagem}")
    elif tipo == "ERRO":
        print(f"[{timestamp}] ❌ {mensagem}")
    else:
        print(f"[{timestamp}] 📝 {mensagem}")

# ============================================================================
# 🤖 SISTEMA DE TESTE
# ============================================================================
def testar_dashboard():
    """Testa envio de trades para o dashboard"""
    
    print("\n" + "="*60)
    print("🧪 TESTANDO INTEGRAÇÃO COM DASHBOARD")
    print("="*60)
    print("📊 DASHBOARD: http://localhost:8000")
    print("💡 Abra no navegador e clique em 'Conectar'")
    print("="*60)
    
    if not API_ENABLED:
        print("❌ Integração API não disponível")
        return
    
    # Lista de trades de teste com diferentes símbolos
    trades_teste = [
        {
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'direcao': 'CALL',
            'par_mt4': 'V0501SD',
            'preco': '105.50',
            'forca': '95',
            'valor': '2.00',
            'tipo': 'M5'
        },
        {
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'direcao': 'PUT',
            'par_mt4': 'V1001SD',
            'preco': '98.20',
            'forca': '88',
            'valor': '2.00',
            'tipo': 'M5'
        },
        {
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'direcao': 'CALL',
            'par_mt4': 'EURUSD',
            'preco': '1.12345',
            'forca': '75',
            'valor': '2.00',
            'tipo': 'M1'
        },
        {
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'direcao': 'PUT',
            'par_mt4': 'BTCUSD',
            'preco': '51234.50',
            'forca': '82',
            'valor': '2.00',
            'tipo': 'M15'
        }
    ]
    
    print("\n🎯 ENVIANDO TRADES DE TESTE PARA DASHBOARD...")
    print("="*60)
    
    for i, trade in enumerate(trades_teste, 1):
        print(f"\n📊 Trade de teste {i}/4:")
        print(f"   Símbolo: {trade['par_mt4']}")
        print(f"   Direção: {trade['direcao']}")
        print(f"   Valor: ${trade['valor']}")
        
        # Enviar para API
        resultado = send_to_api(trade)
        
        if resultado:
            print(f"   ✅ ENVIADO! ID: {resultado.get('id', 'N/A')}")
        else:
            print(f"   ❌ FALHOU")
        
        # Aguardar 3 segundos entre trades
        if i < len(trades_teste):
            print("   ⏳ Aguardando 3 segundos...")
            time.sleep(3)
    
    print("\n" + "="*60)
    print("🎉 TESTE CONCLUÍDO!")
    print("="*60)
    print("\n📋 O QUE FAZER AGORA:")
    print("   1. Abra http://localhost:8000")
    print("   2. Clique em 'Conectar'")
    print("   3. Você deve ver os 4 trades de teste!")
    print("   4. Teste com MT4 real depois")
    print("\n💝 Por: Benjamim & Vitoria - CASAL ABENÇOADO!")
    print("="*60)

if __name__ == "__main__":
    testar_dashboard()


#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔗 API INTEGRATION PARA BENGOTRADER
🎯 Envia trades para dashboard em tempo real
💖 Por: Benjamim & Vitoria
"""

import requests
import json
from typing import Dict, Any, Optional

# Configurações da API
API_BASE_URL = "http://localhost:8000"
API_KEY = "8138919d-3977-424f-a3bb-d3cd757c89b2"

def send_to_api(signal_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Envia dados do trade para a API do dashboard
    
    Args:
        signal_data: Dicionário com dados do sinal do MT4
        
    Returns:
        Resposta da API ou None em caso de erro
    """
    try:
        # Converter dados do sinal MT4 para formato da API
        api_data = {
            "symbol": signal_data.get("par_mt4", "BTC/USDT"),
            "direction": "BUY" if signal_data.get("direcao", "").upper() == "CALL" else "SELL",
            "entry_price": float(signal_data.get("preco", 0)),
            "quantity": float(signal_data.get("valor", 2.0))
        }
        
        # Usar endpoint SIMPLES (que sabemos que funciona)
        url = f"{API_BASE_URL}/api/v1/trades/"
        
        print(f"📤 Enviando trade para API: {api_data}")
        
        # Enviar requisição
        response = requests.post(url, json=api_data, timeout=5)
        
        if response.status_code in [200, 201]:
            result = response.json()
            print(f"✅ Trade enviado com sucesso! ID: {result.get('trade', {}).get('id', 'N/A')}")
            return result
        else:
            print(f"❌ Erro na API: {response.status_code} - {response.text}")
            return None
            
    except Exception as e:
        print(f"⚠️  Erro ao enviar para API: {e}")
        return None

def test_connection() -> bool:
    """Testa conexão com a API"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        if response.status_code in [200, 201]:
            print(f"✅ API conectada: {response.json()}")
            return True
        else:
            print(f"❌ API offline: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Erro de conexão: {e}")
        return False

def show_available_symbols():
    """Mostra símbolos disponíveis para trading"""
    symbols = [
        "BTC/USDT", "ETH/USDT", "EUR/USD", "GBP/USD", "USD/JPY",
        "V50_1S", "V75_1S", "V100_1S", "J10_1T", "J25_1T"
    ]
    
    print("\n🎯 SÍMBOLOS DISPONÍVEIS:")
    print("="*40)
    for symbol in symbols:
        print(f"  • {symbol}")
    print("="*40)

if __name__ == "__main__":
    # Teste rápido
    print("🧪 TESTANDO API INTEGRATION...")
    
    if test_connection():
        print("\n✅ Conexão OK! Pronto para enviar trades.")
    else:
        print("\n❌ Falha na conexão. Verifique se o servidor está rodando.")




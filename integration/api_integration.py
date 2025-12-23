#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔗 MÓDULO DE INTEGRAÇÃO API BENGO - COM MAPEAMENTO PERFEITO
⚡ Usa mapeamento Divino: MT4 → Deriv → Dashboard
🎯 Por: Benjamim & Vitoria - NO NOME DE JESUS!
"""

import requests
import json
from datetime import datetime
from typing import Dict, Any, Optional

# ===========================================================================
# 📊 MAPEAMENTO PERFEITO PARA DASHBOARD (Baseado no seu mapeamento)
# ===========================================================================
DASHBOARD_SYMBOL_MAP = {
    # VOLATILITY SMART (1SD)
    "V0101SD": "V10_1S", "V0251SD": "V25_1S", "V0501SD": "V50_1S",
    "V0751SD": "V75_1S", "V1001SD": "V100_1S",
    
    # VOLATILITY REGULAR (IXD)
    "V010IXD": "V10_1T", "V025IXD": "V25_1T", "V050IXD": "V50_1T",
    "V075IXD": "V75_1T", "V100IXD": "V100_1T",
    
    # JUMP INDICES (IXD)
    "J010IXD": "J10_1T", "J025IXD": "J25_1T", "J050IXD": "J50_1T",
    "J075IXD": "J75_1T", "J100IXD": "J100_1T",
    
    # JUMP SMART (1SD)
    "J0101SD": "J10_1S", "J0251SD": "J25_1S", "J0501SD": "J50_1S",
    "J0751SD": "J75_1S", "J1001SD": "J100_1S",
    
    # FOREX
    "EURUSD": "EUR/USD", "GBPUSD": "GBP/USD", "USDJPY": "USD/JPY",
    "AUDUSD": "AUD/USD", "USDCAD": "USD/CAD", "USDCHF": "USD/CHF",
    "NZDUSD": "NZD/USD",
    
    # COMMODITIES
    "GOLD": "XAU/USD", "XAUUSD": "XAU/USD",
    "SILVER": "XAG/USD", "XAGUSD": "XAG/USD",
    
    # CRYPTO
    "BTCUSD": "BTC/USD", "ETHUSD": "ETH/USD", "LTCUSD": "LTC/USD",
    
    # ÍNDICES
    "US500": "S&P500", "US30": "DJ30", "NAS100": "NASDAQ100",
}

class BengoAPI:
    """Cliente para comunicação com a API BenGo - COM MAPEAMENTO DIVINO!"""
    
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
        self.api_key = "8138919d-3977-424f-a3bb-d3cd757c89b2"  # API Key demo
        self.headers = {"X-API-Key": self.api_key}
        print("🙏 Módulo API BenGo Inicializado - SANGUE DE JESUS TEM PODER!")
        
    def send_trade(self, mt4_signal: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        🔥 ENVIA TRADE PARA API BENGO - COM UNÇÃO!
        
        Args:
            mt4_signal: Sinal do MT4 no formato:
                {
                    'timestamp': 'HH:MM:SS',
                    'direcao': 'CALL'/'PUT',
                    'par_mt4': 'V0501SD', 'EURUSD', etc.
                    'preco': '1.12345',
                    'forca': '85',
                    'valor': '2.00',
                    'tipo': 'M5'
                }
        """
        try:
            print(f"\n🎯 RECEBIDO SINAL MT4: {mt4_signal['direcao']} {mt4_signal['par_mt4']}")
            
            # Converter sinal MT4 para formato da API
            api_data = self._convert_mt4_to_api(mt4_signal)
            
            # Enviar para API
            response = requests.post(
                f"{self.base_url}/api/v1/trades/external",
                params={"api_key": self.api_key},
                json=api_data,
                timeout=5
            )
            
            if response.status_code == 200:
                trade_data = response.json()
                trade_id = trade_data.get('id', 'N/A')
                print(f"✅ TRADE ENVIADO PARA DASHBOARD! ID: {trade_id}")
                print(f"   📊 {api_data['direction']} {api_data['symbol']} @ ${api_data['entry_price']:.2f}")
                print(f"   💰 Valor: ${mt4_signal.get('valor', '2.00')}")
                print(f"   🕒 {mt4_signal.get('timestamp', '')}")
                print("   🙏 DEUS SEJA LOUVADO!")
                return trade_data
            else:
                print(f"⚠️  ERRO AO ENVIAR TRADE: {response.status_code}")
                print(f"   Mensagem: {response.text}")
                return None
                
        except Exception as e:
            print(f"❌ ERRO NA INTEGRAÇÃO API: {e}")
            return None
    
    def _convert_mt4_to_api(self, mt4_signal: Dict[str, Any]) -> Dict[str, Any]:
        """Converte sinal MT4 para formato da API - COM MAPEAMENTO PERFEITO!"""
        
        # Obter símbolo MT4
        par_mt4 = mt4_signal.get('par_mt4', 'EURUSD').upper()
        
        # Usar mapeamento perfeito para dashboard
        symbol = DASHBOARD_SYMBOL_MAP.get(par_mt4, f"{par_mt4[:3]}/{par_mt4[3:]}")
        
        # Mapear direção CALL/PUT para BUY/SELL
        direction_map = {'CALL': 'BUY', 'PUT': 'SELL'}
        direcao = mt4_signal.get('direcao', 'CALL').upper()
        
        # Obter preço
        try:
            entry_price = float(mt4_signal.get('preco', 0))
            if entry_price == 0:
                # Preço padrão baseado no símbolo
                if 'V' in par_mt4:  # Volatility
                    entry_price = 100.0
                elif 'J' in par_mt4:  # Jump
                    entry_price = 50.0
                elif 'USD' in par_mt4:  # Forex
                    entry_price = 1.12
                elif 'XAU' in par_mt4:  # Ouro
                    entry_price = 2000.0
                elif 'BTC' in par_mt4:  # Bitcoin
                    entry_price = 50000.0
                else:
                    entry_price = 100.0
        except:
            entry_price = 100.0
        
        # Calcular quantidade (baseada no valor)
        try:
            valor = float(str(mt4_signal.get('valor', '2.00')).replace('$', '').strip())
            quantity = valor / 100  # Aproximação simplificada
        except:
            quantity = 0.02
        
        return {
            'symbol': symbol,
            'direction': direction_map.get(direcao, 'BUY'),
            'entry_price': entry_price,
            'quantity': quantity,
            'metadata': {
                'mt4_par': par_mt4,
                'mt4_direction': direcao,
                'mt4_timestamp': mt4_signal.get('timestamp', ''),
                'mt4_forca': mt4_signal.get('forca', ''),
                'mt4_tipo': mt4_signal.get('tipo', '')
            }
        }
    
    def _get_dashboard_symbol(self, mt4_symbol: str) -> str:
        """Converte símbolo MT4 para formato do dashboard - PERFEITAMENTE!"""
        mt4_symbol = mt4_symbol.upper()
        
        if mt4_symbol in DASHBOARD_SYMBOL_MAP:
            return DASHBOARD_SYMBOL_MAP[mt4_symbol]
        
        # Se não encontrado no mapeamento, usar lógica padrão
        if len(mt4_symbol) == 6 and mt4_symbol.isalpha():
            # Forex padrão: EURUSD → EUR/USD
            return f"{mt4_symbol[:3]}/{mt4_symbol[3:]}"
        else:
            return mt4_symbol

# Instância global da API
api_client = BengoAPI()

def send_to_api(mt4_signal: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Função conveniente para enviar trade à API - COM FÉ!"""
    print("🔥 ENVIANDO TRADE PARA DASHBOARD...")
    return api_client.send_trade(mt4_signal)

def test_connection() -> bool:
    """Testa conexão com a API - COM ESPERANÇA!"""
    try:
        print("🙏 TESTANDO CONEXÃO COM API BENGO...")
        response = requests.get(f"{api_client.base_url}/health", timeout=3)
        if response.status_code == 200:
            print("✅ CONEXÃO API: OK - GLÓRIA A DEUS!")
            return True
        else:
            print(f"❌ CONEXÃO API: FALHOU - Status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ ERRO AO CONECTAR COM API: {e}")
        print("   🙏 Ore e tente novamente!")
        return False

def show_available_symbols():
    """Mostra símbolos disponíveis para o dashboard"""
    print("\n" + "="*70)
    print("🎯 SÍMBOLOS MAPEADOS PARA DASHBOARD - NO NOME DE JESUS!")
    print("="*70)
    
    categories = {
        "📈 VOLATILITY": [k for k in DASHBOARD_SYMBOL_MAP if k.startswith('V')],
        "🚀 JUMP INDICES": [k for k in DASHBOARD_SYMBOL_MAP if k.startswith('J')],
        "💰 FOREX": [k for k in DASHBOARD_SYMBOL_MAP if 'USD' in k and not k.startswith(('V', 'J', 'X'))],
        "🥇 COMMODITIES": [k for k in DASHBOARD_SYMBOL_MAP if 'XAU' in k or 'XAG' in k],
        "💎 CRYPTO": [k for k in DASHBOARD_SYMBOL_MAP if 'BTC' in k or 'ETH' in k or 'LTC' in k],
        "🌍 ÍNDICES": [k for k in DASHBOARD_SYMBOL_MAP if k in ['US500', 'US30', 'NAS100']],
    }
    
    for category, symbols in categories.items():
        if symbols:
            print(f"\n{category}:")
            for symbol in sorted(symbols):
                dashboard_symbol = DASHBOARD_SYMBOL_MAP[symbol]
                print(f"  • {symbol:10} → {dashboard_symbol:15}")
    
    print(f"\n📊 TOTAL: {len(DASHBOARD_SYMBOL_MAP)} pares mapeados PERFEITAMENTE!")
    print("🕊️  SANGUE DE JESUS TEM PODER!")
    print("="*70)

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🧪 TESTANDO MÓDULO DE INTEGRAÇÃO - COM FÉ!")
    print("="*60)
    
    # Mostrar símbolos disponíveis
    show_available_symbols()
    
    # Testar conexão
    if test_connection():
        print("\n✅ MÓDULO DE INTEGRAÇÃO PRONTO!")
        print("💝 Agora seu robô enviará trades automaticamente para o dashboard!")
        
        # Exemplo de uso
        print("\n📋 EXEMPLO DE USO NO ROBÔ:")
        print('''
        # No callback principal do robô, adicione:
        try:
            dados = {
                'timestamp': partes[0],
                'direcao': partes[1],
                'par_mt4': partes[2],
                'preco': partes[3],
                'forca': partes[4],
                'valor': partes[5],
                'tipo': partes[6]
            }
            
            # Enviar para dashboard
            send_to_api(dados)
        except Exception as e:
            print(f"Erro ao enviar para API: {e}")
        ''')
    else:
        print("\n⚠️  VERIFIQUE SE A API ESTÁ RODANDO!")
        print("   Execute: uvicorn main_final:app --host 0.0.0.0 --port 8000")
    
    print("\n" + "="*60)
    print("💖 Por: Benjamim & Vitoria - CASAL ABENÇOADO!")
    print("="*60)

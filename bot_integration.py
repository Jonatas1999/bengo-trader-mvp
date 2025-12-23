#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔥 BENGOTRADER + API INTEGRATION
⚡ Integra o robô bengo_definitivo.py com a API BenGo
🎯 Envia trades e logs para o dashboard em tempo real
"""

import os
import sys
import time
import json
import threading
from datetime import datetime
from typing import Dict, Any, Optional

# Adicionar diretório atual ao path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Importar nosso cliente API
from api_client import BengoAPIClient, create_trade_from_deriv_signal, close_trade_on_exit
from config import *

# ============================================================================
# 🎯 LOGGER INTEGRADO COM API
# ============================================================================
class APILogger:
    """Logger que envia logs para a API"""
    
    def __init__(self, api_client: BengoAPIClient):
        self.api_client = api_client
        self.enabled = SEND_LOGS_TO_API
        
    def info(self, message: str, source: str = "bengo_trader"):
        """Log de informação"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] 📝 {message}")
        
        if self.enabled:
            self.api_client.send_log(message, "INFO", source)
    
    def success(self, message: str, source: str = "bengo_trader"):
        """Log de sucesso"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] ✅ {message}")
        
        if self.enabled:
            self.api_client.send_log(message, "SUCCESS", source)
    
    def error(self, message: str, source: str = "bengo_trader"):
        """Log de erro"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] ❌ {message}")
        
        if self.enabled:
            self.api_client.send_log(message, "ERROR", source)
    
    def warning(self, message: str, source: str = "bengo_trader"):
        """Log de alerta"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] ⚠️  {message}")
        
        if self.enabled:
            self.api_client.send_log(message, "WARNING", source)
    
    def trade(self, message: str, source: str = "bengo_trader"):
        """Log de negócio"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] 💰 {message}")
        
        if self.enabled:
            self.api_client.send_log(message, "TRADE", source)

# ============================================================================
# 🔗 ADAPTADOR DERIV + API
# ============================================================================
class DerivAPIIntegration:
    """Integração entre Deriv e API BenGo"""
    
    def __init__(self):
        self.api_client = BengoAPIClient(API_BASE_URL)
        self.logger = APILogger(self.api_client)
        
        # Status da integração
        self.integration_enabled = SEND_TRADES_TO_API
        self.api_connected = False
        
        # Cache de trades locais para API
        self.pending_trades = []
        
        self.logger.info("Inicializando integração Deriv + API BenGo...")
    
    def connect_to_api(self) -> bool:
        """Conecta com a API BenGo"""
        try:
            self.logger.info("Conectando com API BenGo...")
            
            # Tentar login com API Key (mais seguro para integração)
            if API_KEY:
                self.api_connected = self.api_client.login_with_api_key(API_KEY)
            else:
                # Fallback para login com email/senha
                self.api_connected = self.api_client.login(API_EMAIL, API_PASSWORD)
            
            if self.api_connected:
                self.logger.success("✅ Conectado com API BenGo!")
                
                # Testar criação de trade
                self._test_api_connection()
                return True
            else:
                self.logger.error("❌ Falha ao conectar com API BenGo")
                return False
                
        except Exception as e:
            self.logger.error(f"Erro ao conectar com API: {e}")
            return False
    
    def _test_api_connection(self):
        """Testa a conexão com a API"""
        try:
            # Testar criação de trade de teste
            test_trade = self.api_client.create_trade(
                symbol="TEST/USD",
                direction="BUY",
                entry_price=100.00,
                quantity=0.001
            )
            
            if test_trade:
                self.logger.success("Teste de conexão API: OK!")
            else:
                self.logger.warning("Teste de conexão API: Falhou, mas continuando...")
                
        except Exception as e:
            self.logger.warning(f"Teste de conexão API falhou: {e}")
    
    def process_signal(self, signal_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Processa sinal do MT4 e envia para API
        
        Args:
            signal_data: Dados do sinal do MT4 no formato:
                {
                    'timestamp': '2024-01-15 14:30:00',
                    'direcao': 'CALL',  # ou 'PUT'
                    'par_mt4': 'EURUSD',
                    'preco': '1.12345',
                    'forca': '80',
                    'valor': '2.00',
                    'tipo': 'M5'
                }
        """
        try:
            if not self.integration_enabled or not self.api_connected:
                self.logger.warning("Integração API desativada ou não conectada")
                return None
            
            # Converter sinal MT4 para formato da API
            api_signal = self._convert_mt4_to_api_signal(signal_data)
            
            # Enviar log do sinal recebido
            self.logger.trade(
                f"Sinal recebido: {api_signal['direction']} {api_signal['symbol']} @ ${api_signal.get('entry_price', 0):.2f}",
                source="mt4_signal"
            )
            
            # Criar trade na API
            trade = create_trade_from_deriv_signal(self.api_client, api_signal)
            
            if trade:
                trade_id = trade.get('id')
                self.logger.success(
                    f"Trade enviado para API: ID {trade_id}",
                    source="api_integration"
                )
                
                # Armazenar trade pendente para fechamento futuro
                self._store_pending_trade(trade_id, api_signal)
                
                return trade
            else:
                self.logger.error("Falha ao enviar trade para API")
                return None
                
        except Exception as e:
            self.logger.error(f"Erro ao processar sinal: {e}")
            return None
    
    def _convert_mt4_to_api_signal(self, mt4_signal: Dict[str, Any]) -> Dict[str, Any]:
        """Converte sinal do MT4 para formato da API"""
        
        # Mapear direção CALL/PUT para BUY/SELL
        direction_map = {
            'CALL': 'BUY',
            'PUT': 'SELL',
            'BUY': 'BUY',
            'SELL': 'SELL'
        }
        
        direcao_mt4 = mt4_signal.get('direcao', '').upper()
        direcao_api = direction_map.get(direcao_mt4, 'BUY')
        
        # Converter par MT4 para símbolo padrão
        par_mt4 = mt4_signal.get('par_mt4', 'EURUSD')
        symbol = self._convert_mt4_symbol(par_mt4)
        
        # Obter preço de entrada
        try:
            entry_price = float(mt4_signal.get('preco', 0))
        except:
            entry_price = 0
        
        # Obter quantidade/valor
        try:
            valor_str = mt4_signal.get('valor', '2.00').replace('$', '').strip()
            quantity = float(valor_str) / 100  # Converter para quantidade aproximada
        except:
            quantity = DEFAULT_QUANTITY
        
        return {
            'symbol': symbol,
            'direction': direcao_api,
            'entry_price': entry_price if entry_price > 0 else 0,
            'quantity': quantity,
            'source': 'mt4',
            'mt4_data': mt4_signal
        }
    
    def _convert_mt4_symbol(self, mt4_symbol: str) -> str:
        """Converte símbolo MT4 para formato padrão"""
        symbol_map = {
            'EURUSD': 'EUR/USD',
            'GBPUSD': 'GBP/USD',
            'USDJPY': 'USD/JPY',
            'USDCHF': 'USD/CHF',
            'AUDUSD': 'AUD/USD',
            'USDCAD': 'USD/CAD',
            'BTCUSD': 'BTC/USD',
            'ETHUSD': 'ETH/USD',
            'XAUUSD': 'XAU/USD',  # Ouro
            'XAGUSD': 'XAG/USD',  # Prata
        }
        
        return symbol_map.get(mt4_symbol.upper(), f"{mt4_symbol[:3]}/{mt4_symbol[3:]}")
    
    def _store_pending_trade(self, trade_id: int, signal_data: Dict[str, Any]):
        """Armazena trade pendente para fechamento futuro"""
        pending_trade = {
            'trade_id': trade_id,
            'signal_data': signal_data,
            'created_at': datetime.now().isoformat(),
            'status': 'OPEN'
        }
        
        self.pending_trades.append(pending_trade)
        
        # Manter apenas últimos 100 trades
        if len(self.pending_trades) > 100:
            self.pending_trades = self.pending_trades[-100:]
    
    def close_trade(self, trade_id: int, exit_price: float, result: str = None) -> Optional[Dict[str, Any]]:
        """Fecha um trade na API"""
        try:
            if not self.api_connected:
                return None
            
            trade = close_trade_on_exit(self.api_client, trade_id, exit_price, result)
            
            if trade:
                # Atualizar status no cache local
                for pending in self.pending_trades:
                    if pending['trade_id'] == trade_id:
                        pending['status'] = 'CLOSED'
                        pending['closed_at'] = datetime.now().isoformat()
                        break
                
                self.logger.success(f"Trade fechado na API: ID {trade_id}")
            
            return trade
            
        except Exception as e:
            self.logger.error(f"Erro ao fechar trade: {e}")
            return None
    
    def get_trade_stats(self) -> Optional[Dict[str, Any]]:
        """Obtém estatísticas de trades da API"""
        try:
            if not self.api_connected:
                return None
            
            return self.api_client.get_trade_stats()
            
        except Exception as e:
            self.logger.error(f"Erro ao obter estatísticas: {e}")
            return None
    
    def monitor_api_connection(self):
        """Monitora e mantém conexão com a API"""
        def monitor_thread():
            while True:
                try:
                    if not self.api_connected and self.integration_enabled:
                        self.logger.warning("Conexão API perdida, tentando reconectar...")
                        self.connect_to_api()
                    
                    time.sleep(30)  # Verificar a cada 30 segundos
                    
                except Exception as e:
                    self.logger.error(f"Erro no monitor de conexão: {e}")
                    time.sleep(60)
        
        # Iniciar thread de monitoramento
        thread = threading.Thread(target=monitor_thread, daemon=True)
        thread.start()
        
        self.logger.info("Monitor de conexão API iniciado")
    
    def disable_integration(self):
        """Desativa integração com API"""
        self.integration_enabled = False
        self.logger.warning("Integração com API DESATIVADA")
    
    def enable_integration(self):
        """Ativa integração com API"""
        self.integration_enabled = True
        self.connect_to_api()
        self.logger.success("Integração com API ATIVADA")

# ============================================================================
# 🚀 INTEGRAÇÃO COM bengo_definitivo.py
# ============================================================================
def integrate_with_bengo_definitivo():
    """
    Função principal para integrar com o robô existente.
    
    Modo de uso no bengo_definitivo.py:
    
    1. Adicionar import no início do arquivo:
       from bot_integration import DerivAPIIntegration
    
    2. Criar instância após conectar com Deriv:
       api_integration = DerivAPIIntegration()
       api_integration.connect_to_api()
       api_integration.monitor_api_connection()
    
    3. No callback principal, adicionar:
       api_integration.process_signal(dados_do_sinal)
    """
    
    print("\n" + "="*60)
    print("🔗 INTEGRAÇÃO BENGOTRADER + API BENGO")
    print("="*60)
    print("\n📋 INSTRUÇÕES DE INTEGRAÇÃO:")
    print("\n1. No arquivo bengo_definitivo.py, adicione:")
    print("   ```python")
    print("   # No início do arquivo (após outros imports):")
    print("   from bot_integration import DerivAPIIntegration")
    print("   ```")
    print("\n2. Na classe BengoTradeDefinitivo.__init__(), adicione:")
    print("   ```python")
    print("   self.api_integration = DerivAPIIntegration()")
    print("   ```")
    print("\n3. No método iniciar(), após conectar com Deriv:")
    print("   ```python")
    print("   # Conectar com API BenGo")
    print("   self.api_integration.connect_to_api()")
    print("   self.api_integration.monitor_api_connection()")
    print("   ```")
    print("\n4. No _callback_principal(), após processar sinal:")
    print("   ```python")
    print("   # Enviar sinal para API")
    print("   self.api_integration.process_signal(dados)")
    print("   ```")
    print("\n5. Opcional: Adicionar fechamento de trades:")
    print("   ```python")
    print("   # Quando trade for fechado na Deriv")
    print("   self.api_integration.close_trade(trade_id, exit_price, result)")
    print("   ```")
    print("="*60)
    
    return DerivAPIIntegration()

# ============================================================================
# 🧪 TESTE DA INTEGRAÇÃO
# ============================================================================
def test_integration():
    """Testa a integração com API"""
    print("\n🧪 Testando integração API BenGo...")
    
    integration = DerivAPIIntegration()
    
    # Testar conexão
    if integration.connect_to_api():
        print("✅ Conexão API: OK")
        
        # Testar processamento de sinal
        test_signal = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'direcao': 'CALL',
            'par_mt4': 'EURUSD',
            'preco': '1.12345',
            'forca': '80',
            'valor': '2.00',
            'tipo': 'M5'
        }
        
        print("\n📨 Enviando sinal de teste...")
        trade = integration.process_signal(test_signal)
        
        if trade:
            print(f"✅ Sinal processado: Trade ID {trade.get('id')}")
        else:
            print("❌ Falha ao processar sinal")
        
        # Testar estatísticas
        print("\n📊 Obtendo estatísticas...")
        stats = integration.get_trade_stats()
        
        if stats:
            print(f"✅ Estatísticas obtidas: {stats.get('total_trades', 0)} trades")
        else:
            print("⚠️  Não foi possível obter estatísticas")
        
        # Iniciar monitoramento
        integration.monitor_api_connection()
        
        print("\n🎉 Integração testada com sucesso!")
        print("   O robô agora enviará trades para o dashboard.")
        
        return True
    else:
        print("❌ Falha na integração com API")
        return False

# ============================================================================
# 🎯 EXECUÇÃO PRINCIPAL
# ============================================================================
if __name__ == "__main__":
    # Mostrar instruções de integração
    integrate_with_bengo_definitivo()
    
    print("\nDeseja testar a integração agora?")
    print("Digite 'test' para testar ou Enter para sair...")
    
    user_input = input("> ").strip().lower()
    
    if user_input == 'test':
        test_integration()
    
    print("\n💝 Integração pronta para uso!")
    print("   Deus abençoe seus trades! 🙏")

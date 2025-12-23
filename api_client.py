import requests
import json
import time
from datetime import datetime
import logging
from typing import Optional, Dict, Any

class BengoAPIClient:
    """Cliente para comunicação com a API do BenGo Trading Platform"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.api_v1_url = f"{base_url}/api/v1"
        self.session = requests.Session()
        
        # Configurar logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # Dados de autenticação
        self.token = None
        self.user_id = None
        
    def health_check(self) -> bool:
        """Verifica se a API está online"""
        try:
            response = self.session.get(f"{self.base_url}/health", timeout=5)
            return response.status_code == 200
        except Exception as e:
            self.logger.error(f"Health check failed: {e}")
            return False
    
    def login(self, email: str, password: str) -> bool:
        """Faz login na API"""
        try:
            url = f"{self.api_v1_url}/auth/login"
            data = {"email": email, "password": password}
            
            response = self.session.post(url, json=data, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                self.token = result.get("access_token")
                self.user_id = result.get("user", {}).get("id")
                
                # Configurar header de autorização
                self.session.headers.update({
                    "Authorization": f"Bearer {self.token}"
                })
                
                self.logger.info(f"Login successful! User ID: {self.user_id}")
                return True
            else:
                self.logger.error(f"Login failed: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            self.logger.error(f"Login error: {e}")
            return False
    
    def login_with_api_key(self, api_key: str) -> bool:
        """Faz login usando API Key (para integração de indicadores)"""
        try:
            url = f"{self.api_v1_url}/auth/verify-api-key"
            
            # Enviar api_key como query parameter
            response = self.session.post(url, params={"api_key": api_key}, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                self.user_id = result.get("user_id")
                
                # Para API Key, não temos token JWT, mas configuramos header específico
                self.session.headers.update({
                    "X-API-Key": api_key
                })
                
                self.logger.info(f"API Key login successful! User ID: {self.user_id}")
                return True
            else:
                self.logger.error(f"API Key login failed: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            self.logger.error(f"API Key login error: {e}")
            return False
    
    def create_trade(self, symbol: str, direction: str, entry_price: float, quantity: float) -> Optional[Dict[str, Any]]:
        """Cria um novo trade na plataforma"""
        try:
            url = f"{self.api_v1_url}/trades/"
            data = {
                "symbol": symbol,
                "direction": direction.upper(),
                "entry_price": entry_price,
                "quantity": quantity
            }
            
            response = self.session.post(url, json=data, timeout=10)
            
            if response.status_code == 201:
                trade = response.json()
                self.logger.info(f"Trade created: ID {trade.get('id')}")
                return trade
            else:
                self.logger.error(f"Trade creation failed: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            self.logger.error(f"Trade creation error: {e}")
            return None
    
    def create_trade_external(self, symbol: str, direction: str, entry_price: float, 
                             quantity: float, api_key: str) -> Optional[Dict[str, Any]]:
        """Cria um trade usando API Key (para desenvolvedores de indicadores)"""
        try:
            url = f"{self.api_v1_url}/trades/external"
            params = {"api_key": api_key}
            data = {
                "symbol": symbol,
                "direction": direction.upper(),
                "entry_price": entry_price,
                "quantity": quantity
            }
            
            response = self.session.post(url, params=params, json=data, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                self.logger.info(f"External trade created: {result.get('message')}")
                return result
            else:
                self.logger.error(f"External trade creation failed: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            self.logger.error(f"External trade creation error: {e}")
            return None
    
    def update_trade(self, trade_id: int, exit_price: float = None, 
                    status: str = None, result: str = None) -> Optional[Dict[str, Any]]:
        """Atualiza um trade existente (fechar trade)"""
        try:
            url = f"{self.api_v1_url}/trades/{trade_id}"
            data = {}
            
            if exit_price is not None:
                data["exit_price"] = exit_price
            if status:
                data["status"] = status
            if result:
                data["result"] = result
            
            response = self.session.put(url, json=data, timeout=10)
            
            if response.status_code == 200:
                trade = response.json()
                self.logger.info(f"Trade updated: ID {trade_id}")
                return trade
            else:
                self.logger.error(f"Trade update failed: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            self.logger.error(f"Trade update error: {e}")
            return None
    
    def get_user_trades(self, limit: int = 100) -> Optional[list]:
        """Obtém a lista de trades do usuário"""
        try:
            url = f"{self.api_v1_url}/trades/"
            params = {"limit": limit}
            
            response = self.session.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                trades = response.json()
                self.logger.info(f"Retrieved {len(trades)} trades")
                return trades
            else:
                self.logger.error(f"Get trades failed: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            self.logger.error(f"Get trades error: {e}")
            return None
    
    def get_trade_stats(self) -> Optional[Dict[str, Any]]:
        """Obtém estatísticas de trades do usuário"""
        try:
            url = f"{self.api_v1_url}/trades/stats/summary"
            
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 200:
                stats = response.json()
                self.logger.info(f"Trade stats retrieved")
                return stats
            else:
                self.logger.error(f"Get stats failed: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            self.logger.error(f"Get stats error: {e}")
            return None
    
    def send_log(self, message: str, level: str = "INFO", source: str = "bot"):
        """Envia um log para o dashboard"""
        try:
            # Usaremos WebSocket para logs em tempo real
            # Por enquanto, apenas log local
            log_entry = {
                "timestamp": datetime.now().isoformat(),
                "level": level,
                "source": source,
                "message": message
            }
            
            self.logger.info(f"Bot Log: {message}")
            
            # TODO: Implementar envio via WebSocket
            return log_entry
                
        except Exception as e:
            self.logger.error(f"Send log error: {e}")
            return None
    
    def test_connection(self) -> Dict[str, Any]:
        """Testa conexão com todas as partes do sistema"""
        results = {
            "api_health": False,
            "authentication": False,
            "trade_creation": False,
            "timestamp": datetime.now().isoformat()
        }
        
        # Testar health da API
        results["api_health"] = self.health_check()
        
        if results["api_health"]:
            self.logger.info("✅ API Health Check: PASSED")
        else:
            self.logger.error("❌ API Health Check: FAILED")
            return results
        
        # Testar com credenciais demo (se disponíveis)
        try:
            # Tentar login com usuário demo
            demo_login = self.login("demo@bengo.com", "Demo123!")
            results["authentication"] = demo_login
            
            if demo_login:
                self.logger.info("✅ Authentication Test: PASSED")
                
                # Testar criação de trade
                test_trade = self.create_trade(
                    symbol="BTC/USDT",
                    direction="BUY",
                    entry_price=50000.00,
                    quantity=0.01
                )
                results["trade_creation"] = test_trade is not None
                
                if results["trade_creation"]:
                    self.logger.info("✅ Trade Creation Test: PASSED")
                else:
                    self.logger.error("❌ Trade Creation Test: FAILED")
            else:
                self.logger.error("❌ Authentication Test: FAILED")
                
        except Exception as e:
            self.logger.error(f"Connection test error: {e}")
        
        return results
# Funções utilitárias para integração com o robô existente
def create_trade_from_deriv_signal(api_client: BengoAPIClient, 
                                  signal_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Processa sinal da Deriv e cria trade na API"""
    
    # Mapear dados do sinal da Deriv para o formato da API
    symbol = signal_data.get("symbol", "BTC/USDT")
    direction = signal_data.get("direction", "BUY")
    
    # Extrair preço de entrada
    entry_price = None
    if "price" in signal_data:
        entry_price = signal_data["price"]
    elif "entry_price" in signal_data:
        entry_price = signal_data["entry_price"]
    else:
        # Usar preço atual aproximado
        entry_price = 50000.00  # Placeholder
    
    # Quantidade padrão
    quantity = signal_data.get("quantity", 0.01)
    
    # Criar trade
    trade = api_client.create_trade(
        symbol=symbol,
        direction=direction,
        entry_price=entry_price,
        quantity=quantity
    )
    
    # Enviar log
    if trade:
        api_client.send_log(
            message=f"Trade criado: {direction} {symbol} @ ${entry_price:.2f}",
            level="INFO",
            source="deriv_robot"
        )
    
    return trade

def close_trade_on_exit(api_client: BengoAPIClient, trade_id: int, 
                       exit_price: float, result: str = None) -> Optional[Dict[str, Any]]:
    """Fecha um trade quando a posição é encerrada"""
    
    # Determinar resultado se não fornecido
    if result is None:
        # Aqui você pode adicionar lógica para determinar WIN/LOSS
        result = "WIN"  # Placeholder
    
    # Atualizar trade
    trade = api_client.update_trade(
        trade_id=trade_id,
        exit_price=exit_price,
        status="CLOSED",
        result=result
    )
    
    # Enviar log
    if trade:
        profit_loss = trade.get("profit_loss", 0)
        api_client.send_log(
            message=f"Trade fechado: ID {trade_id}, Result: {result}, P&L: ${profit_loss:.2f}",
            level="INFO",
            source="deriv_robot"
        )
    
    return trade

# Exemplo de uso
if __name__ == "__main__":
    print("🧪 Testando conexão com API BenGo...")
    print("=" * 50)
    
    # Criar cliente
    client = BengoAPIClient()
    
    # Testar conexão
    results = client.test_connection()
    
    print("\n📊 Resultados do Teste:")
    print(f"  API Health: {'✅' if results['api_health'] else '❌'}")
    print(f"  Authentication: {'✅' if results['authentication'] else '❌'}")
    print(f"  Trade Creation: {'✅' if results['trade_creation'] else '❌'}")
    
    if all(results.values()):
        print("\n🎉 Todos os testes passaram! O robô pode se integrar com a API.")
    else:
        print("\n⚠️  Alguns testes falharam. Verifique se a API está rodando.")

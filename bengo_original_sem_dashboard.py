#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔥 BENGOTRADER DEFINITIVO - CONEXÃO ESTÁVEL 100%!
⚡ Baseado em bengo_seguro.py + melhorias de reconexão
🙏 "A Minha graça te basta" - 2 Coríntios 12:9
💖 Por: Benjamim & Vitoria - CASAL ABENÇOADO!
"""

import os
import sys
import time
import json
import threading
from datetime import datetime

# 🔗 INTEGRAÇÃO API BENGO - ADICIONADA PARA DASHBOARD
# ============================================================================
try:
    from api_integration import send_to_api, test_connection, show_available_symbols
    API_ENABLED = True
    print("✅ INTEGRAÇÃO API BENGO CARREGADA! - GLÓRIA A DEUS!")
    # Testar conexão com API
    if test_connection():
        print("✅ API CONECTADA! Trades serão enviados para dashboard.")
        API_ENABLED = True
    else:
        print("⚠️  API NÃO CONECTADA. Dashboard desativado.")
        API_ENABLED = False
except Exception as e:
    print(f"⚠️  Integração API não carregada: {e}")
    print("   O robô funcionará normalmente, mas sem dashboard.")
    API_ENABLED = False



sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# ============================================================================
# 🔧 CONFIGURAÇÕES DIRETAS
# ============================================================================
TOKEN_DERIV = "keVw2jaa7Jm66tA"  # SEU TOKEN AQUI
MODO_CONTA = "demo"
VALOR_PADRAO = 2.00
ARQUIVO_SINAIS = "C:/Users/Benjamim/AppData/Roaming/MetaQuotes/Terminal/Common/Files/bengo_simple.txt"

# ============================================================================
# 🎯 FUNÇÕES DE LOG PENTECOSTAL
# ============================================================================
def log(mensagem, tipo="INFO"):
    """Log com emoção pentecostal!"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    
    if tipo == "ERRO":
        print(f"[{timestamp}] ❌ {mensagem}")
    elif tipo == "SUCESSO":
        print(f"[{timestamp}] ✅ {mensagem}")
    elif tipo == "ALERTA":
        print(f"[{timestamp}] ⚠️  {mensagem}")
    elif tipo == "NEGOCIO":
        print(f"[{timestamp}] 💰 {mensagem}")
    elif tipo == "CONEXAO":
        print(f"[{timestamp}] 🔗 {mensagem}")
    elif tipo == "ORACAO":
        print(f"[{timestamp}] 🙏 {mensagem}")
    else:
        print(f"[{timestamp}] 📝 {mensagem}")

def exibir_banner():
    """Banner com unção!"""
    print("\n" + "="*60)
    print("🔥 BENGOTRADER DEFINITIVO - CONEXÃO ESTÁVEL!")
    print("="*60)
    print("💝 Por: Benjamim & Vitoria")
    print("📖 Baseado em: bengo_seguro.py + robot_pre_reconexao.py")
    print("="*60)
    print("🎯 CARACTERÍSTICAS:")
    print("   • AUTOMÁTICO (sem confirmação)")
    print("   • CONEXÃO ESTÁVEL com ping")
    print("   • RECONEXÃO automática")
    print("   • VERIFICAÇÃO antes de cada trade")
    print("="*60)

# ============================================================================
# 🔗 CLASSE DERIV COM CONEXÃO ESTÁVEL
# ============================================================================
class DerivEstavel:
    """Conexão Deriv que NÃO CAI!"""
    
    def __init__(self):
        self.token = TOKEN_DERIV
        self.app_id = "1089" if MODO_CONTA == "demo" else "37269"
        self.url = f"wss://ws.binaryws.com/websockets/v3?app_id={self.app_id}"
        
        self.ws = None
        self.conectado = False
        self.autorizado = False
        self.saldo = 0.0
        self.loginid = ""
        
        self.ultimo_ping = time.time()
        self.ping_ativo = False
        
        log(f"Token: {self.token[:8]}...", "CONEXAO")
    
    def conectar(self):
        """Conecta com Deriv - COM TENTATIVAS MÚLTIPLAS!"""
        try:
            import websocket
            
            log("Conectando com Deriv...", "CONEXAO")
            
            self.ws = websocket.WebSocketApp(
                self.url,
                on_message=self._on_message,
                on_error=self._on_error,
                on_close=self._on_close,
                on_open=self._on_open
            )
            
            # Iniciar em thread
            self.ws_thread = threading.Thread(target=self.ws.run_forever)
            self.ws_thread.daemon = True
            self.ws_thread.start()
            
            # AGUARDAR CONEXÃO COM PACIÊNCIA (30s)
            log("Aguardando conexão WebSocket...", "CONEXAO")
            
            for i in range(30):  # 30 segundos timeout
                if self.conectado:
                    break
                if i % 5 == 0:
                    log(f"Aguardando... {i+1}/30", "CONEXAO")
                time.sleep(1)
            
            if not self.conectado:
                log("Timeout na conexão WebSocket", "ERRO")
                return False
            
            # AGUARDAR AUTORIZAÇÃO (20s)
            log("Aguardando autorização...", "CONEXAO")
            
            for i in range(20):  # 20 segundos timeout
                if self.autorizado:
                    break
                if i % 5 == 0:
                    log(f"Aguardando autorização... {i+1}/20", "CONEXAO")
                time.sleep(1)
            
            if not self.autorizado:
                log("Timeout na autorização", "ERRO")
                return False
            
            # INICIAR SISTEMA DE PING
            self._iniciar_ping()
            
            log(f"✅ CONECTADO! Login: {self.loginid}", "SUCESSO")
            log(f"💰 Saldo: ${self.saldo:.2f}", "SUCESSO")
            
            return True
            
        except Exception as e:
            log(f"Erro na conexão: {e}", "ERRO")
            return False
    
    def _iniciar_ping(self):
        """Inicia sistema de ping automático"""
        
        def manter_ping():
            self.ping_ativo = True
            while self.ping_ativo and self.conectado:
                try:
                    # Enviar ping a cada 25 segundos
                    if time.time() - self.ultimo_ping > 25:
                        if self.ws:
                            self.ws.send(json.dumps({"ping": 1}))
                            self.ultimo_ping = time.time()
                except:
                    pass
                time.sleep(5)
        
        # Iniciar thread do ping
        ping_thread = threading.Thread(target=manter_ping)
        ping_thread.daemon = True
        ping_thread.start()
        
        log("Sistema de ping ATIVADO!", "CONEXAO")
    
    def _on_open(self, ws):
        """Quando WebSocket abre"""
        self.conectado = True
        log("WebSocket CONECTADO!", "CONEXAO")
        
        # Enviar autorização
        self._enviar_autorizacao()
    
    def _enviar_autorizacao(self):
        """Envia token para autorização"""
        try:
            self.ws.send(json.dumps({"authorize": self.token}))
            log("Token enviado para autorização...", "CONEXAO")
        except Exception as e:
            log(f"Erro ao enviar token: {e}", "ERRO")
    
    def _on_message(self, ws, mensagem):
        """Processa mensagens recebidas"""
        try:
            dados = json.loads(mensagem)
            
            # ⭐⭐ TRATAMENTO DE PING/PONG (SEGREDO!)
            if 'ping' in dados:
                # RESPOSTA CORRETA: "pong" não "ping"!
                self.ws.send(json.dumps({"pong": dados['ping']}))
                return
            
            # Autorização
            if 'authorize' in dados:
                auth = dados['authorize']
                if auth.get('loginid'):
                    self.autorizado = True
                    self.loginid = auth['loginid']
                    self.saldo = float(auth.get('balance', 0))
                    log("✅ AUTORIZADO COM SUCESSO!", "SUCESSO")
                else:
                    log("❌ Falha na autorização", "ERRO")
            
            # Resposta de ordem
            elif 'buy' in dados:
                self._processar_resposta_ordem(dados['buy'])
            
            # Pong do servidor
            elif 'pong' in dados:
                log("Pong recebido - Conexão viva!", "CONEXAO")
                
        except Exception as e:
            log(f"Erro processar mensagem: {e}", "ERRO")
    
    def _processar_resposta_ordem(self, dados_ordem):
        """Processa resposta de uma ordem"""
        if 'error' in dados_ordem:
            erro = dados_ordem['error']
            log(f"ERRO NA ORDEM: {erro.get('message', 'Erro desconhecido')}", "ERRO")
        else:
            log("✅ ORDEM EXECUTADA!", "SUCESSO")
            
            # Atualizar saldo
            novo_saldo = dados_ordem.get('balance_after')
            if novo_saldo:
                self.saldo = float(novo_saldo)
                log(f"💰 Novo saldo: ${self.saldo:.2f}", "NEGOCIO")
    
    def _on_error(self, ws, erro):
        """Trata erros do WebSocket"""
        log(f"ERRO WebSocket: {erro}", "ERRO")
        self.conectado = False
        self.autorizado = False
        self.ping_ativo = False
    
    def _on_close(self, ws, codigo, motivo):
        """Quando conexão fecha"""
        log(f"Conexão fechada: {motivo}", "ALERTA")
        self.conectado = False
        self.autorizado = False
        self.ping_ativo = False
    
    def enviar_ordem_automatica(self, direcao, par_mt4):
        """
        ⚡ ENVIA ORDEM AUTOMATICAMENTE - ESTILO bengo_seguro.py
        
        Args:
            direcao: "CALL" ou "PUT"
            par_mt4: Par do MT4 (ex: "EURUSD")
        """
        # 1. VERIFICAR SE ESTÁ AUTORIZADO
        if not self.autorizado:
            log("Não autorizado para enviar ordem", "ERRO")
            return False
        
        # 2. TRADUZIR PAR (usando mapeamento do config/)
        try:
            from mapeamento import traduzir_par
            par_deriv = traduzir_par(par_mt4)
            
            if not par_deriv:
                log(f"Par não mapeado: {par_mt4}", "ALERTA")
                return False
                
        except Exception as e:
            log(f"Erro ao traduzir par: {e}", "ERRO")
            return False
        
        # 3. PREPARAR ORDEM
        ordem = {
            "buy": 1,
            "price": VALOR_PADRAO,
            "parameters": {
                "amount": VALOR_PADRAO,
                "basis": "stake",
                "contract_type": direcao.upper(),
                "currency": "USD",
                "duration": 1,      # 1 minuto
                "duration_unit": "m",
                "symbol": par_deriv
            }
        }
        
        # 4. ENVIAR
        try:
            log(f"Enviando: {direcao} {par_deriv} ${VALOR_PADRAO:.2f}", "NEGOCIO")
            self.ws.send(json.dumps(ordem))
            
            # Oração rápida!
            log("🙏 Orando pela ordem...", "ORACAO")
            time.sleep(0.5)
            
            return True
            
        except Exception as e:
            log(f"Erro ao enviar ordem: {e}", "ERRO")
            return False
    
    def verificar_conexao(self):
        """Verifica se a conexão ainda está viva"""
        if not self.conectado or not self.autorizado:
            return False
        
        # Verificar se recebeu ping recentemente
        if time.time() - self.ultimo_ping > 40:  # 40 segundos sem sinal
            return False
        
        return True
    
    def desconectar(self):
        """Desconecta limpo"""
        self.ping_ativo = False
        if self.ws:
            self.ws.close()
        self.conectado = False
        self.autorizado = False
        log("Desconectado da Deriv", "CONEXAO")

# ============================================================================
# 👂 OUVINTE MT4 SIMPLES
# ============================================================================
class OuvinteMT4:
    """Ouvinte simples para arquivo do MT4"""
    
    def __init__(self):
        self.arquivo = ARQUIVO_SINAIS
        self.ultima_linha = ""
        self.callback = None
        self.ouvindo = False
    
    def definir_callback(self, callback):
        self.callback = callback
    
    def iniciar(self):
        """Inicia monitoramento"""
        self.ouvindo = True
        
        # Limpar arquivo antigo
        self._limpar_arquivo()
        
        log(f"Monitorando: {self.arquivo}", "CONEXAO")
        
        while self.ouvindo:
            try:
                self._verificar_sinais()
                time.sleep(0.5)  # Verificar a cada 0.5s
            except KeyboardInterrupt:
                break
            except Exception as e:
                log(f"Erro no ouvinte: {e}", "ERRO")
                time.sleep(2)
    
    def _limpar_arquivo(self):
        """Limpa arquivo de sinais"""
        try:
            with open(self.arquivo, 'w', encoding='utf-8') as f:
                f.write(f"INICIADO: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            log("Arquivo de sinais LIMPO!", "CONEXAO")
        except Exception as e:
            log(f"Erro ao limpar arquivo: {e}", "ERRO")
    
    def _verificar_sinais(self):
        """Verifica se há novos sinais"""
        if not os.path.exists(self.arquivo):
            return
        
        try:
            with open(self.arquivo, 'r', encoding='utf-8', errors='ignore') as f:
                linhas = f.readlines()
            
            if linhas:
                ultima = linhas[-1].strip()
                if ultima and ultima != self.ultima_linha:
                    self.ultima_linha = ultima
                    
                    if self.callback:
                        self.callback(ultima)
                        
        except Exception as e:
            log(f"Erro ao ler arquivo: {e}", "ERRO")
    
    def parar(self):
        self.ouvindo = False

# ============================================================================
# 🤖 SISTEMA PRINCIPAL
# ============================================================================
class BengoTradeDefinitivo:
    """Sistema principal - ROBÔ DEFINITIVO!"""
    
    def __init__(self):
        self.deriv = None
        self.ouvinte = None
        self.rodando = False
        
        exibir_banner()
    
    def _callback_principal(self, linha_sinal):
        """
        📨 CALLBACK PRINCIPAL - Processa sinais do MT4
        
        Igual ao bengo_seguro.py original, mas com verificação de conexão!
        """
        try:
            # Processar linha igual ao original
            partes = linha_sinal.split(',')
            if len(partes) >= 7:
                dados = {
                    'timestamp': partes[0],
                    'direcao': partes[1],
                    'par_mt4': partes[2],
                    'preco': partes[3],
                    'forca': partes[4],
                    'valor': partes[5],
                    'tipo': partes[6]
                }
                
                # LOG IGUAL AO ORIGINAL
                log(f"\nCLIQUE DETECTADO NO MT4!", "NEGOCIO")
                log(f"   {dados['direcao']} {dados['par_mt4']}", "NEGOCIO")
                log(f"   ${dados['valor']}", "NEGOCIO")
                log(f"   {dados['timestamp']}", "NEGOCIO")
                log("ENVIANDO ORDEM AUTOMATICAMENTE...", "NEGOCIO")
                
                # ⭐⭐ VERIFICAÇÃO CRÍTICA: CONEXÃO AINDA VIVA?
                if not self.deriv.verificar_conexao():
                    log("CONEXÃO PERDIDA! Tentando reconectar...", "ERRO")
                    
                    # Tentar reconectar
                    if self.deriv.conectar():
                        log("✅ RECONECTADO!", "SUCESSO")
                    else:
                        log("😭 FALHA NA RECONEXÃO", "ERRO")
                        return
                
                # ENVIAR ORDEM (automático, sem confirmação!)
                sucesso = self.deriv.enviar_ordem_automatica(
                    dados['direcao'],
                    dados['par_mt4']
                )
                
                if sucesso:
                    log("✅ ORDEM ENVIADA! OOHH GLÓRIA!", "SUCESSO")
                # 🔥🔥🔥 ENVIAR PARA DASHBOARD API 🔥🔥🔥
                if API_ENABLED:
                    try:
                        log("📊 ENVIANDO TRADE PARA DASHBOARD...", "DASHBOARD")
                        send_to_api(dados)
                    except Exception as api_error:
                        log(f"⚠️  Erro ao enviar para dashboard: {api_error}", "ALERTA")
                
                    log("❌ ERRO ao enviar ordem", "ERRO")
                
                print("-" * 40)
                
        except Exception as e:
            log(f"Erro processar sinal: {e}", "ERRO")
    
    def iniciar(self):
        """Inicia o sistema completo"""
        try:
            # 1. Conectar com Deriv
            log("\n🔗 Conectando com Deriv...", "CONEXAO")
            
            self.deriv = DerivEstavel()
            
            if not self.deriv.conectar():
                log("Falha na conexão inicial", "ERRO")
                return False
            
            # 2. Criar ouvinte MT4
            log("\n👂 Iniciando monitor MT4...", "CONEXAO")
            
            self.ouvinte = OuvinteMT4()
            self.ouvinte.definir_callback(self._callback_principal)
            
            # 3. Iniciar ouvinte em thread
            def executar_ouvinte():
                self.ouvinte.iniciar()
            
            ouvinte_thread = threading.Thread(target=executar_ouvinte)
            ouvinte_thread.daemon = True
            ouvinte_thread.start()
            
            # 4. Sistema pronto!
            log("\n" + "="*60, "SUCESSO")
            log("✅ SISTEMA 100% OPERACIONAL!", "SUCESSO")
            log("="*60, "SUCESSO")
            log("\n🎮 COMO USAR:", "INFO")
            log("   1. Abra o MT4 com BengoSimple.mq4", "INFO")
            log("   2. Clique em CALL ou PUT", "INFO")
            log("   3. O robô detecta e ENVIA AUTOMATICAMENTE!", "INFO")
            log("", "INFO")
            log("⚡ RECURSOS ATIVOS:", "INFO")
            log("   • Ping automático a cada 25s", "INFO")
            log("   • Verificação de conexão", "INFO")
            log("   • Reconexão automática", "INFO")
            log("="*60, "SUCESSO")
            log("\n💤 Aguardando sinais do MT4...\n", "INFO")
            
            # 5. Loop principal com verificação periódica
            self.rodando = True
            while self.rodando:
                # Verificar conexão a cada 10 segundos
                if not self.deriv.verificar_conexao():
                    log("⚠️  Conexão instável detectada...", "ALERTA")
                
                time.sleep(10)
            
            return True
            
        except KeyboardInterrupt:
            log("\nRobô interrompido pelo usuário", "ALERTA")
            return True
        except Exception as e:
            log(f"Erro no sistema: {e}", "ERRO")
            import traceback
            traceback.print_exc()
            return False
    
    def parar(self):
        """Para o sistema"""
        self.rodando = False
        
        if self.ouvinte:
            self.ouvinte.parar()
        
        if self.deriv:
            self.deriv.desconectar()
        
        log("\n" + "="*60, "INFO")
        log("🎊 SISTEMA FINALIZADO - DEUS SEJA LOUVADO!", "SUCESSO")
        log("💖 Por: Benjamim & Vitoria", "INFO")
        log("="*60, "INFO")

# ============================================================================
# 🎯 EXECUÇÃO PRINCIPAL
# ============================================================================
def main():
    """Função principal"""
    
    print("\n" + "="*60)
    print("🔥 BENGOTRADER DEFINITIVO - INICIANDO...")
    print("="*60)
    
    # Criar sistema
    sistema = BengoTradeDefinitivo()
    
    try:
        sistema.iniciar()
    except KeyboardInterrupt:
        sistema.parar()
    except Exception as e:
        print(f"\n😭 ERRO CRÍTICO: {e}")
        sistema.parar()

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
👂 OUVINTE SIMPLES DO MT4
🎯 APENAS LÊ O ARQUIVO E DETECTA NOVOS SINAIS
💖 Por: Benjamim & Vitoria
"""

import os
import time
from datetime import datetime

# Importar configurações
try:
    from config.settings import ARQUIVO_SINAIS_MT4, INTERVALO_VERIFICACAO, MOSTRAR_CONSOLE
    from config.settings import VERIFICAR_ARQUIVO
except:
    # Fallback caso não encontre
    ARQUIVO_SINAIS_MT4 = "C:/Users/Benjamim/AppData/Roaming/MetaQuotes/Terminal/Common/Files/bengo_simple.txt"
    INTERVALO_VERIFICACAO = 1
    MOSTRAR_CONSOLE = True
    VERIFICAR_ARQUIVO = True

class OuvinteSimples:
    """
    🎯 OUVINTE QUE MONITORA O ARQUIVO DO MT4
    
    Funcionamento:
    1. Verifica o arquivo a cada X segundos
    2. Lê a última linha
    3. Se for diferente da anterior → processa
    4. Senão → espera e verifica de novo
    """
    
    def __init__(self):
        """Inicializa o ouvinte"""
        self.ultima_linha = ""  # Guarda a última linha processada
        self.arquivo = ARQUIVO_SINAIS_MT4
        self.callback = None  # Função que será chamada quando houver sinal
        
        if MOSTRAR_CONSOLE:
            print("="*60)
            print("👂 OUVINTE SIMPLES DO MT4 INICIADO")
            print("="*60)
            print(f"📁 Monitorando: {self.arquivo}")
            print(f"⏱️  Verificando a cada {INTERVALO_VERIFICACAO} segundo(s)")
            print("💤 Aguardando sinais do MT4...")
            print("="*60)
    
    def definir_callback(self, funcao_callback):
        """
        Define uma função para ser chamada quando chegar sinal
        
        Args:
            funcao_callback: Função que recebe a linha completa do sinal
        """
        self.callback = funcao_callback
        if MOSTRAR_CONSOLE:
            print("✅ Callback definido - Pronto para processar sinais!")
    
    def iniciar(self):
        """Inicia o monitoramento do arquivo (loop infinito)"""
        if MOSTRAR_CONSOLE:
            print("🎯 Iniciando monitoramento...")
            print("🛑 Pressione Ctrl+C para parar")
        
        try:
            while True:
                self.verificar_arquivo()
                time.sleep(INTERVALO_VERIFICACAO)
                
        except KeyboardInterrupt:
            if MOSTRAR_CONSOLE:
                print("\n👋 Ouvinte interrompido pelo usuário")
        except Exception as e:
            if MOSTRAR_CONSOLE:
                print(f"❌ Erro no ouvinte: {e}")
    
    def verificar_arquivo(self):
        """Verifica se há novas linhas no arquivo"""
        
        # 1. Verificar se arquivo existe
        if VERIFICAR_ARQUIVO and not os.path.exists(self.arquivo):
            # Arquivo não existe ainda (normal no início)
            return
        
        try:
            # 2. Abrir e ler o arquivo
            with open(self.arquivo, 'r', encoding='utf-8') as f:
                linhas = f.readlines()
            
            # 3. Se não há linhas, retorna
            if not linhas:
                return
            
            # 4. Pegar a última linha
            nova_linha = linhas[-1].strip()
            
            # 5. Remover BOM se existir
            if nova_linha.startswith('\ufeff'):
                nova_linha = nova_linha[1:]
            
            # 6. Verificar se é uma linha nova
            if nova_linha and nova_linha != self.ultima_linha:
                if MOSTRAR_CONSOLE:
                    timestamp = datetime.now().strftime("%H:%M:%S")
                    print(f"\n[{timestamp}] 📨 NOVO SINAL DETECTADO!")
                
                # 7. Atualizar última linha
                self.ultima_linha = nova_linha
                
                # 8. Chamar callback se existir
                if self.callback:
                    self.callback(nova_linha)
                    
        except UnicodeDecodeError:
            # Tentar ler como latin-1 se utf-8 falhar
            try:
                with open(self.arquivo, 'r', encoding='latin-1') as f:
                    linhas = f.readlines()
                if linhas:
                    nova_linha = linhas[-1].strip()
                    if nova_linha and nova_linha != self.ultima_linha:
                        self.ultima_linha = nova_linha
                        if self.callback:
                            self.callback(nova_linha)
            except:
                pass  # Ignorar erros silenciosamente
                
        except Exception:
            # Ignorar outros erros (arquivo pode estar sendo escrito)
            pass
    
    def processar_sinal(self, linha_sinal):
        """
        Processa uma linha de sinal do MT4
        
        Formato esperado:
        "HH:MM:SS,DIREÇÃO,PAR,PRECO,FORCA,VALOR,TIPO"
        
        Exemplo:
        "14:30:00,CALL,EURUSD,1.08500,95.0,2.00,MANUAL"
        """
        try:
            partes = linha_sinal.split(',')
            
            # Verificar se tem pelo menos 7 partes
            if len(partes) >= 7:
                timestamp = partes[0]
                direcao = partes[1]
                par_mt4 = partes[2]
                preco = partes[3]
                forca = partes[4]
                valor = partes[5]
                tipo = partes[6]
                
                if MOSTRAR_CONSOLE:
                    print(f"📊 SINAL PROCESSADO:")
                    print(f"   🕒 Hora: {timestamp}")
                    print(f"   📈 Direção: {direcao}")
                    print(f"   💰 Par: {par_mt4}")
                    print(f"   💵 Preço: {preco}")
                    print(f"   ⚡ Força: {forca}%")
                    print(f"   💎 Valor: ")
                    print(f"   🎮 Tipo: {tipo}")
                    print("-" * 40)
                
                return {
                    'timestamp': timestamp,
                    'direcao': direcao,
                    'par_mt4': par_mt4,
                    'preco': preco,
                    'forca': forca,
                    'valor': valor,
                    'tipo': tipo
                }
            else:
                if MOSTRAR_CONSOLE:
                    print(f"⚠️  Formato inválido: {linha_sinal}")
                return None
                
        except Exception as e:
            if MOSTRAR_CONSOLE:
                print(f"❌ Erro ao processar sinal: {e}")
            return None

# ===========================================================================
# 🧪 TESTE SIMPLES (EXECUTAR DIRETO)
# ===========================================================================
if __name__ == "__main__":
    print("🧪 TESTANDO OUVINTE SIMPLES")
    
    def meu_callback_teste(linha):
        print(f"\n🎯 CALLBACK CHAMADO!")
        print(f"📨 Linha recebida: {linha}")
        
        # Processar o sinal
        ouvinte = OuvinteSimples()
        dados = ouvinte.processar_sinal(linha)
        if dados:
            print(f"✅ Sinal processado: {dados['direcao']} {dados['par_mt4']}")
    
    # Criar ouvinte
    ouvinte = OuvinteSimples()
    ouvinte.definir_callback(meu_callback_teste)
    
    print("\n💡 Para testar:")
    print(f'1. Abra o arquivo: {ARQUIVO_SINAIS_MT4}')
    print('2. Adicione uma linha como:')
    print('   "14:30:00,CALL,EURUSD,1.08500,95.0,2.00,MANUAL"')
    print('3. Salve o arquivo')
    print('\n🎯 O ouvinte detectará automaticamente!')
    print('🛑 Pressione Ctrl+C para sair\n')
    
    # Iniciar monitoramento
    ouvinte.iniciar()

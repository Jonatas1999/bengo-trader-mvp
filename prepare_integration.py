import shutil
from pathlib import Path

def copy_robot_files():
    """Copia os arquivos necessários do robô original para a pasta bot"""
    
    # Diretórios
    source_dir = Path(r"C:\Users\Benjamim\BengoTrader_Simple")
    dest_dir = Path(r"C:\Users\Benjamim\bengo-mvp\bot")
    
    # Arquivos a copiar
    files_to_copy = [
        ("bengo_definitivo.py", "bengo_definitivo_original.py"),
        ("config/mapeamento.py", "mapeamento.py"),
        ("config/settings.py", "settings.py"),
        ("config/verificar_mapeamento.ps1", "verificar_mapeamento.ps1"),
        ("core/listener.py", "listener.py"),
    ]
    
    print("📁 Copiando arquivos do robô original...")
    print(f"Origem: {source_dir}")
    print(f"Destino: {dest_dir}")
    print()
    
    # Criar estrutura de pastas
    (dest_dir / "config").mkdir(exist_ok=True)
    (dest_dir / "core").mkdir(exist_ok=True)
    (dest_dir / "logs").mkdir(exist_ok=True)
    
    copied_files = []
    
    for source_rel, dest_rel in files_to_copy:
        source_path = source_dir / source_rel
        dest_path = dest_dir / dest_rel
        
        try:
            if source_path.exists():
                # Copiar arquivo
                shutil.copy2(source_path, dest_path)
                copied_files.append(dest_rel)
                print(f"✅ {source_rel} → {dest_rel}")
            else:
                print(f"⚠️  {source_rel} não encontrado")
        except Exception as e:
            print(f"❌ Erro ao copiar {source_rel}: {e}")
    
    # Criar arquivo de configuração adaptado
    create_adapted_config(dest_dir)
    
    print(f"\n📊 {len(copied_files)} arquivos copiados com sucesso!")
    return True

def create_adapted_config(dest_dir: Path):
    """Cria arquivo de configuração adaptado para integração"""
    
    config_content = '''#!/usr/bin/env python3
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
    print("\\n" + "="*60)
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
'''
    
    config_path = dest_dir / "config" / "settings_integrated.py"
    with open(config_path, 'w', encoding='utf-8') as f:
        f.write(config_content)
    
    print(f"✅ Configurações adaptadas criadas: config/settings_integrated.py")

def create_integrated_robot():
    """Cria versão integrada do robô principal"""
    
    source_path = Path(r"C:\Users\Benjamim\BengoTrader_Simple\bengo_definitivo.py")
    dest_dir = Path(r"C:\Users\Benjamim\bengo-mvp\bot")
    
    if not source_path.exists():
        print(f"❌ Arquivo do robô não encontrado: {source_path}")
        return False
    
    try:
        # Ler código original
        with open(source_path, 'r', encoding='utf-8') as f:
            original_code = f.read()
        
        # Código a ser injetado
        inject_code = '''
# ============================================================================
# 🔗 INTEGRAÇÃO API BENGO - ADICIONADA AUTOMATICAMENTE
# ============================================================================
import sys
import os
sys.path.append(r"{bot_path}")

try:
    from bot_integration import DerivAPIIntegration
    from config.settings_integrated import SEND_TRADES_TO_API
    
    if SEND_TRADES_TO_API:
        API_INTEGRATION = DerivAPIIntegration()
        API_CONNECTED = API_INTEGRATION.connect_to_api()
        if API_CONNECTED:
            API_INTEGRATION.monitor_api_connection()
            print("✅ Integração API BenGo CONECTADA!")
        else:
            print("⚠️  Integração API BenGo NÃO CONECTADA")
    else:
        print("ℹ️  Integração API BenGo DESATIVADA nas configurações")
        API_INTEGRATION = None
        API_CONNECTED = False
        
except Exception as e:
    print(f"⚠️  Erro na integração API: {{e}}")
    API_INTEGRATION = None
    API_CONNECTED = False
# ============================================================================
'''.format(bot_path=str(dest_dir))
        
        # Modificar código para adicionar integração
        lines = original_code.split('\\n')
        
        # Encontrar posição para injetar (após imports)
        inject_position = 0
        for i, line in enumerate(lines):
            stripped = line.strip()
            if stripped and not stripped.startswith(('import ', 'from ', '#', '"""', "'''")):
                inject_position = i
                break
        
        # Injetar código
        modified_lines = lines[:inject_position] + [inject_code] + lines[inject_position:]
        
        # Modificar callback para enviar para API
        for i, line in enumerate(modified_lines):
            if '_callback_principal' in line and 'def ' in line:
                # Encontrar fim do método
                for j in range(i, len(modified_lines)):
                    if 'print("-" * 40)' in modified_lines[j]:
                        # Adicionar chamada para API antes da linha de separação
                        indent = ' ' * (len(modified_lines[j]) - len(modified_lines[j].lstrip()))
                        api_call = f'''
{indent}# 🔗 ENVIAR PARA API BENGO
{indent}try:
{indent}    if API_INTEGRATION and API_CONNECTED:
{indent}        API_INTEGRATION.process_signal(dados)
{indent}except Exception as api_error:
{indent}    print(f"⚠️  Erro ao enviar para API: {{api_error}}")'''
                        
                        modified_lines.insert(j, api_call)
                        break
                break
        
        # Salvar versão integrada
        output_path = dest_dir / "bengo_definitivo_integrated.py"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write('\\n'.join(modified_lines))
        
        print(f"✅ Robô integrado criado: {output_path}")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao criar robô integrado: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Função principal"""
    print("🔄 PREPARANDO INTEGRAÇÃO BENGOTRADER + API BENGO")
    print("=" * 60)
    
    # Copiar arquivos do robô original
    copy_robot_files()
    
    print("\\n" + "=" * 60)
    print("🤖 CRIANDO VERSÃO INTEGRADA DO ROBÔ")
    print("=" * 60)
    
    # Criar versão integrada do robô
    create_integrated_robot()
    
    print("\\n" + "=" * 60)
    print("🎉 INTEGRAÇÃO PREPARADA COM SUCESSO!")
    print("=" * 60)
    print("\\n📋 ARQUIVOS DISPONÍVEIS:")
    print("   • bengo_definitivo_integrated.py - Robô com API integrada")
    print("   • integrate_robot.py - Script para executar integração")
    print("   • bot_integration.py - Módulo de integração principal")
    print("   • api_client.py - Cliente da API BenGo")
    print("\\n🚀 PARA USAR:")
    print("   1. Certifique-se que a API está rodando (http://localhost:8000)")
    print("   2. Execute: python bengo_definitivo_integrated.py")
    print("   3. Ou execute: python integrate_robot.py")
    print("\\n💝 Agora seu robô enviará trades automaticamente para o dashboard!")

if __name__ == "__main__":
    main()

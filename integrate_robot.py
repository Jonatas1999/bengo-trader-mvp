#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔄 ADAPTADOR PARA INTEGRAÇÃO COM ROBÔ BENGOTRADER EXISTENTE
⚡ Conecta o bengo_definitivo.py com a API BenGo sem modificar o código original
🎯 Sistema de integração por injeção de código
"""

import sys
import os
import importlib.util
from pathlib import Path
from typing import Dict, Any, Optional

# Adicionar diretório atual ao path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Importar nosso cliente API
from api_client import BengoAPIClient
from bot_integration import DerivAPIIntegration, APILogger
from config import *

# ============================================================================
# 🎯 INJETOR DE CÓDIGO
# ============================================================================
class BengoRobotInjector:
    """Injeta funcionalidade de API no robô existente"""
    
    def __init__(self, robot_path: str):
        self.robot_path = Path(robot_path)
        self.original_code = None
        self.integration = None
        self.api_connected = False
        
        # Carregar código original
        self._load_original_code()
        
    def _load_original_code(self):
        """Carrega o código original do robô"""
        try:
            with open(self.robot_path, 'r', encoding='utf-8') as f:
                self.original_code = f.read()
            print(f"✅ Robô original carregado: {self.robot_path}")
            return True
        except Exception as e:
            print(f"❌ Erro ao carregar robô: {e}")
            return False
    
    def inject_api_integration(self, output_path: Optional[str] = None) -> bool:
        """
        Injeta código de integração com API no robô existente
        
        Args:
            output_path: Caminho para salvar o robô modificado
                       Se None, sobrescreve o original
        """
        if not self.original_code:
            print("❌ Código original não carregado")
            return False
        
        try:
            print("🔧 Injetando integração API no robô...")
            
            # Código a ser injetado no início do arquivo (após imports)
            inject_code = '''
# ============================================================================
# 🔗 INTEGRAÇÃO API BENGO - INJETADA AUTOMATICAMENTE
# ============================================================================
import sys
import os
sys.path.append(r"{bot_path}")

try:
    from bot_integration import DerivAPIIntegration
    API_INTEGRATION = DerivAPIIntegration()
    API_CONNECTED = API_INTEGRATION.connect_to_api()
    if API_CONNECTED:
        API_INTEGRATION.monitor_api_connection()
        print("✅ Integração API BenGo INJETADA e CONECTADA!")
    else:
        print("⚠️  Integração API BenGo INJETADA mas NÃO CONECTADA")
except Exception as e:
    print(f"⚠️  Erro na injeção API: {{e}}")
    API_INTEGRATION = None
    API_CONNECTED = False
# ============================================================================
'''.format(bot_path=str(Path(__file__).parent))
            
            # Encontrar onde injetar (após imports)
            lines = self.original_code.split('\n')
            inject_position = 0
            
            # Procurar fim dos imports (linha que não começa com import/from)
            for i, line in enumerate(lines):
                stripped = line.strip()
                if stripped and not stripped.startswith(('import ', 'from ', '#', '"""', "'''")):
                    inject_position = i
                    break
            
            # Injetar código
            modified_lines = lines[:inject_position] + [inject_code] + lines[inject_position:]
            modified_code = '\n'.join(modified_lines)
            
            # Adicionar chamada de API no callback
            modified_code = self._inject_callback_code(modified_code)
            
            # Determinar caminho de saída
            if output_path is None:
                output_path = str(self.robot_path.with_name(f"{self.robot_path.stem}_with_api{self.robot_path.suffix}"))
            
            # Salvar arquivo modificado
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(modified_code)
            
            print(f"✅ Robô modificado salvo em: {output_path}")
            print("🎯 Agora o robô enviará trades automaticamente para o dashboard!")
            
            return True
            
        except Exception as e:
            print(f"❌ Erro ao injetar código: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def _inject_callback_code(self, code: str) -> str:
        """Injeta chamada de API no callback principal"""
        
        # Encontrar o método _callback_principal
        if '_callback_principal' not in code:
            print("⚠️  Método _callback_principal não encontrado no robô")
            return code
        
        # Código a ser injetado no callback
        callback_inject = '''
        # 🔗 ENVIAR PARA API BENGO (INJETADO)
        try:
            if 'API_INTEGRATION' in globals() and API_INTEGRATION and API_CONNECTED:
                API_INTEGRATION.process_signal(dados)
        except Exception as api_error:
            print(f"⚠️  Erro ao enviar para API: {api_error}")
'''
        
        # Encontrar onde injetar no callback (após processamento dos dados)
        lines = code.split('\n')
        in_callback = False
        callback_indent = 0
        
        for i, line in enumerate(lines):
            stripped = line.strip()
            
            if '_callback_principal' in stripped and 'def ' in stripped:
                in_callback = True
                # Determinar indentação do callback
                callback_indent = len(line) - len(line.lstrip())
                continue
            
            if in_callback and stripped and stripped.startswith('print("-"'):
                # Injetar antes da linha de separação
                indent_str = ' ' * (callback_indent + 8)  # +8 para estar dentro do try
                injected_line = indent_str + callback_inject.strip().replace('\n', '\n' + indent_str)
                lines.insert(i, injected_line)
                break
        
        return '\n'.join(lines)
    
    def create_wrapper_script(self) -> bool:
        """
        Cria um script wrapper que executa o robô original com integração API
        Sem modificar o código original!
        """
        wrapper_code = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔥 BENGOTRADER WRAPPER COM INTEGRAÇÃO API
⚡ Executa o robô original e adiciona funcionalidade de API
🎯 Sem modificar o código original!
"""

import sys
import os
import time
import threading
from pathlib import Path

# Adicionar diretório do bot ao path
BOT_DIR = Path(__file__).parent
sys.path.append(str(BOT_DIR))

# Importar integração API
try:
    from bot_integration import DerivAPIIntegration, APILogger
    from config import API_BASE_URL, API_EMAIL, API_PASSWORD, API_KEY
    
    # Criar integração API
    api_integration = DerivAPIIntegration()
    api_connected = api_integration.connect_to_api()
    
    if api_connected:
        print("✅ API BenGo CONECTADA!")
        api_integration.monitor_api_connection()
    else:
        print("⚠️  API BenGo NÃO CONECTADA - Continuando sem API")
        
except Exception as e:
    print(f"⚠️  Erro na integração API: {e}")
    api_integration = None
    api_connected = False

# Importar e executar o robô original
try:
    print("🚀 Iniciando BengoTradeDefinitivo original...")
    
    # Adicionar o diretório do robô original ao path
    ROBOT_DIR = Path(r"{robot_dir}")
    sys.path.append(str(ROBOT_DIR))
    
    # Importar o módulo principal do robô
    import bengo_definitivo
    
    # Criar instância do sistema
    sistema = bengo_definitivo.BengoTradeDefinitivo()
    
    # Sobrescrever o callback para adicionar integração API
    original_callback = sistema._callback_principal
    
    def enhanced_callback(linha_sinal):
        """Callback aprimorado com integração API"""
        
        # Processar sinal como originalmente
        try:
            partes = linha_sinal.split(',')
            if len(partes) >= 7:
                dados = {{
                    'timestamp': partes[0],
                    'direcao': partes[1],
                    'par_mt4': partes[2],
                    'preco': partes[3],
                    'forca': partes[4],
                    'valor': partes[5],
                    'tipo': partes[6]
                }}
                
                # Chamar callback original
                original_callback(linha_sinal)
                
                # 🔗 ENVIAR PARA API BENGO
                if api_integration and api_connected:
                    api_integration.process_signal(dados)
                    
        except Exception as e:
            print(f"⚠️  Erro no callback aprimorado: {{e}}")
    
    # Substituir callback
    sistema._callback_principal = enhanced_callback
    
    print("🎯 Robô aprimorado com API BenGo!")
    print("💝 Agora todos os trades serão enviados para o dashboard")
    print("=" * 60)
    
    # Iniciar sistema
    sistema.iniciar()
    
except Exception as e:
    print(f"😭 ERRO ao executar robô: {{e}}")
    import traceback
    traceback.print_exc()
    
finally:
    if api_integration:
        print("\\n🔌 Desconectando API...")
'''.format(robot_dir=str(self.robot_path.parent))
        
        # Salvar wrapper
        wrapper_path = self.robot_path.with_name(f"{self.robot_path.stem}_wrapper.py")
        with open(wrapper_path, 'w', encoding='utf-8') as f:
            f.write(wrapper_code)
        
        # Tornar executável
        os.chmod(wrapper_path, 0o755)
        
        print(f"✅ Script wrapper criado: {wrapper_path}")
        print("🎯 Execute este arquivo para rodar o robô com integração API!")
        
        return True

# ============================================================================
# 🚀 PROXY DE INTEGRAÇÃO
# ============================================================================
class BengoRobotProxy:
    """
    Proxy que intercepta chamadas do robô e adiciona funcionalidade de API
    Funciona sem modificar o código original!
    """
    
    def __init__(self, robot_module):
        self.robot = robot_module
        self.integration = DerivAPIIntegration()
        self.api_connected = self.integration.connect_to_api()
        
        if self.api_connected:
            print("✅ Proxy API conectado!")
            self.integration.monitor_api_connection()
        
        # Interceptar métodos do robô
        self._patch_robot_methods()
    
    def _patch_robot_methods(self):
        """Intercepta métodos do robô para adicionar funcionalidade API"""
        
        # Interceptar callback principal se existir
        if hasattr(self.robot, 'BengoTradeDefinitivo'):
            OriginalClass = self.robot.BengoTradeDefinitivo
            
            class PatchedBengoTradeDefinitivo(OriginalClass):
                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)
                    self.api_integration = self._proxy.integration
                
                def _callback_principal(self, linha_sinal):
                    """Callback patched com integração API"""
                    # Chamar método original
                    super()._callback_principal(linha_sinal)
                    
                    # Adicionar envio para API
                    try:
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
                            
                            if self.api_integration and self._proxy.api_connected:
                                self.api_integration.process_signal(dados)
                    except Exception as e:
                        print(f"⚠️  Erro no proxy API: {e}")
            
            # Adicionar referência ao proxy
            PatchedBengoTradeDefinitivo._proxy = self
            
            # Substituir classe original
            self.robot.BengoTradeDefinitivo = PatchedBengoTradeDefinitivo
            
            print("✅ Métodos do robô interceptados com sucesso!")

# ============================================================================
# 🎯 FUNÇÕES PRINCIPAIS
# ============================================================================
def create_integrated_version(source_path: str, output_path: Optional[str] = None) -> bool:
    """Cria uma versão integrada do robô com API"""
    injector = BengoRobotInjector(source_path)
    return injector.inject_api_integration(output_path)

def run_robot_with_api(robot_path: str):
    """Executa o robô com integração API via proxy"""
    try:
        # Adicionar diretório do robô ao path
        robot_dir = str(Path(robot_path).parent)
        sys.path.append(robot_dir)
        
        # Importar módulo do robô
        module_name = Path(robot_path).stem
        spec = importlib.util.spec_from_file_location(module_name, robot_path)
        robot_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(robot_module)
        
        print(f"✅ Módulo do robô carregado: {module_name}")
        
        # Criar proxy
        proxy = BengoRobotProxy(robot_module)
        
        # Executar função main do robô
        if hasattr(robot_module, 'main'):
            print("🚀 Executando robô com integração API...")
            robot_module.main()
        else:
            print("❌ Função 'main' não encontrada no robô")
            
    except Exception as e:
        print(f"😭 ERRO ao executar robô com API: {e}")
        import traceback
        traceback.print_exc()

# ============================================================================
# 🧪 TESTE E EXECUÇÃO
# ============================================================================
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Integração API BenGo com BengoTradeDefinitivo')
    parser.add_argument('--robot-path', type=str, 
                       default=r"C:\Users\Benjamim\BengoTrader_Simple\bengo_definitivo.py",
                       help='Caminho para o arquivo do robô')
    parser.add_argument('--action', type=str, choices=['inject', 'wrapper', 'proxy', 'test'],
                       default='wrapper', help='Ação a ser executada')
    
    args = parser.parse_args()
    
    print("\n" + "="*60)
    print("🔗 INTEGRAÇÃO API BENGO - BENGOTRADER DEFINITIVO")
    print("="*60)
    
    if args.action == 'inject':
        # Criar versão modificada do robô
        output_path = args.robot_path.replace('.py', '_with_api.py')
        success = create_integrated_version(args.robot_path, output_path)
        
        if success:
            print(f"\n🎉 Robô modificado salvo em: {output_path}")
            print("🎯 Execute este novo arquivo para usar com API!")
        else:
            print("\n❌ Falha ao injetar código no robô")
    
    elif args.action == 'wrapper':
        # Criar script wrapper
        injector = BengoRobotInjector(args.robot_path)
        injector.create_wrapper_script()
    
    elif args.action == 'proxy':
        # Executar via proxy
        run_robot_with_api(args.robot_path)
    
    elif args.action == 'test':
        # Testar integração
        from bot_integration import test_integration
        test_integration()
    
    print("\n" + "="*60)
    print("💝 Integração concluída! Deus abençoe seus trades! 🙏")
    print("="*60)

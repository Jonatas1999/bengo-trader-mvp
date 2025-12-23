# Script para corrigir e integrar o robô com dashboard
import re

def fix_integrated_bot():
    with open('bengo_definitivo_integrated.py', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Corrigir importação do mapeamento (se ainda não corrigido)
    content = content.replace('from config.mapeamento import', 'from mapeamento import')
    
    # 2. Adicionar importação da API se não existir
    if 'from api_integration import' not in content:
        # Encontrar onde adicionar (após imports)
        import_section = '''from datetime import datetime'''
        
        if import_section in content:
            api_import = '''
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

'''
            content = content.replace(import_section, import_section + api_import)
    
    # 3. Adicionar envio para API no callback principal
    # Procurar por "✅ ORDEM ENVIADA! OOHH GLÓRIA!"
    pattern = r'(\s+log\("✅ ORDEM ENVIADA! OOHH GLÓRIA!", "SUCESSO"\)\s*\n\s+)(else:)'
    
    code_to_add = '''                # 🔥🔥🔥 ENVIAR PARA DASHBOARD API 🔥🔥🔥
                if API_ENABLED:
                    try:
                        log("📊 ENVIANDO TRADE PARA DASHBOARD...", "DASHBOARD")
                        send_to_api(dados)
                    except Exception as api_error:
                        log(f"⚠️  Erro ao enviar para dashboard: {api_error}", "ALERTA")
                
                '''
    
    # Verificar se já foi adicionado
    if 'ENVIANDO TRADE PARA DASHBOARD' not in content:
        content = re.sub(pattern, r'\1' + code_to_add + r'\2', content, flags=re.DOTALL)
    
    # 4. Adicionar envio para API quando a ordem é executada na Deriv
    pattern2 = r'(\s+log\("✅ ORDEM EXECUTADA!", "SUCESSO"\)\s*\n\s+)'
    code_to_add2 = '''                # 🔥🔥🔥 ENVIAR PARA DASHBOARD API 🔥🔥🔥
                if API_ENABLED:
                    try:
                        log("📊 ENVIANDO TRADE PARA DASHBOARD...", "DASHBOARD")
                        # Criar dados para enviar
                        dados_api = {
                            "timestamp": datetime.now().strftime("%H:%M:%S"),
                            "direcao": signal_data.get("direcao", "CALL"),
                            "par_mt4": signal_data.get("par_mt4", "EURUSD"),
                            "preco": signal_data.get("preco", "0"),
                            "valor": signal_data.get("valor", "2.00"),
                            "tipo": "AUTO"
                        }
                        send_to_api(dados_api)
                    except Exception as api_error:
                        log(f"⚠️  Erro ao enviar para dashboard: {api_error}", "ALERTA")
                
'''
    
    if 'dados_api' not in content:
        content = re.sub(pattern2, r'\1' + code_to_add2, content, flags=re.DOTALL)
    
    # 5. Escrever de volta
    with open('bengo_definitivo_integrated.py', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print('✅ Robô corrigido e integrado com dashboard!')
    print('📋 Alterações realizadas:')
    print('   1. ✅ Importação do mapeamento corrigida')
    print('   2. ✅ Importação da API adicionada')
    print('   3. ✅ Envio para dashboard no callback principal')
    print('   4. ✅ Envio para dashboard na resposta da ordem')

if __name__ == '__main__':
    fix_integrated_bot()

import re

def integrate_dashboard():
    print("🔗 INTEGRANDO COM DASHBOARD...")
    
    with open('bengo_definitivo_integrated.py', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Adicionar importação da API (logo após outros imports)
    import_line = "from datetime import datetime"
    api_import = '''

# 🔗 INTEGRAÇÃO API BENGO - DASHBOARD EM TEMPO REAL
# ============================================================================
try:
    from api_integration import send_to_api, test_connection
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
    
    if import_line in content and 'from api_integration import' not in content:
        content = content.replace(import_line, import_line + api_import)
        print("✅ Importação da API adicionada")
    
    # 2. Corrigir importação do mapeamento
    content = content.replace('from config.mapeamento import', 'from mapeamento import')
    print("✅ Importação do mapeamento corrigida")
    
    # 3. Adicionar envio para dashboard no callback principal
    # Encontrar onde adicionar após "ORDEM ENVIADA! OOHH GLÓRIA!"
    pattern = r'(log\("✅ ORDEM ENVIADA! OOHH GLÓRIA!", "SUCESSO"\)\s*\n)(\s+else:)'
    
    replacement = r'''\1                # 🔥🔥🔥 ENVIAR PARA DASHBOARD API 🔥🔥🔥
                if API_ENABLED:
                    try:
                        log("📊 ENVIANDO TRADE PARA DASHBOARD...", "DASHBOARD")
                        send_to_api(dados)
                    except Exception as api_error:
                        log(f"⚠️  Erro ao enviar para dashboard: {api_error}", "ALERTA")
                
                \2'''
    
    if 'ENVIANDO TRADE PARA DASHBOARD' not in content:
        content = re.sub(pattern, replacement, content, flags=re.DOTALL)
        print("✅ Envio para dashboard adicionado")
    
    # 4. Escrever de volta
    with open('bengo_definitivo_integrated.py', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("🎉 INTEGRAÇÃO COM DASHBOARD COMPLETA!")
    print("📋 O robô agora:")
    print("   1. Recebe sinais do MT4")
    print("   2. Envia para Deriv (se token funcionar)")
    print("   3. Envia para dashboard em tempo real")

integrate_dashboard()

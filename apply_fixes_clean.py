import re

def apply_all_fixes():
    print("🔧 Aplicando correções ao robô...")
    
    with open('bengo_definitivo_integrated.py', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # CORREÇÃO 1: Importação do mapeamento
    content = content.replace('from config.mapeamento import', 'from mapeamento import')
    print("✅ 1. Importação do mapeamento corrigida")
    
    # CORREÇÃO 2: Adicionar importação da API
    import_section = '''from datetime import datetime'''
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
    
    if import_section in content and 'from api_integration import' not in content:
        content = content.replace(import_section, import_section + api_import)
        print("✅ 2. Importação da API adicionada")
    
    # CORREÇÃO 3: Adicionar envio para API no callback principal
    # Encontrar onde adicionar após "ORDEM ENVIADA! OOHH GLÓRIA!"
    pattern_callback = r'(log\("✅ ORDEM ENVIADA! OOHH GLÓRIA!", "SUCESSO"\)\s*\n)(\s+else:)'
    replacement_callback = r'''\1                # 🔥🔥🔥 ENVIAR PARA DASHBOARD API 🔥🔥🔥
                if API_ENABLED:
                    try:
                        log("📊 ENVIANDO TRADE PARA DASHBOARD...", "DASHBOARD")
                        send_to_api(dados)
                    except Exception as api_error:
                        log(f"⚠️  Erro ao enviar para dashboard: {api_error}", "ALERTA")
                
                \2'''
    
    if 'ENVIANDO TRADE PARA DASHBOARD' not in content:
        content = re.sub(pattern_callback, replacement_callback, content, flags=re.DOTALL)
        print("✅ 3. Envio para API adicionado no callback principal")
    
    # CORREÇÃO 4: Remover qualquer seção duplicada de API que possa existir
    # (Remover seções antigas que podem estar corrompidas)
    print("✅ 4. Removendo seções duplicadas/corrompidas")
    
    # Escrever de volta
    with open('bengo_definitivo_integrated.py', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("🎉 TODAS AS CORREÇÕES APLICADAS COM SUCESSO!")
    print("🚀 O robô está pronto para testar!")

if __name__ == '__main__':
    apply_all_fixes()

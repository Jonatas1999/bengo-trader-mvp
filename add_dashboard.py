# Script para adicionar envio para dashboard
import re

def add_dashboard_code():
    with open('bengo_definitivo_integrated.py', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Padrão para encontrar onde adicionar o código
    # Procurar por "ORDEM ENVIADA! OOHH GLÓRIA!" e adicionar código após
    pattern = r'(\s+log\("✅ ORDEM ENVIADA! OOHH GLÓRIA!", "SUCESSO"\)\s*\n\s+)(else:)'
    
    # Código para adicionar
    code_to_add = '''\n                # 🔥🔥🔥 ENVIAR PARA DASHBOARD API 🔥🔥🔥
                if API_ENABLED:
                    try:
                        log("📊 ENVIANDO TRADE PARA DASHBOARD...", "DASHBOARD")
                        send_to_api(dados)
                    except Exception as api_error:
                        log(f"⚠️  Erro ao enviar para dashboard: {api_error}", "ALERTA")
                
                '''
    
    # Substituir
    new_content = re.sub(pattern, r'\1' + code_to_add + r'\2', content)
    
    # Também adicionar na resposta da ordem
    pattern2 = r'(\s+log\("✅ ORDEM EXECUTADA!", "SUCESSO"\)\s*\n)'
    code_to_add2 = '''                # 🔥🔥🔥 ENVIAR PARA DASHBOARD API 🔥🔥🔥
                if API_ENABLED:
                    try:
                        log("📊 ENVIANDO TRADE PARA DASHBOARD...", "DASHBOARD")
                        send_to_api(dados)
                    except Exception as api_error:
                        log(f"⚠️  Erro ao enviar para dashboard: {api_error}", "ALERTA")
                
'''
    
    new_content = re.sub(pattern2, r'\1' + code_to_add2, new_content)
    
    # Escrever de volta
    with open('bengo_definitivo_integrated.py', 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print('✅ Código para dashboard adicionado!')

if __name__ == '__main__':
    add_dashboard_code()

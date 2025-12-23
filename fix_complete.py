import re

def fix_complete():
    with open('bengo_definitivo_integrated.py', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Padrão para encontrar a seção problemática
    # Vamos encontrar desde "✅ ORDEM EXECUTADA!" até o fim do bloco try/except
    pattern = r'(log\("✅ ORDEM EXECUTADA!", "SUCESSO"\)\s*\n\s+)(# 🔥🔥🔥 ENVIAR PARA DASHBOARD API 🔥🔥🔥.*?)(?=\n\s+except|\n\s+\S)'
    
    # Nova seção CORRETA
    new_section = '''log("✅ ORDEM EXECUTADA!", "SUCESSO")

            # 🔥🔥🔥 ENVIAR PARA DASHBOARD API 🔥🔥🔥
            if API_ENABLED:
                try:
                    log("📊 ENVIANDO TRADE PARA DASHBOARD...", "DASHBOARD")
                    # Criar dados para enviar
                    dados_api = {
                        "timestamp": datetime.now().strftime("%H:%M:%S"),
                        "direcao": "CALL",
                        "par_mt4": "EURUSD",
                        "preco": "0",
                        "valor": "2.00",
                        "tipo": "AUTO"
                    }
                    send_to_api(dados_api)
                except Exception as api_error:
                    log(f"⚠️  Erro ao enviar para dashboard: {api_error}", "ALERTA")'''
    
    # Substituir
    new_content = re.sub(pattern, r'\1' + new_section, content, flags=re.DOTALL)
    
    # Também corrigir a seção do callback principal
    pattern2 = r'(log\("✅ ORDEM ENVIADA! OOHH GLÓRIA!", "SUCESSO"\)\s*\n\s+)(else:)'
    new_section2 = '''log("✅ ORDEM ENVIADA! OOHH GLÓRIA!", "SUCESSO")

                # 🔥🔥🔥 ENVIAR PARA DASHBOARD API 🔥🔥🔥
                if API_ENABLED:
                    try:
                        log("📊 ENVIANDO TRADE PARA DASHBOARD...", "DASHBOARD")
                        send_to_api(dados)
                    except Exception as api_error:
                        log(f"⚠️  Erro ao enviar para dashboard: {api_error}", "ALERTA")
                
                else:'''
    
    new_content = re.sub(pattern2, r'\1' + new_section2, new_content, flags=re.DOTALL)
    
    # Escrever de volta
    with open('bengo_definitivo_integrated.py', 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print('✅ Arquivo completamente corrigido!')

if __name__ == '__main__':
    fix_complete()

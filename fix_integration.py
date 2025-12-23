# Script para corrigir o arquivo bengo_definitivo_integrated.py
import sys

def fix_file():
    # Ler o arquivo
    with open('bengo_definitivo_integrated.py', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # 1. Corrigir importação do mapeamento
    for i in range(len(lines)):
        if 'from config.mapeamento import' in lines[i]:
            lines[i] = lines[i].replace('from config.mapeamento import', 'from mapeamento import')
    
    # 2. Adicionar importação da API
    new_lines = []
    import_added = False
    
    for line in lines:
        new_lines.append(line)
        
        # Adicionar após 'from datetime import datetime'
        if not import_added and 'from datetime import datetime' in line:
            new_lines.append('\n')
            new_lines.append('# 🔗 INTEGRAÇÃO API BENGO - ADICIONADA PARA DASHBOARD\n')
            new_lines.append('# ============================================================================\n')
            new_lines.append('try:\n')
            new_lines.append('    from api_integration import send_to_api, test_connection, show_available_symbols\n')
            new_lines.append('    API_ENABLED = True\n')
            new_lines.append('    print("✅ INTEGRAÇÃO API BENGO CARREGADA! - GLÓRIA A DEUS!")\n')
            new_lines.append('    # Testar conexão com API\n')
            new_lines.append('    if test_connection():\n')
            new_lines.append('        print("✅ API CONECTADA! Trades serão enviados para dashboard.")\n')
            new_lines.append('        API_ENABLED = True\n')
            new_lines.append('    else:\n')
            new_lines.append('        print("⚠️  API NÃO CONECTADA. Dashboard desativado.")\n')
            new_lines.append('        API_ENABLED = False\n')
            new_lines.append('except Exception as e:\n')
            new_lines.append('    print(f"⚠️  Integração API não carregada: {e}")\n')
            new_lines.append('    print("   O robô funcionará normalmente, mas sem dashboard.")\n')
            new_lines.append('    API_ENABLED = False\n')
            new_lines.append('\n')
            import_added = True
    
    # 3. Escrever de volta
    with open('bengo_definitivo_integrated.py', 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    
    print('✅ Arquivo corrigido com sucesso!')

if __name__ == '__main__':
    fix_file()

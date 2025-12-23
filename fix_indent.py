import re

def fix_indentation():
    with open('bengo_definitivo_integrated.py', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Encontrar a seção problemática
    in_api_section = False
    api_section_start = -1
    
    for i, line in enumerate(lines):
        if 'ENVIAR PARA DASHBOARD API' in line:
            api_section_start = i
            break
    
    if api_section_start == -1:
        print("❌ Não encontrei a seção da API")
        return
    
    # Corrigir as próximas 15 linhas
    for i in range(api_section_start, min(api_section_start + 20, len(lines))):
        # Remover 4 espaços se a linha começar com muitos espaços
        if lines[i].startswith('                '):  # 16 espaços
            lines[i] = lines[i][4:]  # Remove 4 espaços
        elif lines[i].startswith('            '):  # 12 espaços
            lines[i] = lines[i]  # Mantém (já está correto)
    
    # Escrever de volta
    with open('bengo_definitivo_integrated.py', 'w', encoding='utf-8') as f:
        f.writelines(lines)
    
    print('✅ Indentação corrigida completamente!')

if __name__ == '__main__':
    fix_indentation()

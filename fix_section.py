def fix_section():
    with open('bengo_definitivo_integrated.py', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Corrigir da linha 245 em diante (índice 244)
    # Linha 246: '            if API_ENABLED:' (12 espaços) - OK
    # Linha 247: '            try:' - PRECISA de 16 espaços (4 a mais)
    
    lines[246] = '                try:\n'  # 16 espaços
    
    # Linha 248 está correta (16 espaços)
    # Linha 249 tem erro (20 espaços) - precisa voltar para 16
    lines[248] = '                # Criar dados para enviar\n'
    
    # Linhas 250-256 também têm 4 espaços extras
    for i in range(249, 256):
        if i < len(lines):
            # Remover 4 espaços do início se existirem
            if lines[i].startswith('                    '):
                lines[i] = lines[i][4:]
    
    # Escrever de volta
    with open('bengo_definitivo_integrated.py', 'w', encoding='utf-8') as f:
        f.writelines(lines)
    
    print('✅ Seção corrigida!')

fix_section()

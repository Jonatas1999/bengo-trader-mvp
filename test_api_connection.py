#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🧪 TESTE DE CONEXÃO API BENGO
"""

import sys
import os
from api_client import BengoAPIClient

print("🧪 Testando conexão com API BenGo...")
print("=" * 50)

# Criar cliente
client = BengoAPIClient()

# Testar conexão
results = client.test_connection()

print("\n📊 Resultados do Teste:")
print(f"  API Health: {'✅' if results['api_health'] else '❌'}")
print(f"  Authentication: {'✅' if results['authentication'] else '❌'}")
print(f"  Trade Creation: {'✅' if results['trade_creation'] else '❌'}")
print(f"  Timestamp: {results['timestamp']}")

if all([results['api_health'], results['authentication'], results['trade_creation']]):
    print("\n🎉 Todos os testes passaram! A integração está funcionando!")
else:
    print("\n⚠️  Alguns testes falharam. Verifique:")
    if not results['api_health']:
        print("  • A API está rodando? (http://localhost:8000)")
    if not results['authentication']:
        print("  • As credenciais de demo estão corretas?")
    if not results['trade_creation']:
        print("  • A API permite criação de trades?")
    
print("\n" + "=" * 50)

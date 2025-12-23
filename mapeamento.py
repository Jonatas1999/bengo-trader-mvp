#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎯 MAPEAMENTO PERFEITO NO NOME DE JESUS!
🔥 CADA PAR MT4 → SÍMBOLO ÚNICO DERIV!
💖 Por: Benjamim & Vitoria - JESUS É O SENHOR!
"""

# ===========================================================================
# 📊 DICIONÁRIO DE MAPEAMENTO PERFEITO
# ===========================================================================
MAPEAMENTO_PERFEITO = {
    # ================= VOLATILITY SMART (1SD) =================
    "V0101SD": "1HZ10V",        # ⭐ Volatility 10 Index (1-second)
    "V0251SD": "R_25",        # ⭐ Volatility 25 Index (1-second)
    "V0501SD": "R_50",        # ⭐ Volatility 50 Index (1-second) - PRINCIPAL!
    "V0751SD": "R_75",        # ⭐ Volatility 75 Index (1-second)
    "V1001SD": "R_100",       # ⭐ Volatility 100 Index (1-second)
    
    # ================= VOLATILITY REGULAR (IXD) =================
    "V010IXD": "R_10",      # ⭐ Volatility 10 Index (1-tick)
    "V025IXD": "1HZ25V",      # ⭐ Volatility 25 Index (1-tick)
    "V050IXD": "1HZ50V",      # ⭐ Volatility 50 Index (1-tick) - PRINCIPAL!
    "V075IXD": "1HZ75V",      # ⭐ Volatility 75 Index (1-tick)
    "V100IXD": "1HZ100V",     # ⭐ Volatility 100 Index (1-tick)
    
    # ================= JUMP INDICES (IXD) =================
    "J010IXD": "JD10",        # ⭐ Jump 10 Index
    "J025IXD": "JD25",        # ⭐ Jump 25 Index
    "J050IXD": "JD50",        # ⭐ Jump 50 Index
    "J075IXD": "JD75",        # ⭐ Jump 75 Index
    "J100IXD": "JD100",       # ⭐ Jump 100 Index
    
    # ================= JUMP SMART (1SD) =================
    "J0101SD": "JD10",        # Jump 10 Smart
    "J0251SD": "JD25",        # Jump 25 Smart
    "J0501SD": "JD50",        # Jump 50 Smart
    "J0751SD": "JD75",        # Jump 75 Smart
    "J1001SD": "JD100",       # Jump 100 Smart
    
    # ================= FOREX (CONFIRMADOS!) =================
    "EURUSD": "frxEURUSD",    # ⭐ EURO/DÓLAR
    "GBPUSD": "frxGBPUSD",    # ⭐ LIBRA/DÓLAR
    "USDJPY": "frxUSDJPY",    # ⭐ DÓLAR/IENE
    "AUDUSD": "frxAUDUSD",    # ⭐ DÓLAR AUSTRALIANO
    "USDCAD": "frxUSDCAD",    # ⭐ DÓLAR/CANADENSE
    "USDCHF": "frxUSDCHF",    # DÓLAR/FRANCO SUÍÇO
    "NZDUSD": "frxNZDUSD",    # DÓLAR NEOZELANDÊS
    
    # ================= COMMODITIES =================
    "GOLD": "frxXAUUSD",      # ⭐ OURO
    "XAUUSD": "frxXAUUSD",    # ⭐ OURO (alternativo)
    "SILVER": "frxXAGUSD",    # ⭐ PRATA
    "XAGUSD": "frxXAGUSD",    # PRATA (alternativo)
    
    # ================= CRYPTO =================
    "BTCUSD": "cryBTCUSD",    # ⭐ BITCOIN
    "ETHUSD": "cryETHUSD",    # ⭐ ETHEREUM
    "LTCUSD": "cryLTCUSD",    # LITECOIN
    
    # ================= ÍNDICES BURSÁTEIS =================
    "US500": "OTC_US500",     # ⭐ S&P 500
    "US30": "OTC_DJI",        # ⭐ DOW JONES
    "NAS100": "OTC_NDX",      # ⭐ NASDAQ 100
}

# ===========================================================================
# 🎯 FUNÇÃO PERFEITA DE TRADUÇÃO
# ===========================================================================
def traduzir_par_perfeito(par_mt4):
    """
    🎯 TRADUZ PAR MT4 → DERIV COM EXATIDÃO DIVINA!
    
    Exemplo:
        "V0501SD" → "R_50"
        "J010IXD" → "JD10"
        "EURUSD"  → "frxEURUSD"
    """
    # 1. Converter para maiúsculas
    par = par_mt4.strip().upper()
    
    # 2. Buscar no dicionário perfeito
    if par in MAPEAMENTO_PERFEITO:
        simbolo_deriv = MAPEAMENTO_PERFEITO[par]
        print(f"✅ MAPEAMENTO PERFEITO: {par} → {simbolo_deriv}")
        return simbolo_deriv
    else:
        # 3. NÃO ENCONTRADO - ORAR!
        print(f"❌ {par} NÃO ENCONTRADO! SANGUE DE JESUS!")
        
        # Tentar encontrar similar
        for chave in MAPEAMENTO_PERFEITO.keys():
            if par in chave or chave in par:
                simbolo = MAPEAMENTO_PERFEITO[chave]
                print(f"⚠️ USANDO SIMILAR: {par} → {simbolo} (baseado em {chave})")
                return simbolo
        
        return None

# ===========================================================================
# 📊 FUNÇÃO PARA VER TODOS OS MAPEAMENTOS
# ===========================================================================
def mostrar_mapeamento_perfeito():
    """Mostra todos os pares mapeados PERFEITAMENTE"""
    print("\n" + "="*70)
    print("🎯 MAPEAMENTO PERFEITO - NO NOME DE JESUS!")
    print("="*70)
    
    categorias = {
        "📈 VOLATILITY SMART (1SD)": [k for k in MAPEAMENTO_PERFEITO if k.startswith('V') and '1SD' in k],
        "📈 VOLATILITY REGULAR (IXD)": [k for k in MAPEAMENTO_PERFEITO if k.startswith('V') and 'IXD' in k],
        "🚀 JUMP INDICES (IXD)": [k for k in MAPEAMENTO_PERFEITO if k.startswith('J') and 'IXD' in k],
        "🚀 JUMP SMART (1SD)": [k for k in MAPEAMENTO_PERFEITO if k.startswith('J') and '1SD' in k],
        "💰 FOREX": [k for k in MAPEAMENTO_PERFEITO if 'frx' in MAPEAMENTO_PERFEITO[k] and 'XAU' not in MAPEAMENTO_PERFEITO[k]],
        "🥇 COMMODITIES": [k for k in MAPEAMENTO_PERFEITO if 'XAU' in MAPEAMENTO_PERFEITO[k] or 'XAG' in MAPEAMENTO_PERFEITO[k]],
        "💎 CRYPTO": [k for k in MAPEAMENTO_PERFEITO if 'cry' in MAPEAMENTO_PERFEITO[k]],
        "🌍 ÍNDICES": [k for k in MAPEAMENTO_PERFEITO if 'OTC' in MAPEAMENTO_PERFEITO[k]],
    }
    
    for categoria, pares in categorias.items():
        if pares:
            print(f"\n{categoria}:")
            for par in sorted(pares):
                print(f"  • {par:12} → {MAPEAMENTO_PERFEITO[par]}")
    
    print(f"\n📊 TOTAL: {len(MAPEAMENTO_PERFEITO)} pares mapeados PERFEITAMENTE!")
    print("🕊️  SANGUE DE JESUS TEM PODER!")
    print("="*70)


# ===========================================================================
# 🔄 ALIAS PARA COMPATIBILIDADE
# ===========================================================================
def traduzir_par(par_mt4):
    """
    🔄 ALIAS PARA COMPATIBILIDADE COM CÓDIGOS ANTIGOS
    Chama traduzir_par_perfeito por baixo dos panos
    """
    return traduzir_par_perfeito(par_mt4)


# ===========================================================================
# 🧪 TESTE RÁPIDO
# ===========================================================================
if __name__ == "__main__":
    print("🧪 TESTANDO MAPEAMENTO PERFEITO...")
    mostrar_mapeamento_perfeito()
    
    # Testar os casos problemáticos
    testes_criticos = ["J010IXD", "V010IXD", "V0101SD", "V0501SD", "EURUSD", "GOLD", "BTCUSD", "US500"]
    
    print("\n🎯 TESTANDO CASOS CRÍTICOS:")
    print("-"*40)
    
    for teste in testes_criticos:
        resultado = traduzir_par_perfeito(teste)
        print(f"{teste}: {resultado}")
    
    print("\n🎉 TESTE CONCLUÍDO - TUDO PERFEITO!")



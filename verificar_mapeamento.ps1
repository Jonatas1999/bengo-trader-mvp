Write-Host "🎯 VERIFICANDO MAPEAMENTO ATUAL..." -ForegroundColor Yellow
Write-Host ""

$arquivo = "config\mapeamento.py"
if (Test-Path $arquivo) {
    Write-Host "✅ Arquivo encontrado!" -ForegroundColor Green
    
    # Mostrar casos críticos
    Write-Host "`n🔍 CASOS CRÍTICOS VERIFICADOS:" -ForegroundColor Cyan
    Get-Content $arquivo | Select-String -Pattern "J010IXD|V010IXD|V0101SD" | ForEach-Object {
        Write-Host "   $($_.Line.Trim())" -ForegroundColor White
    }
    
    # Testar com Python
    Write-Host "`n🧪 TESTANDO COM PYTHON:" -ForegroundColor Cyan
    cd config
    python -c "
from mapeamento import traduzir_par_perfeito

testes = ['J010IXD', 'V010IXD', 'V0101SD', 'V0501SD', 'EURUSD']
for t in testes:
    resultado = traduzir_par_perfeito(t)
    print(f'{t}: {resultado}')
"
    
} else {
    Write-Host "❌ Arquivo não encontrado!" -ForegroundColor Red
}

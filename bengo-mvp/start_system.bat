@echo off
echo ========================================
echo   BENGO TRADING MVP - INICIALIZADOR
echo ========================================
echo.

echo 1. Ativando ambiente virtual Python...
call backend\venv\Scripts\activate.bat

echo 2. Iniciando Backend FastAPI (porta 8000)...
start "BenGo Backend" cmd /k "cd backend\app && uvicorn main_dashboard:app --reload --host 0.0.0.0 --port 8000"

echo 3. Aguardando backend iniciar...
timeout /t 3 /nobreak > nul

echo 4. Abrindo Dashboard no navegador...
start frontend\index.html

echo.
echo ========================================
echo   SISTEMA INICIADO!
echo   Backend API: http://localhost:8000
echo   Dashboard: frontend\index.html (aberto diretamente)
echo ========================================
echo.
echo PASSO A PASSO:
echo 1. No dashboard, clique em "Conectar"
echo 2. Execute trades no rob? MT4
echo 3. Veja resultados em tempo real!
echo.
pause

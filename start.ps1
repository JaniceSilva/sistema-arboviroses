# Script para iniciar o sistema completo
Write-Host "?? Iniciando Sistema de Arboviroses..." -ForegroundColor Green

# Iniciar backend em background
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd backend; .\venv\Scripts\Activate.ps1; python src\main.py"

# Aguardar um pouco para o backend iniciar
Start-Sleep -Seconds 3

# Iniciar frontend
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd frontend; npm start"

Write-Host "? Sistema iniciado!" -ForegroundColor Green
Write-Host "?? Frontend: http://localhost:3000" -ForegroundColor Cyan
Write-Host "?? Backend: http://localhost:8000" -ForegroundColor Cyan

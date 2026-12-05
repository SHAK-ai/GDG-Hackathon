$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
if (-not (Test-Path ".venv\Scripts\python.exe")) { python -m venv .venv; .venv\Scripts\python.exe -m pip install -r backend\requirements.txt }
if (-not (Test-Path "frontend\node_modules")) { Push-Location frontend; npm install; Pop-Location }
Write-Host "Backend: http://localhost:8000"
Write-Host "Frontend: http://localhost:5173"
$frontendPath = Join-Path $PSScriptRoot "frontend"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location -LiteralPath '$frontendPath'; npm run dev"
$env:PYTHONPATH = "backend"
& .venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --reload --port 8000

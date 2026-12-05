$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
if (-not (Test-Path ".venv\Scripts\python.exe")) { python -m venv .venv; .venv\Scripts\python.exe -m pip install -r backend\requirements.txt }
Write-Host "Backend: http://localhost:8000"
Write-Host "Frontend: run 'cd frontend; npm install; npm run dev' in another terminal"
$env:PYTHONPATH = "backend"
& .venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --reload --port 8000

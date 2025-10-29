# 1) Cria .venv se não existir
if (!(Test-Path ".\.venv\Scripts\python.exe")) {
    Write-Host "Creating .venv..." -ForegroundColor Cyan
    py -3 -m venv .venv
  }
  
  # 2) Atualiza pip
  .\.venv\Scripts\python.exe -m pip install --upgrade pip
  
  # 3) Instala dependências se houver requirements.txt
  if (Test-Path ".\requirements.txt") {
    Write-Host "Installing from requirements.txt..." -ForegroundColor Cyan
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
  } else {
    Write-Host "No requirements.txt found (skipping install)." -ForegroundColor Yellow
  }
  
  # 4) Dica final
  Write-Host "`nVenv ready. Terminal should show '(.venv)'. ✅" -ForegroundColor Green
  exit 0
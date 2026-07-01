# ============================================================================
# Script de inicialização dos 3 microsserviços (Windows / PowerShell)
# Cada serviço sobe em uma janela/processo independente, em sua própria porta.
# O script localiza o Python REAL (ignorando o atalho da Microsoft Store).
# ============================================================================

$ErrorActionPreference = "Stop"
$base = $PSScriptRoot

# --- Localiza o interpretador Python real -----------------------------------
function Find-Python {
    # 1) Instalação padrão do python.org (winget) no perfil do usuário
    $cand = Get-ChildItem "$env:LOCALAPPDATA\Programs\Python\Python3*\python.exe" -ErrorAction SilentlyContinue |
            Sort-Object FullName -Descending | Select-Object -First 1
    if ($cand) { return $cand.FullName }

    # 2) Launcher 'py'
    $py = Get-Command py -ErrorAction SilentlyContinue
    if ($py) { return "py" }

    # 3) 'python' no PATH, desde que NÃO seja o stub da Microsoft Store
    $p = Get-Command python -ErrorAction SilentlyContinue
    if ($p -and $p.Source -notmatch 'WindowsApps') { return $p.Source }

    throw "Python real nao encontrado. Instale em https://www.python.org/downloads/"
}

$python = Find-Python
Write-Host "Usando Python: $python" -ForegroundColor DarkGray

Write-Host "Iniciando os 3 microsservicos do Sistema Academico Distribuido..." -ForegroundColor Cyan

Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$base\servico_alunos';      & '$python' -m uvicorn main:app --port 8001"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$base\servico_disciplinas'; & '$python' -m uvicorn main:app --port 8002"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$base\servico_matriculas';  & '$python' -m uvicorn main:app --port 8003"

# --- Aguarda os serviços ficarem prontos (health-check com retentativas) -----
Write-Host "Aguardando os servicos ficarem prontos..." -ForegroundColor Yellow
$portas = @{ "Alunos" = 8001; "Disciplinas" = 8002; "Matriculas" = 8003 }
foreach ($nome in $portas.Keys) {
    $porta = $portas[$nome]
    $ok = $false
    foreach ($tentativa in 1..20) {
        try {
            Invoke-RestMethod "http://127.0.0.1:$porta/" -TimeoutSec 2 | Out-Null
            $ok = $true; break
        } catch { Start-Sleep -Milliseconds 700 }
    }
    if ($ok) { Write-Host ("  [OK]   {0,-12} http://localhost:{1}" -f $nome, $porta) -ForegroundColor Green }
    else     { Write-Host ("  [FALHA] {0,-11} porta {1} nao respondeu" -f $nome, $porta) -ForegroundColor Red }
}

# --- Sobe a Interface Web (servidor estatico na porta 8080) ------------------
Write-Host ""
Write-Host "Iniciando a Interface Web em http://localhost:8080 ..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$base'; & '$python' servir_interface.py"

Write-Host ""
Write-Host "Tudo no ar!" -ForegroundColor Green
Write-Host "  Interface Web ->  http://localhost:8080" -ForegroundColor Green
Write-Host "  APIs          ->  :8001 (Alunos)  :8002 (Disciplinas)  :8003 (Matriculas)" -ForegroundColor DarkGray

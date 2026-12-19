$installDir = "$env:LOCALAPPDATA\FolderSizeAnalyzer"
$repoRaw = "https://raw.githubusercontent.com/Kevinzin-tuga/Folder-size-analyzer/main"

Write-Host "A instalar/atualizar Folder-size-analyzer a partir do GitHub..." -ForegroundColor Cyan

if (-not (Test-Path $installDir)) {
    New-Item -ItemType Directory -Path $installDir | Out-Null
}

# Vai sempre buscar a versão mais recente do teu GitHub
Invoke-WebRequest -Uri "$repoRaw/analyzer.py" -OutFile "$installDir\analyzer.py" -UseBasicParsing

# Cria o comando global "pastas"
$cmdContent = "@echo off`npython `"$installDir\analyzer.py`" %*"
Set-Content -Path "$installDir\pastas.cmd" -Value $cmdContent -Encoding ASCII

# Adiciona ao PATH do utilizador (só se ainda não lá estiver)
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
if ($userPath -notlike "*$installDir*") {
    [Environment]::SetEnvironmentVariable("Path", "$userPath;$installDir", "User")
}

Write-Host "Concluido! Fecha e volta a abrir o PowerShell, depois escreve: pastas" -ForegroundColor Green

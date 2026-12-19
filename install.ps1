$installDir = "$env:LOCALAPPDATA\FolderSizeAnalyzer"
$repoRaw = "https://raw.githubusercontent.com/Kevinzin-tuga/Folder-size-analyzer/main"

Write-Host "A instalar o Folder-size-analyzer..." -ForegroundColor Cyan

# Criar a pasta de instalação
if (-not (Test-Path $installDir)) {
    New-Item -ItemType Directory -Path $installDir | Out-Null
}

# Descarregar o script principal direto do GitHub
Invoke-WebRequest -Uri "$repoRaw/analyzer.py" -OutFile "$installDir\analyzer.py" -UseBasicParsing

# Criar o comando global "pastas"
$cmdContent = "@echo off`npython `"$installDir\analyzer.py`" %*"
Set-Content -Path "$installDir\pastas.cmd" -Value $cmdContent

# Adicionar ao PATH do utilizador (se ainda não estiver)
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
if ($userPath -notlike "*$installDir*") {
    [Environment]::SetEnvironmentVariable("Path", "$userPath;$installDir", "User")
}

Write-Host "Instalado com sucesso!" -ForegroundColor Green
Write-Host "Fecha e volta a abrir o PowerShell, depois escreve: pastas" -ForegroundColor Yellow

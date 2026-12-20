$installDir = "$env:LOCALAPPDATA\FolderSizeAnalyzer"
$repoRaw = "https://raw.githubusercontent.com/Kevinzin-tuga/Folder-size-analyzer/main"

Write-Host "Installing/updating Folder-size-analyzer from GitHub..." -ForegroundColor Cyan

if (-not (Test-Path $installDir)) {
    New-Item -ItemType Directory -Path $installDir | Out-Null
}

# Vai sempre buscar a versão mais recente do teu GitHub
Invoke-WebRequest -Uri "$repoRaw/analyzer.py" -OutFile "$installDir\analyzer.py" -UseBasicParsing

# Cria o comando global "pastas"
$cmdContent = "@echo off`npython `"$installDir\analyzer.py`" %*"
Set-Content -Path "$installDir\Folders.cmd" -Value $cmdContent -Encoding ASCII

# Adiciona ao PATH do utilizador (só se ainda não lá estiver)
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
if ($userPath -notlike "*$installDir*") {
    [Environment]::SetEnvironmentVariable("Path", "$userPath;$installDir", "User")
}

Write-Host "Done! Close and reopen PowerShell, then type: Folders" -ForegroundColor Green

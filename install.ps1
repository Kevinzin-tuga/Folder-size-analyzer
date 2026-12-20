$installDir = "$env:LOCALAPPDATA\FolderSizeAnalyzer"
$repoRaw = "https://raw.githubusercontent.com/Kevinzin-tuga/Folder-size-analyzer/main"

Write-Host "Installing/updating Folder-size-analyzer from GitHub..." -ForegroundColor Cyan

if (-not (Test-Path $installDir)) {
    New-Item -ItemType Directory -Path $installDir | Out-Null
}

# Fetches the latest analyzer.py from GitHub
Invoke-WebRequest -Uri "$repoRaw/analyzer.py" -OutFile "$installDir\analyzer.py" -UseBasicParsing

# Creates the global "Folders" command
$cmdContent = "@echo off`r`npython `"$installDir\analyzer.py`" %*"
Set-Content -Path "$installDir\Folders.cmd" -Value $cmdContent -Encoding ASCII

# Adds install directory to the user PATH if not already present
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
if ($userPath -notlike "*$installDir*") {
    if ([string]::IsNullOrWhiteSpace($userPath)) {
        $newPath = $installDir
    } elseif ($userPath.EndsWith(";")) {
        $newPath = "$userPath$installDir"
    } else {
        $newPath = "$userPath;$installDir"
    }
    [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
}

Write-Host "Done!! Close and reopen PowerShell, then type: Folders" -ForegroundColor Green

# Folder-size-analyzer

A Python tool that calculates the size of each subfolder and displays a visual ASCII percentage bar.

## Installation (Windows PowerShell)

Open PowerShell and run:

```powershell
iwr -useb [https://raw.githubusercontent.com/Kevinzin-tuga/Folder-size-analyzer/main/install.ps1](https://raw.githubusercontent.com/Kevinzin-tuga/Folder-size-analyzer/main/install.ps1) | iex
```

## Requirements

* Windows
* Python 3 installed and added to `PATH`

## Usage

After installing, **close and reopen PowerShell**, then run:

* Analyze the current folder:
```powershell
pastas
```

* Analyze a specific folder:
```powershell
pastas "C:\path\to\folder"
```

## Example Output

```text
Tamanho das pastas em: C:\Projects

node_modules (1.20 GB)
 +------------------------+
  |#########************* |  40%
 +------------------------+

src (900.00 MB)
 +------------------------+
  |######**************** |  30%
 +------------------------+
```

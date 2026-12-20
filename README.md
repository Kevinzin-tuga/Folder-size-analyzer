# Folder-size-analyzer

A visual Python tool that calculates the size of each subfolder and displays a percentage bar.

## Install / Update (Windows PowerShell)

Open PowerShell and run:

```powershell
iwr -useb 'https://raw.githubusercontent.com/Kevinzin-tuga/Folder-size-analyzer/main/install.ps1' | iex
```

Run the same command again anytime to pull the latest update from GitHub.

## Usage

After installing, **close and reopen PowerShell**, then run:

```powershell
Folders
```

A window will open showing every subfolder with its size, a blue progress bar, and percentage. You can also click **"Choose Folder"** to pick any folder.

## Pro-tip (Optional)

Create a text file on your Desktop, name it **Folder-size-analyzer.txt**, open it and paste this:

```bat
@echo off
python "%LOCALAPPDATA%\FolderSizeAnalyzer\analyzer.py" %*
```

Then rename the file to **Folder-size-analyzer.bat** *(make sure file extensions are visible in Windows so it doesn't stay as `.bat.txt`)* — now you have a quick shortcut to open the Folder Size Analyzer, and you can even drag and drop any folder onto it! ;)

###### The tool may take some time to display the results, or it might even appear to crash; please wait a moment—it will be ready after a few minutes. This is because the tool analyzes all the files within the selected folder. Naturally, the larger the folder, the longer the process may take.

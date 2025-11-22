# TikTok Downloader - PowerShell Launcher
# Launch GUI with correct Python environment

Write-Host "Starting TikTok Video Downloader GUI..." -ForegroundColor Green
Write-Host ""

# Check if virtual environment exists
if (-not (Test-Path ".venv\Scripts\python.exe")) {
    Write-Host "ERROR: Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please run: python -m venv .venv" -ForegroundColor Yellow
    Write-Host "Then: .venv\Scripts\pip install -r requirements.txt" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Launch GUI
& .venv\Scripts\python.exe gui_downloader.py

# Pause only if there was an error
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "An error occurred." -ForegroundColor Red
    Read-Host "Press Enter to exit"
}

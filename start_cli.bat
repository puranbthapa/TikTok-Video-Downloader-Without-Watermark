@echo off
REM TikTok Downloader CLI Launcher

echo Starting TikTok Video Downloader (CLI)...
echo.

if not exist ".venv\Scripts\python.exe" (
    echo ERROR: Virtual environment not found!
    pause
    exit /b 1
)

.venv\Scripts\python.exe tiktok_downloader.py

pause

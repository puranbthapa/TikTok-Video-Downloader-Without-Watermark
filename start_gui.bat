@echo off
REM TikTok Downloader GUI Launcher
REM This ensures the GUI runs with the correct Python environment

echo Starting TikTok Video Downloader GUI...
echo.

REM Check if virtual environment exists
if not exist ".venv\Scripts\python.exe" (
    echo ERROR: Virtual environment not found!
    echo Please run: python -m venv .venv
    echo Then: .venv\Scripts\pip install -r requirements.txt
    pause
    exit /b 1
)

REM Launch GUI with virtual environment Python
.venv\Scripts\python.exe gui_downloader.py

REM Pause only if there was an error
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo An error occurred. Press any key to exit...
    pause >nul
)

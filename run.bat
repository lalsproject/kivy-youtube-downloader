@echo off
echo ========================================
echo   YouTube Downloader - Kivy App
echo ========================================
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Run the application
python main.py

REM Deactivate when done
deactivate

pause

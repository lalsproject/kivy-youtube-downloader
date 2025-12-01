@echo off
echo ========================================
echo   Download FFmpeg untuk MP3 Support
echo ========================================
echo.

call venv\Scripts\activate.bat
python download_ffmpeg.py
deactivate

pause

@echo off
echo ========================================
echo   Setup YouTube Downloader
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python tidak ditemukan!
    echo Silakan install Python dari python.org
    pause
    exit /b 1
)

REM Create virtual environment if not exists
if not exist "venv" (
    echo Membuat virtual environment...
    python -m venv venv
    echo Virtual environment berhasil dibuat!
) else (
    echo Virtual environment sudah ada.
)

echo.
echo Mengaktifkan virtual environment...
call venv\Scripts\activate.bat

echo.
echo Mengupgrade pip...
python -m pip install --upgrade pip wheel setuptools

echo.
echo Installing dependencies...
echo.

REM Install Kivy dependencies first
echo Installing Kivy dependencies...
pip install kivy_deps.sdl2==0.8.0 kivy_deps.glew==0.3.1 kivy_deps.sdl2_dev==0.8.0 kivy_deps.glew_dev==0.3.1

echo.
echo Installing Kivy...
pip install kivy

echo.
echo Installing yt-dlp dan dependencies lainnya...
pip install yt-dlp Pillow

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo Untuk menjalankan aplikasi, double-click: run.bat
echo Atau ketik: run.bat
echo.

deactivate
pause

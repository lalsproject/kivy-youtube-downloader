@echo off
echo ========================================
echo   Build Executable (.exe)
echo ========================================
echo.

call venv\Scripts\activate.bat

echo Installing PyInstaller...
pip install pyinstaller

echo.
echo Building executable...
echo.

pyinstaller --name="YouTube Downloader" ^
    --onefile ^
    --windowed ^
    --add-data "venv/Lib/site-packages/kivy;kivy" ^
    --hidden-import=kivy ^
    --hidden-import=yt_dlp ^
    --hidden-import=PIL ^
    main.py

echo.
echo ========================================
echo   Build Complete!
echo ========================================
echo.
echo File .exe ada di folder: dist\
echo Nama file: "YouTube Downloader.exe"
echo.
echo Catatan: Copy ffmpeg.exe ke folder yang sama
echo dengan .exe jika ingin support MP3
echo.

deactivate
pause

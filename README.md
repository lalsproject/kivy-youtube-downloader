# YouTube Downloader - Kivy Desktop App

Aplikasi desktop Windows untuk download video YouTube dalam format MP4 (video) atau MP3 (audio).

## Fitur
- ✅ Download video YouTube dalam format MP4
- ✅ Extract audio dalam format MP3
- ✅ Progress bar realtime
- ✅ Pilih lokasi download
- ✅ Support Windows 32bit & 64bit
- ✅ Antarmuka modern dan mudah digunakan

## Cara Install

1. **Pastikan Python 3.8+ sudah terinstall**
   ```bash
   python --version
   ```

2. **Jalankan script setup (sudah termasuk venv)**
   ```bash
   setup.bat
   ```

## Cara Menggunakan

1. **Jalankan aplikasi:**
   ```bash
   run.bat
   ```

2. **Di aplikasi:**
   - Paste URL YouTube
   - Pilih format (MP4 atau MP3)
   - Pilih folder tujuan (opsional, default: Downloads)
   - Klik "Download"

## Dependencies
- kivy >= 2.3.0
- yt-dlp (YouTube downloader)
- Pillow (Image processing)

## Catatan untuk MP3
Untuk download MP3, aplikasi memerlukan FFmpeg. Jika belum terinstall:
1. Download FFmpeg dari: https://github.com/BtbN/FFmpeg-Builds/releases
2. Extract dan tambahkan ke PATH Windows
3. Atau letakkan ffmpeg.exe di folder aplikasi ini

## Troubleshooting

### Error saat download MP3
- Install FFmpeg (lihat catatan di atas)

### Aplikasi tidak bisa dijalankan
- Pastikan virtual environment aktif
- Reinstall dependencies: `venv\Scripts\pip install -r requirements.txt`

### Download gagal
- Periksa koneksi internet
- Pastikan URL YouTube valid
- Coba format yang berbeda (MP4/MP3)

## Build Executable (Optional)

Untuk membuat file .exe yang bisa dijalankan tanpa Python:

```bash
venv\Scripts\pip install pyinstaller
venv\Scripts\pyinstaller --onefile --windowed --icon=icon.ico main.py
```

File .exe akan ada di folder `dist/`

## License
Free to use

## Author
Created with ❤️ using Kivy framework

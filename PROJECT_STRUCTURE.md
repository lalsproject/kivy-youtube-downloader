# YouTube Downloader - Project Structure

```
fletyt/
│
├── 📱 APLIKASI UTAMA
│   ├── main.py                  # Source code aplikasi Kivy
│   └── requirements.txt         # Python dependencies
│
├── 🚀 BATCH SCRIPTS
│   ├── setup.bat               # Setup & install dependencies
│   ├── run.bat                 # Jalankan aplikasi
│   ├── install_ffmpeg.bat      # Install FFmpeg untuk MP3
│   └── build_exe.bat           # Build executable (.exe)
│
├── 🛠️ UTILITIES
│   └── download_ffmpeg.py      # Script download FFmpeg otomatis
│
├── 📚 DOKUMENTASI
│   ├── README.md               # Dokumentasi project
│   ├── PANDUAN.md              # Panduan lengkap bahasa Indonesia
│   ├── QUICK_START.txt         # Quick start guide
│   └── PROJECT_STRUCTURE.md    # File ini
│
├── ⚙️ KONFIGURASI
│   └── .gitignore             # Git ignore file
│
└── 📦 VIRTUAL ENVIRONMENT
    └── venv/                   # Python virtual environment
        ├── Scripts/
        ├── Lib/
        └── ...

```

## 📋 Deskripsi File

### Aplikasi Utama
- **main.py**: Aplikasi YouTube Downloader dengan GUI Kivy
  - Support MP4 (video) dan MP3 (audio)
  - Progress bar realtime
  - File browser untuk pilih folder download
  
### Batch Scripts
- **setup.bat**: Setup awal aplikasi
  - Membuat virtual environment
  - Install Python dependencies
  - Setup Kivy dan yt-dlp
  
- **run.bat**: Menjalankan aplikasi
  - Aktivasi venv
  - Jalankan main.py
  
- **install_ffmpeg.bat**: Install FFmpeg
  - Download FFmpeg essentials
  - Extract ke folder project
  - Diperlukan untuk convert MP3
  
- **build_exe.bat**: Build standalone executable
  - Install PyInstaller
  - Compile ke file .exe
  - Output di folder dist/

### Dependencies
```
kivy[base]==2.3.0       # GUI Framework
kivy_deps.sdl2==0.8.0   # Kivy SDL2 dependencies
kivy_deps.glew==0.3.1   # Kivy OpenGL dependencies
yt-dlp                  # YouTube downloader engine
Pillow                  # Image processing library
```

## 🔄 Workflow Penggunaan

### First Time Setup
1. Jalankan `setup.bat`
2. Jalankan `install_ffmpeg.bat` (opsional, untuk MP3)
3. Jalankan `run.bat`

### Daily Usage
1. Jalankan `run.bat`
2. Gunakan aplikasi
3. Close aplikasi

### Build Distributable
1. Jalankan `build_exe.bat`
2. Ambil file dari folder `dist/`
3. Distribusikan file .exe

## 💾 Storage Requirements
- Application: ~5 MB
- Virtual Environment: ~200 MB
- FFmpeg (optional): ~100 MB
- Total: ~300-350 MB

## 🎯 Features
✅ Download YouTube videos (MP4)
✅ Extract audio only (MP3)
✅ Real-time progress tracking
✅ Custom download location
✅ Modern GUI dengan Kivy
✅ Support Windows 32bit & 64bit
✅ Threading untuk prevent UI freeze
✅ Error handling & user feedback

## 🔧 Technical Stack
- **Language**: Python 3.8+
- **GUI Framework**: Kivy 2.3+
- **Download Engine**: yt-dlp
- **Audio Conversion**: FFmpeg
- **Threading**: Python threading module
- **Build Tool**: PyInstaller (optional)

## 📦 Distribution Options

### Option 1: Source Distribution
Distribusikan folder lengkap, user menjalankan `setup.bat` dan `run.bat`

### Option 2: Executable Distribution
1. Jalankan `build_exe.bat`
2. Ambil `dist/YouTube Downloader.exe`
3. Include `ffmpeg.exe` jika perlu
4. Distribusikan file .exe

## 🔐 Security Notes
- Aplikasi hanya download dari YouTube
- Tidak ada data collection
- Tidak ada internet permission selain download
- Source code terbuka untuk review

## 📈 Future Enhancements
Potential features untuk versi berikutnya:
- [ ] Playlist support
- [ ] Resume download capability
- [ ] Download queue
- [ ] Quality selection
- [ ] Subtitle download
- [ ] Multiple format export
- [ ] Dark/Light theme toggle
- [ ] Download history
- [ ] Speed limiter
- [ ] Proxy support

## 🐛 Known Issues
- Large files might take time to process
- Some region-restricted videos might fail
- MP3 conversion requires FFmpeg

## 🤝 Contributing
Feel free to fork dan improve aplikasi ini!

---
Last Updated: 2025-12-02
Version: 1.0.0

# PANDUAN LENGKAP - YouTube Downloader

## 📋 Daftar Isi
1. [Instalasi](#instalasi)
2. [Cara Menggunakan](#cara-menggunakan)
3. [Troubleshooting](#troubleshooting)
4. [Build Executable](#build-executable)
5. [FAQ](#faq)

---

## 🔧 Instalasi

### Persiapan
Pastikan Python 3.8 atau lebih baru sudah terinstall:
```bash
python --version
```

### Setup Otomatis (RECOMMENDED)
Jalankan file `setup.bat` dengan double-click atau:
```bash
setup.bat
```

Script ini akan:
- Membuat virtual environment
- Install semua dependencies
- Setup Kivy framework
- Install yt-dlp

### Install FFmpeg (untuk MP3)
Untuk download format MP3, Anda perlu FFmpeg:

**Cara Otomatis:**
```bash
install_ffmpeg.bat
```

**Cara Manual:**
1. Download dari: https://www.gyan.dev/ffmpeg/builds/
2. Pilih "ffmpeg-release-essentials.zip"
3. Extract file
4. Copy `ffmpeg.exe` dan `ffprobe.exe` ke folder aplikasi ini

---

## 🚀 Cara Menggunakan

### Menjalankan Aplikasi
Double-click `run.bat` atau jalankan:
```bash
run.bat
```

### Langkah-langkah Download
1. **Buka aplikasi** dengan `run.bat`
2. **Copy URL YouTube** yang ingin di-download
3. **Paste URL** ke kolom "YouTube URL"
4. **Pilih Format**:
   - `MP4 (Video)` - untuk download video lengkap
   - `MP3 (Audio)` - untuk extract audio saja
5. **Pilih Folder** (opsional)
   - Default: folder Downloads
   - Klik "Browse" untuk ganti folder
6. **Klik "Download"**
7. **Tunggu proses selesai** - progress akan muncul di progress bar

### Contoh URL yang Didukung
- https://www.youtube.com/watch?v=VIDEO_ID
- https://youtu.be/VIDEO_ID
- https://www.youtube.com/watch?v=VIDEO_ID&list=PLAYLIST_ID

---

## 🔍 Troubleshooting

### Error: 'str' object has no attribute write
**Solusi:** Sudah diperbaiki di versi terbaru. Update file `main.py` dengan versi terbaru.

### Error: FFmpeg not found (saat download MP3)
**Penyebab:** FFmpeg belum terinstall

**Solusi:**
1. Jalankan `install_ffmpeg.bat`
2. Atau download manual FFmpeg
3. Pastikan `ffmpeg.exe` ada di folder yang sama dengan `main.py`

### Download Gagal / Error HTTP
**Kemungkinan Penyebab:**
- Koneksi internet bermasalah
- Video bersifat private/restricted
- URL tidak valid
- Video sudah dihapus

**Solusi:**
1. Periksa koneksi internet
2. Coba URL video lain
3. Pastikan video bisa diakses publik
4. Update yt-dlp: `venv\Scripts\pip install -U yt-dlp`

### Progress Bar Tidak Bergerak
**Penyebab:** Video sangat besar atau koneksi lambat

**Solusi:** 
- Tunggu beberapa saat
- Download akan tetap berjalan di background
- Check folder download untuk melihat file

### Aplikasi Tidak Bisa Dibuka
**Solusi 1 - Reinstall Dependencies:**
```bash
venv\Scripts\pip install --force-reinstall -r requirements.txt
```

**Solusi 2 - Hapus dan Setup Ulang:**
```bash
# Hapus folder venv
rmdir /s venv

# Jalankan setup ulang
setup.bat
```

### Video Downloaded tapi Format Salah
**MP4 Issue:** Pilih `MP4 (Video)` bukan `MP3 (Audio)`

**MP3 Issue:** 
1. Pilih `MP3 (Audio)`
2. Pastikan FFmpeg terinstall
3. File hasil akan berformat `.mp3`

---

## 📦 Build Executable

### Membuat File .EXE
Untuk membuat aplikasi standalone (tidak perlu install Python):

```bash
build_exe.bat
```

File .exe akan ada di folder `dist/YouTube Downloader.exe`

### Catatan Build
- File .exe bisa dijalankan di komputer Windows lain
- Ukuran file sekitar 50-100 MB
- Untuk support MP3, copy `ffmpeg.exe` ke folder yang sama dengan .exe

### Build Manual dengan PyInstaller
```bash
venv\Scripts\activate
pip install pyinstaller
pyinstaller --name="YouTube Downloader" --onefile --windowed main.py
```

---

## ❓ FAQ

### Q: Apakah perlu koneksi internet?
A: Ya, untuk download video dari YouTube

### Q: Bisa download playlist?
A: Saat ini hanya support single video. Untuk playlist, download satu per satu.

### Q: File download disimpan dimana?
A: Default di folder Downloads, atau bisa pilih folder sendiri

### Q: Apakah legal?
A: Gunakan hanya untuk video yang Anda miliki hak-nya atau untuk penggunaan pribadi.

### Q: Support video 4K?
A: Ya, akan download quality terbaik yang tersedia

### Q: Ukuran file yang bisa di-download?
A: Tidak ada batasan, tergantung storage komputer Anda

### Q: Bisa pause/resume download?
A: Belum support pause/resume. Jika gagal, harus download ulang.

### Q: Support website lain selain YouTube?
A: Saat ini hanya optimized untuk YouTube. Website lain mungkin work tapi tidak dijamin.

---

## 📝 Tips & Tricks

### Download Quality Terbaik
- Pilih format MP4
- Pastikan koneksi internet stabil
- Aplikasi akan otomatis pilih quality terbaik

### Download Cepat
- Gunakan koneksi internet yang stabil
- Close aplikasi lain yang menggunakan bandwidth
- Pilih server/lokasi download terdekat

### Menghemat Storage
- Pilih MP3 jika hanya butuh audio
- MP3 ukurannya lebih kecil dari MP4

### Batch Download
- Buka aplikasi
- Download video pertama
- Setelah selesai, langsung masukkan URL berikutnya
- Ulangi

---

## 🆘 Dukungan

Jika masih ada masalah:
1. Baca semua section Troubleshooting di atas
2. Update yt-dlp: `venv\Scripts\pip install -U yt-dlp`
3. Update pip: `venv\Scripts\python -m pip install --upgrade pip`
4. Reinstall aplikasi dengan menjalankan `setup.bat` ulang

---

## 📄 Lisensi
Free to use for personal projects

Dibuat dengan ❤️ menggunakan:
- Python 3
- Kivy Framework
- yt-dlp

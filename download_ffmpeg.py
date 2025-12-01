import urllib.request
import zipfile
import os
import shutil
from pathlib import Path

def download_ffmpeg():
    """Download and extract FFmpeg for Windows"""
    print("=" * 50)
    print("  FFmpeg Downloader untuk Windows")
    print("=" * 50)
    print()
    
    # FFmpeg URL untuk Windows (essentials build)
    # Gunakan build yang lebih kecil untuk kemudahan
    ffmpeg_url = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
    
    download_path = "ffmpeg.zip"
    extract_path = "ffmpeg_temp"
    
    try:
        print("Downloading FFmpeg...")
        print(f"URL: {ffmpeg_url}")
        print()
        
        # Download with progress
        def reporthook(count, block_size, total_size):
            percent = int(count * block_size * 100 / total_size)
            print(f"\rProgress: {percent}%", end='', flush=True)
        
        urllib.request.urlretrieve(ffmpeg_url, download_path, reporthook)
        print("\n✓ Download complete!")
        
        print("\nExtracting FFmpeg...")
        with zipfile.ZipFile(download_path, 'r') as zip_ref:
            zip_ref.extractall(extract_path)
        print("✓ Extraction complete!")
        
        # Find ffmpeg.exe in extracted files
        print("\nCopying FFmpeg binaries...")
        for root, dirs, files in os.walk(extract_path):
            if 'ffmpeg.exe' in files:
                ffmpeg_bin_path = Path(root)
                shutil.copy(ffmpeg_bin_path / 'ffmpeg.exe', 'ffmpeg.exe')
                shutil.copy(ffmpeg_bin_path / 'ffprobe.exe', 'ffprobe.exe')
                print("✓ FFmpeg binaries copied!")
                break
        
        # Cleanup
        print("\nCleaning up...")
        os.remove(download_path)
        shutil.rmtree(extract_path)
        print("✓ Cleanup complete!")
        
        print()
        print("=" * 50)
        print("  FFmpeg berhasil diinstall!")
        print("  Sekarang Anda bisa download MP3")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        print("\nJika download gagal, Anda bisa download manual:")
        print("1. Buka: https://www.gyan.dev/ffmpeg/builds/")
        print("2. Download 'ffmpeg-release-essentials.zip'")
        print("3. Extract dan copy ffmpeg.exe ke folder ini")
        
        # Cleanup on error
        if os.path.exists(download_path):
            os.remove(download_path)
        if os.path.exists(extract_path):
            shutil.rmtree(extract_path)

if __name__ == '__main__':
    download_ffmpeg()
    input("\nTekan Enter untuk keluar...")

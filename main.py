import os
import threading
import urllib.parse
import shutil
from pathlib import Path
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.progressbar import ProgressBar
from kivy.uix.spinner import Spinner
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, Rectangle
import yt_dlp

class MyLogger:
    def debug(self, msg): pass
    def warning(self, msg): pass
    def error(self, msg): print(msg)

class DownloadItem(BoxLayout):
    def __init__(self, url, format_type, resolution, download_path, remove_callback, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.size_hint_y = None
        self.height = 110
        self.padding = 10
        self.spacing = 5
        
        # Data
        self.url = url
        self.format_type = format_type
        self.resolution = resolution
        self.download_path = download_path
        self.remove_callback = remove_callback
        self.is_cancelled = False
        self.is_finished = False
        
        # Background
        with self.canvas.before:
            Color(0.15, 0.15, 0.2, 1)
            self.rect = Rectangle(pos=self.pos, size=self.size)
        self.bind(pos=self.update_rect, size=self.update_rect)
        
        # Top Row: Title and Buttons
        top_row = BoxLayout(size_hint_y=None, height=30, spacing=10)
        self.title_label = Label(
            text=url, 
            size_hint_x=0.7, 
            halign='left', 
            valign='middle', 
            shorten=True,
            color=(0.9, 0.9, 0.9, 1)
        )
        self.title_label.bind(size=self.title_label.setter('text_size'))
        
        self.action_btn = Button(
            text='Cancel', 
            size_hint_x=0.3, 
            background_color=(1, 0.3, 0.3, 1),
            font_size='12sp'
        )
        self.action_btn.bind(on_press=self.on_action_press)
        
        top_row.add_widget(self.title_label)
        top_row.add_widget(self.action_btn)
        self.add_widget(top_row)
        
        # Progress Bar
        self.progress_bar = ProgressBar(max=100, size_hint_y=None, height=10)
        self.add_widget(self.progress_bar)
        
        # Status Label
        self.status_label = Label(
            text='Waiting...', 
            font_size='11sp', 
            size_hint_y=None, 
            height=20, 
            color=(0.7, 0.7, 0.7, 1),
            halign='left'
        )
        self.status_label.bind(size=self.status_label.setter('text_size'))
        self.add_widget(self.status_label)
        
        # Separator line
        with self.canvas.after:
            Color(0.3, 0.3, 0.3, 1)
            Rectangle(pos=(self.x, self.y), size=(self.width, 1))

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size

    def on_action_press(self, instance):
        if self.is_finished or self.is_cancelled:
            # If finished/cancelled, button acts as "Remove"
            self.remove_callback(self)
        else:
            # If running, button acts as "Cancel"
            self.is_cancelled = True
            self.action_btn.disabled = True
            self.action_btn.text = 'Cancelling...'
            self.update_status('Stopping download...')

    def update_ui_status(self, dt, status, progress=None, title=None):
        self.status_label.text = status
        if progress is not None:
            self.progress_bar.value = progress
        if title:
            self.title_label.text = title

    def set_finished(self, success=True):
        self.is_finished = True
        self.action_btn.disabled = False
        self.action_btn.text = 'Hapus'
        self.action_btn.background_color = (0.5, 0.5, 0.5, 1)
        
        if success:
            self.progress_bar.value = 100
        else:
            self.progress_bar.value = 0

    def check_ffmpeg(self):
        if os.path.exists('ffmpeg.exe'): return True
        if shutil.which('ffmpeg'): return True
        return False

    def progress_hook(self, d):
        if self.is_cancelled:
            raise Exception("Download Cancelled by User")
            
        if d['status'] == 'downloading':
            try:
                if 'downloaded_bytes' in d and 'total_bytes' in d:
                    p = (d['downloaded_bytes'] / d['total_bytes']) * 100
                elif 'downloaded_bytes' in d and 'total_bytes_estimate' in d:
                    p = (d['downloaded_bytes'] / d['total_bytes_estimate']) * 100
                else:
                    p = 0
                
                speed = d.get('speed', 0)
                speed_str = f"{speed / 1024 / 1024:.2f} MB/s" if speed else "N/A"
                status = f"Downloading: {p:.1f}% ({speed_str})"
                
                Clock.schedule_once(lambda dt: self.update_ui_status(dt, status, p), 0)
            except:
                pass
        elif d['status'] == 'finished':
            Clock.schedule_once(lambda dt: self.update_ui_status(dt, 'Processing file...'), 0)

    def start(self):
        threading.Thread(target=self.run_download, daemon=True).start()

    def run_download(self):
        try:
            Clock.schedule_once(lambda dt: self.update_ui_status(dt, 'Starting...'), 0)
            
            os.makedirs(self.download_path, exist_ok=True)
            has_ffmpeg = self.check_ffmpeg()
            
            base_opts = {
                'outtmpl': os.path.join(self.download_path, '%(title)s.%(ext)s'),
                'progress_hooks': [self.progress_hook],
                'logger': MyLogger(),
                'quiet': True,
                'no_warnings': True,
                'ignoreerrors': False,
                'nocheckcertificate': True,
            }
            
            if self.format_type == 'MP3 (Audio)':
                if not has_ffmpeg:
                    raise Exception("FFmpeg missing! Run install_ffmpeg.bat")
                ydl_opts = {
                    **base_opts,
                    'format': 'bestaudio/best',
                    'postprocessors': [{'key': 'FFmpegExtractAudio','preferredcodec': 'mp3','preferredquality': '192'}],
                    'prefer_ffmpeg': True,
                    'keepvideo': False,
                }
            else:
                if not has_ffmpeg:
                    Clock.schedule_once(lambda dt: self.update_ui_status(dt, '⚠️ No FFmpeg. Max 720p mode.'), 0)
                    ydl_opts = {**base_opts, 'format': 'best[ext=mp4]/best'}
                else:
                    if self.resolution == 'Best':
                        fmt = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
                    else:
                        res = self.resolution.replace('p', '')
                        fmt = f'bestvideo[height<={res}][ext=mp4]+bestaudio[ext=m4a]/best[height<={res}][ext=mp4]/best'
                    ydl_opts = {**base_opts, 'format': fmt, 'merge_output_format': 'mp4'}

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(self.url, download=True)
                title = info.get('title', 'Unknown')
                Clock.schedule_once(lambda dt: self.update_ui_status(dt, '✓ Selesai!', 100, title), 0)
                Clock.schedule_once(lambda dt: self.set_finished(True), 0)

        except Exception as e:
            msg = str(e)
            if "Download Cancelled" in msg:
                status = "✗ Cancelled"
            else:
                status = f"✗ Error: {msg[:50]}..."
            Clock.schedule_once(lambda dt: self.update_ui_status(dt, status, 0), 0)
            Clock.schedule_once(lambda dt: self.set_finished(False), 0)

class YouTubeDownloaderApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.download_path = str(Path.home() / "Downloads")
        
    def clean_url(self, url):
        try:
            parsed = urllib.parse.urlparse(url)
            if 'youtube.com' in parsed.netloc:
                query = urllib.parse.parse_qs(parsed.query)
                if 'v' in query: return f'https://www.youtube.com/watch?v={query["v"][0]}'
            elif 'youtu.be' in parsed.netloc:
                vid = parsed.path.lstrip('/')
                if '?' in vid: vid = vid.split('?')[0]
                return f'https://www.youtube.com/watch?v={vid}'
        except: pass
        return url
        
    def build(self):
        Window.clearcolor = (0.1, 0.1, 0.12, 1)
        Window.size = (700, 700)
        Window.resizable = False
        
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Header
        main_layout.add_widget(Label(
            text='YouTube Downloader', font_size='28sp', size_hint_y=None, height=50,
            color=(0.2, 0.7, 1, 1), bold=True
        ))
        
        # Input Area
        input_box = BoxLayout(orientation='vertical', size_hint_y=None, height=180, spacing=10)
        
        # URL
        input_box.add_widget(Label(text='YouTube URL:', size_hint_y=None, height=20, color=(0.9,0.9,0.9,1)))
        self.url_input = TextInput(
            hint_text='Paste URL di sini...', multiline=False, size_hint_y=None, height=40,
            background_color=(0.2, 0.2, 0.25, 1), foreground_color=(1, 1, 1, 1), padding=[10, 10]
        )
        input_box.add_widget(self.url_input)
        
        # Settings
        settings_box = BoxLayout(size_hint_y=None, height=40, spacing=10)
        
        # Format
        settings_box.add_widget(Label(text='Format:', size_hint_x=0.2))
        self.format_spinner = Spinner(
            text='MP4 (Video)', values=('MP4 (Video)', 'MP3 (Audio)'),
            size_hint_x=0.3, background_color=(0.2, 0.7, 1, 1)
        )
        self.format_spinner.bind(text=self.on_format_change)
        settings_box.add_widget(self.format_spinner)
        
        # Resolution
        settings_box.add_widget(Label(text='Res:', size_hint_x=0.2))
        self.res_spinner = Spinner(
            text='Best', values=('Best', '1080p', '720p', '480p', '360p'),
            size_hint_x=0.3, background_color=(0.2, 0.7, 1, 1)
        )
        settings_box.add_widget(self.res_spinner)
        input_box.add_widget(settings_box)
        
        # Path
        path_box = BoxLayout(size_hint_y=None, height=40, spacing=10)
        self.path_input = TextInput(
            text=self.download_path, multiline=False, size_hint_x=0.7,
            background_color=(0.2, 0.2, 0.25, 1), foreground_color=(1, 1, 1, 1)
        )
        path_box.add_widget(self.path_input)
        browse_btn = Button(text='Browse', size_hint_x=0.3, background_color=(0.3, 0.3, 0.35, 1))
        browse_btn.bind(on_press=self.browse_folder)
        path_box.add_widget(browse_btn)
        input_box.add_widget(path_box)
        
        main_layout.add_widget(input_box)
        
        # Add Download Button
        self.add_btn = Button(
            text='+ Tambah ke Antrian Download',
            size_hint_y=None, height=45,
            background_color=(0.2, 0.8, 0.2, 1),
            font_size='16sp', bold=True
        )
        self.add_btn.bind(on_press=self.add_download)
        main_layout.add_widget(self.add_btn)
        
        # Downloads List Area Header
        list_header = BoxLayout(size_hint_y=None, height=30, spacing=10)
        
        list_label = Label(
            text='Daftar Download:', 
            size_hint_x=0.7, 
            halign='left', 
            text_size=(None, None),
            color=(0.8, 0.8, 0.8, 1)
        )
        list_label.bind(size=lambda s, w: setattr(s, 'text_size', (w[0], None)))
        list_header.add_widget(list_label)
        
        clear_btn = Button(
            text='Clear Completed', 
            size_hint_x=0.3, 
            background_color=(0.3, 0.3, 0.35, 1),
            font_size='11sp'
        )
        clear_btn.bind(on_press=self.clear_completed)
        list_header.add_widget(clear_btn)
        
        main_layout.add_widget(list_header)
        
        # ScrollView for downloads
        self.scroll_view = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.downloads_layout = BoxLayout(orientation='vertical', size_hint_y=None, spacing=10)
        self.downloads_layout.bind(minimum_height=self.downloads_layout.setter('height'))
        
        self.scroll_view.add_widget(self.downloads_layout)
        main_layout.add_widget(self.scroll_view)
        
        # Footer
        main_layout.add_widget(Label(
            text='Dibuat oleh Yohanes Farly Rakinaung',
            font_size='11sp', size_hint_y=None, height=20,
            color=(0.4, 0.4, 0.4, 1), italic=True
        ))
        
        return main_layout

    def clear_completed(self, instance):
        """Hapus item yang sudah selesai atau dicancel"""
        # Iterate copy of children list agar aman saat menghapus
        for child in list(self.downloads_layout.children):
            if isinstance(child, DownloadItem):
                if child.is_finished or child.is_cancelled:
                    self.downloads_layout.remove_widget(child)

    def on_format_change(self, spinner, text):
        if text == 'MP3 (Audio)':
            self.res_spinner.disabled = True
            self.res_spinner.opacity = 0.5
        else:
            self.res_spinner.disabled = False
            self.res_spinner.opacity = 1

    def browse_folder(self, instance):
        content = BoxLayout(orientation='vertical')
        filechooser = FileChooserListView(path=self.download_path, dirselect=True)
        content.add_widget(filechooser)
        btn_box = BoxLayout(size_hint_y=None, height=40, spacing=10)
        select_btn = Button(text='Select')
        cancel_btn = Button(text='Cancel')
        btn_box.add_widget(select_btn)
        btn_box.add_widget(cancel_btn)
        content.add_widget(btn_box)
        popup = Popup(title='Pilih Folder', content=content, size_hint=(0.9, 0.9))
        
        def select(inst):
            if filechooser.selection:
                self.download_path = filechooser.selection[0]
                self.path_input.text = self.download_path
            popup.dismiss()
            
        select_btn.bind(on_press=select)
        cancel_btn.bind(on_press=popup.dismiss)
        popup.open()

    def remove_download_item(self, item):
        self.downloads_layout.remove_widget(item)

    def add_download(self, instance):
        raw_url = self.url_input.text.strip()
        url = self.clean_url(raw_url)
        
        if not url or ('youtube.com' not in url and 'youtu.be' not in url):
            return # Ignore invalid URL
            
        self.url_input.text = '' # Clear input
        
        # Create download item
        item = DownloadItem(
            url=url,
            format_type=self.format_spinner.text,
            resolution=self.res_spinner.text,
            download_path=self.path_input.text,
            remove_callback=self.remove_download_item
        )
        
        self.downloads_layout.add_widget(item, index=len(self.downloads_layout.children))
        item.start()

if __name__ == '__main__':
    YouTubeDownloaderApp().run()

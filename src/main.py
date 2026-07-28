#!/usr/bin/env python3
"""YouTube to MP4/MP3 GUI Application."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import threading
import sys
import os
import subprocess

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.download_manager import DownloadManager
from src.utils import is_valid_youtube_url, ensure_download_dir


class YouTubeConverterApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("YouTube to MP4/MP3 Converter")
        self.root.geometry("500x250")
        self.root.resizable(False, False)

        self.download_dir = ensure_download_dir()
        self.download_manager = DownloadManager(self.download_dir)

        self._setup_ui()

    def _setup_ui(self):
        """Set up the user interface."""
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # URL input
        ttk.Label(main_frame, text="YouTube URL:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.url_var = tk.StringVar()
        self.url_entry = ttk.Entry(main_frame, textvariable=self.url_var, width=50)
        self.url_entry.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))
        self.url_entry.focus()

        # Format selection
        ttk.Label(main_frame, text="Format:").grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        self.format_var = tk.StringVar(value="mp4")
        self.mp4_radio = ttk.Radiobutton(main_frame, text="MP4 (Video)", variable=self.format_var, value="mp4")
        self.mp3_radio = ttk.Radiobutton(main_frame, text="MP3 (Audio)", variable=self.format_var, value="mp3")
        self.mp4_radio.grid(row=3, column=0, sticky=tk.W, pady=(0, 15))
        self.mp3_radio.grid(row=3, column=1, sticky=tk.W, pady=(0, 15))

        # Download button
        self.download_btn = ttk.Button(main_frame, text="Download", command=self._start_download)
        self.download_btn.grid(row=4, column=0, columnspan=2, pady=(0, 15))

        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(
            main_frame, variable=self.progress_var, maximum=100, mode='determinate'
        )
        self.progress_bar.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        self.progress_bar.grid_remove()

        # Status label
        self.status_var = tk.StringVar(value="Ready")
        self.status_label = ttk.Label(main_frame, textvariable=self.status_var, foreground="blue")
        self.status_label.grid(row=6, column=0, columnspan=2, sticky=tk.W)

        # Configure grid weights
        main_frame.columnconfigure(0, weight=1)

    def _start_download(self):
        """Start download in a separate thread."""
        url = self.url_var.get().strip()

        if not url:
            messagebox.showerror("Error", "Please enter a YouTube URL")
            return

        if not is_valid_youtube_url(url):
            messagebox.showerror("Error", "Please enter a valid YouTube URL")
            return

        self.download_btn.config(state="disabled")
        self.progress_var.set(0)
        self.progress_bar.grid()
        self.status_var.set("Starting download...")

        thread = threading.Thread(target=self._download_worker, daemon=True)
        thread.start()

    def _download_worker(self):
        """Worker thread for downloading."""
        try:
            url = self.url_var.get().strip()
            format_type = self.format_var.get()

            self.download_manager.set_progress_callback(self._update_progress)

            if format_type == "mp4":
                result = self.download_manager.download_video(url)
            else:
                result = self.download_manager.download_audio(url)

            self.status_var.set(f"Downloaded: {result['title']}")
            self._open_downloads_folder()
            messagebox.showinfo("Success", f"Download complete!\nSaved to: {result['filepath']}")

        except Exception as e:
            self.status_var.set(f"Error: {str(e)}")
            messagebox.showerror("Error", f"Download failed: {str(e)}")
        finally:
            self.download_btn.config(state="normal")
            self.progress_var.set(100)

    def _update_progress(self, status: str, percent: float):
        """Update progress from download thread."""
        self.root.after(0, lambda: self._set_progress(status, percent))

    def _set_progress(self, status: str, percent: float):
        """Set progress on UI (called from main thread)."""
        self.status_var.set(f"{status} ({percent:.1f}%)")
        self.progress_var.set(percent)

    def _open_downloads_folder(self):
        """Open the downloads folder in file explorer."""
        try:
            if sys.platform == "win32":
                os.startfile(str(self.download_dir))
            elif sys.platform == "darwin":
                subprocess.run(["open", str(self.download_dir)])
            else:
                subprocess.run(["xdg-open", str(self.download_dir)])
        except Exception:
            pass  # Silently ignore if folder can't be opened


def main():
    root = tk.Tk()
    app = YouTubeConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
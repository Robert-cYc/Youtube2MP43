"""YouTube download logic using yt-dlp."""

import yt_dlp
from pathlib import Path
from typing import Callable, Optional
import re


class DownloadManager:
    def __init__(self, download_dir: Path):
        self.download_dir = download_dir
        self._progress_callback: Optional[Callable] = None

    def set_progress_callback(self, callback: Callable[[str, float], None]):
        """Set callback for progress updates (status_text, progress_percent)."""
        self._progress_callback = callback

    def download_video(self, url: str) -> dict:
        """Download YouTube video as MP4."""
        ydl_opts = {
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]',
            'outtmpl': str(self.download_dir / '%(title)s-%(id)s.%(ext)s'),
            'merge_output_format': 'mp4',
            'progress_hooks': [self._progress_hook],
            'quiet': True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)

        return self._get_result_info(info, 'mp4')

    def download_audio(self, url: str) -> dict:
        """Download YouTube audio as MP3."""
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': str(self.download_dir / '%(title)s-%(id)s.%(ext)s'),
            'progress_hooks': [self._progress_hook],
            'quiet': True,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)

        return self._get_result_info(info, 'mp3')

    def _progress_hook(self, d: dict):
        """Handle progress updates from yt-dlp."""
        if self._progress_callback:
            if d['status'] == 'downloading':
                percent = 0.0
                if 'downloaded_bytes' in d and 'total_bytes' in d:
                    percent = (d['downloaded_bytes'] / d['total_bytes']) * 100
                elif '_percent_str' in d:
                    percent_str = d['_percent_str'].replace('%', '').strip()
                    try:
                        percent = float(percent_str) if percent_str else 0.0
                    except ValueError:
                        percent = 0.0
                self._progress_callback('Downloading...', percent)
            elif d['status'] == 'finished':
                self._progress_callback('Processing...', 100.0)

    def _get_result_info(self, info: dict, format_type: str) -> dict:
        """Extract relevant info from download result."""
        return {
            'title': info.get('title', 'Unknown'),
            'id': info.get('id', ''),
            'format': format_type,
            'filepath': self._find_downloaded_file(info, format_type),
            'success': True,
        }

    def _find_downloaded_file(self, info: dict, format_type: str) -> Optional[str]:
        """Find the downloaded file path."""
        video_id = info.get('id', '')

        # Look for any file containing the video ID in download directory
        for ext in ['mp4', 'mp3', 'm4a', 'webm']:
            for f in self.download_dir.glob(f"*-{video_id}.{ext}"):
                return str(f)
        return None
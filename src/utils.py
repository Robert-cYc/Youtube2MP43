"""Utility functions for YouTube2MP43 converter."""

import os
import re
import sys
from pathlib import Path


def get_app_dir() -> Path:
    """Get the application directory (works for both script and PyInstaller bundle)."""
    if getattr(sys, 'frozen', False):
        # Running as PyInstaller executable
        return Path(sys.executable).parent
    return Path(__file__).parent.parent


def get_default_download_dir() -> Path:
    """Get the default download directory."""
    return get_app_dir() / "downloads"


def ensure_download_dir() -> Path:
    """Ensure download directory exists and return its path."""
    download_dir = get_default_download_dir()
    download_dir.mkdir(parents=True, exist_ok=True)
    return download_dir


def is_valid_youtube_url(url: str) -> bool:
    """Check if URL is a valid YouTube link."""
    youtube_patterns = [
        r'^https?://(?:www\.)?youtube\.com/watch\?v=',
        r'^https?://(?:www\.)?youtu\.be/',
        r'^https?://(?:www\.)?youtube\.com/embed/',
        r'^https?://(?:www\.)?youtube\.com/v/',
    ]
    return any(re.match(pattern, url) for pattern in youtube_patterns)
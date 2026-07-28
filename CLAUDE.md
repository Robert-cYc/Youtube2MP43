# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

The project provides a Python GUI application for downloading YouTube videos as MP4 or MP3 files.

## Architecture

- `src/` - Source code directory
  - `main.py` - Main entry point with tkinter GUI
  - `download_manager.py` - YouTube download logic using yt-dlp
  - `converter.py` - Audio conversion utilities
  - `utils.py` - Helper functions for validation and file handling
- `downloads/` - Default output directory for downloaded files

## Commands

Install dependencies:
```bash
pip install -r requirements.txt
```

Run the application:
```bash
python src/main.py
```

## Dependencies

- `yt-dlp` - YouTube download (actively maintained fork of youtube-dl)
- `pydub` - Audio conversion (requires ffmpeg for MP3)

## Notes

- MP3 format requires ffmpeg to be installed and available in system PATH
- Downloads are saved to `downloads/` directory by default
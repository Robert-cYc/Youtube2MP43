# YouTube2MP43

A simple Python GUI application for downloading YouTube videos as MP4 or MP3 files.

## Requirements

- Python 3.7+
- ffmpeg (for MP3 conversion)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python src/main.py
```

Enter a YouTube URL and select MP4 (video) or MP3 (audio) format.

## Notes

- Downloaded files are saved to the `downloads/` directory
- MP3 conversion requires ffmpeg to be installed and available in system PATH
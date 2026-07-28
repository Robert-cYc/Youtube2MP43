"""Audio conversion utilities using pydub/ffmpeg."""

from pathlib import Path
from pydub import AudioSegment
import shutil


def check_ffmpeg_available() -> bool:
    """Check if ffmpeg is available in system PATH."""
    return shutil.which('ffmpeg') is not None


def convert_to_mp3(input_path: Path, output_path: Path) -> bool:
    """Convert audio file to MP3 format."""
    if not check_ffmpeg_available():
        raise RuntimeError("ffmpeg is not installed. Please install ffmpeg to use MP3 conversion.")

    try:
        audio = AudioSegment.from_file(str(input_path))
        audio.export(str(output_path), format="mp3", bitrate="192k")
        return True
    except Exception as e:
        raise RuntimeError(f"Conversion failed: {e}")


def get_audio_formats() -> list:
    """Get list of supported audio formats."""
    return ['mp3', 'wav', 'ogg', 'flac', 'm4a']


def get_video_formats() -> list:
    """Get list of supported video formats."""
    return ['mp4', 'webm', 'mkv', 'flv']
"""Final audio mixing.

Takes the rendered TTS clips + bruitages + background music and produces
the episode MP3 via FFmpeg / Pydub.
"""
from pathlib import Path

from app.models.timeline import Timeline


def mix_episode(
    timeline: Timeline,
    tts_clips_dir: Path,
    output_path: Path,
) -> Path:
    """Render the final episode and return the output path."""
    raise NotImplementedError

"""Voice/music separation via HTDemucs.

Wraps the `demucs` CLI/python API to extract clean vocals from an MP3 so
they can be used as reference samples for voice cloning.
"""
from pathlib import Path


def separate(mp3_path: Path, output_dir: Path) -> Path:
    """Run HTDemucs on ``mp3_path`` and return the path to the vocals stem.

    To be implemented: shell-out to `demucs --two-stems=vocals -o output_dir`
    or call demucs.separate.main programmatically.
    """
    raise NotImplementedError

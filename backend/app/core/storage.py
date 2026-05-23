from app.core.config import settings


def ensure_data_layout() -> None:
    """Create the on-disk folder structure expected by the pipeline."""
    for path in (
        settings.uploads_dir / "mp3",
        settings.uploads_dir / "pdf",
        settings.voices_dir,
        settings.separated_dir,
        settings.timelines_dir,
        settings.tts_out_dir,
        settings.output_dir,
    ):
        path.mkdir(parents=True, exist_ok=True)

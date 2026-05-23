from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # DeepSeek
    deepseek_api_key: str = ""
    deepseek_model: str = "deepseek-chat"
    deepseek_base_url: str = "https://api.deepseek.com"

    # Local TTS service
    tts_base_url: str = "http://tts:8001"

    # Storage
    data_dir: Path = Path("/data")

    # Misc
    log_level: str = "INFO"
    cors_origins: list[str] = ["*"]

    @property
    def uploads_dir(self) -> Path:
        return self.data_dir / "uploads"

    @property
    def voices_dir(self) -> Path:
        return self.data_dir / "voices"

    @property
    def separated_dir(self) -> Path:
        return self.data_dir / "separated"

    @property
    def timelines_dir(self) -> Path:
        return self.data_dir / "timelines"

    @property
    def tts_out_dir(self) -> Path:
        return self.data_dir / "tts_out"

    @property
    def output_dir(self) -> Path:
        return self.data_dir / "output"


settings = Settings()

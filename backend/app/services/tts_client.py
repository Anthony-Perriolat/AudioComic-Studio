"""Client for the local TTS container (Kokoro-TTS / F5-TTS).

The TTS service exposes a small HTTP API:
    POST /synthesize  { voice_id, text, emotion, speed } -> wav bytes
    GET  /voices                                          -> list of voice ids
"""
from pathlib import Path

import httpx

from app.core.config import settings


class TTSClient:
    def __init__(self) -> None:
        self._client = httpx.AsyncClient(
            base_url=settings.tts_base_url,
            timeout=httpx.Timeout(300.0),
        )

    async def list_voices(self) -> list[str]:
        raise NotImplementedError

    async def synthesize(
        self,
        voice_id: str,
        text: str,
        emotion: str,
        speed: float,
        out_path: Path,
    ) -> Path:
        raise NotImplementedError

    async def aclose(self) -> None:
        await self._client.aclose()

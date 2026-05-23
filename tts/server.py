"""Tiny HTTP wrapper around the local TTS engine (Kokoro-TTS / F5-TTS).

The backend talks to this service over HTTP so the heavy ML deps stay
isolated in their own container.
"""
import os

from fastapi import FastAPI
from pydantic import BaseModel

ENGINE = os.environ.get("TTS_ENGINE", "kokoro")

app = FastAPI(title="AudioComic TTS", version="0.1.0")


class SynthesizeRequest(BaseModel):
    voice_id: str
    text: str
    emotion: str = "neutre"
    speed: float = 1.0


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "engine": ENGINE}


@app.get("/voices")
def list_voices() -> list[str]:
    """List voice ids derived from reference samples in /data/voices."""
    raise NotImplementedError


@app.post("/synthesize")
def synthesize(req: SynthesizeRequest):
    """Run the selected TTS engine and return a WAV stream."""
    raise NotImplementedError

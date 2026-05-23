"""Upload + extraction endpoints.

POST /api/ingest/mp3   -> store an episode MP3 and queue voice separation
POST /api/ingest/pdf   -> store a comic PDF and queue OCR extraction
GET  /api/ingest/voices -> list available voice clones
"""
from fastapi import APIRouter, UploadFile

router = APIRouter()


@router.post("/mp3")
async def upload_mp3(file: UploadFile) -> dict:
    raise NotImplementedError


@router.post("/pdf")
async def upload_pdf(file: UploadFile) -> dict:
    raise NotImplementedError


@router.get("/voices")
async def list_voices() -> list[str]:
    raise NotImplementedError

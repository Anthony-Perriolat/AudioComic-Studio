"""Final rendering endpoint.

POST /api/render/{project_id} -> synthesize all voices, mix, return MP3 URL.
"""
from fastapi import APIRouter

router = APIRouter()


@router.post("/{project_id}")
async def render(project_id: str) -> dict:
    raise NotImplementedError

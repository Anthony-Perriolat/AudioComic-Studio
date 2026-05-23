"""Timeline endpoints (human-in-the-loop editing).

POST /api/timeline/{project_id}/generate -> ask DeepSeek to build a timeline
GET  /api/timeline/{project_id}          -> fetch the current timeline
PUT  /api/timeline/{project_id}          -> overwrite with user-edited blocks
"""
from fastapi import APIRouter

from app.models.timeline import Timeline

router = APIRouter()


@router.post("/{project_id}/generate")
async def generate(project_id: str) -> Timeline:
    raise NotImplementedError


@router.get("/{project_id}")
async def get_timeline(project_id: str) -> Timeline:
    raise NotImplementedError


@router.put("/{project_id}")
async def update_timeline(project_id: str, timeline: Timeline) -> Timeline:
    raise NotImplementedError

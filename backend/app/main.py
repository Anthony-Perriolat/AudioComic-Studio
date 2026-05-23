from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import ingest, render, timeline
from app.core.config import settings
from app.core.storage import ensure_data_layout


def create_app() -> FastAPI:
    app = FastAPI(
        title="AudioComic Studio",
        version="0.1.0",
        description="Turn a comic-book PDF into the next episode of an audio series.",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(ingest.router, prefix="/api/ingest", tags=["ingest"])
    app.include_router(timeline.router, prefix="/api/timeline", tags=["timeline"])
    app.include_router(render.router, prefix="/api/render", tags=["render"])

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    ensure_data_layout()
    return app


app = create_app()

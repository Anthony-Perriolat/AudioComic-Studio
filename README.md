# AudioComic Studio

Generate the next audio episode of an existing series from a comic-book PDF.

The app analyses past `.mp3` episodes (to clone voices + sample ambience),
reads the new `.pdf` of the upcoming story, lets DeepSeek turn it into a
production timeline, then renders a fully mixed `.mp3` locally.

## Stack

| Layer            | Tech                                          |
|------------------|-----------------------------------------------|
| Orchestration    | Docker Compose                                |
| Frontend         | Static web UI (timeline editor)               |
| Backend          | Python 3.11 + FastAPI                         |
| PDF / OCR        | PyMuPDF + Tesseract (or PaddleOCR)            |
| Voice separation | HTDemucs                                      |
| Story logic      | DeepSeek API (`deepseek-chat`)                |
| Voice cloning    | Kokoro-TTS or F5-TTS (local container)        |
| Mixing           | FFmpeg / Pydub                                |

## Quick start

```bash
cp .env.example .env
# edit .env and set DEEPSEEK_API_KEY
docker compose up --build
```

Then open <http://localhost:3000>.

## Pipeline

```
[MP3s]  -> Demucs  -> voice references --+
                                         +--> DeepSeek timeline --> FFmpeg mix --> episode.mp3
[PDF]   -> OCR     -> raw script       --+
```

## Repository layout

```
.
├── docker-compose.yml
├── backend/                 FastAPI app
│   ├── app/
│   │   ├── api/             HTTP routes (ingest, timeline, render)
│   │   ├── services/        Demucs, OCR, DeepSeek, TTS client, mixer
│   │   ├── models/          Pydantic schemas (Timeline blocks, etc.)
│   │   └── core/            Config + storage helpers
│   └── tests/
├── tts/                     Local voice-cloning HTTP service
├── frontend/                Web UI
└── data/                    Persistent volumes (uploads, voices, output)
```

See `docs/` for the timeline JSON schema and the API contract.

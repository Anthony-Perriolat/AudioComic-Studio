"""DeepSeek API client.

The backend sends the raw comic-book script and a list of available voice
clones, then expects a JSON timeline back (see ``app.models.timeline``).
"""
import httpx

from app.core.config import settings
from app.models.timeline import Timeline


SYSTEM_PROMPT = (
    "Tu es un directeur artistique de fiction audio. Tu reçois le texte brut "
    "d'une bande dessinée et la liste des voix clonées disponibles. Réponds "
    "STRICTEMENT par un tableau JSON conforme au schéma de timeline fourni. "
    "Aucun texte hors JSON."
)


class DeepSeekClient:
    def __init__(self) -> None:
        self._client = httpx.AsyncClient(
            base_url=settings.deepseek_base_url,
            timeout=httpx.Timeout(120.0),
            headers={"Authorization": f"Bearer {settings.deepseek_api_key}"},
        )

    async def build_timeline(
        self,
        raw_script: str,
        available_voices: list[str],
    ) -> Timeline:
        """Call ``/chat/completions`` and parse the JSON response into a Timeline."""
        raise NotImplementedError

    async def aclose(self) -> None:
        await self._client.aclose()

from typing import Any

import httpx

from ..core.config import get_settings


class TavusClient:
    """Server-side Tavus adapter. The API key never reaches the browser."""

    async def create_conversation(self, topic: str, difficulty: str) -> dict[str, Any]:
        settings = get_settings()
        if not settings.tavus_api_key:
            return {"conversation_url": None, "provider": "disabled"}
        payload = {"replica_id": settings.tavus_replica_id, "persona_id": settings.tavus_persona_id, "conversation_name": f"EduAvatar: {topic}", "properties": {"topic": topic, "difficulty": difficulty}}
        headers = {"x-api-key": settings.tavus_api_key, "content-type": "application/json"}
        async with httpx.AsyncClient(timeout=20, follow_redirects=False) as client:
            response = await client.post(f"{str(settings.tavus_api_base_url).rstrip('/')}/conversations", json=payload, headers=headers)
            response.raise_for_status()
            return response.json()

import httpx
from ..core.config import get_settings

class LLMClient:
    async def plan_lesson(self, topic: str, difficulty: str) -> dict:
        return {"topic": topic, "difficulty": difficulty, "segments": []}

    async def answer(self, question: str, context: str) -> dict:
        settings = get_settings()
        if not settings.groq_api_key:
            return {"text": f"Let's connect that to the lesson: {context[:300]}", "provider": "fallback"}
        payload = {"model": settings.groq_model, "messages": [{"role": "system", "content": "You are a concise, safe educational tutor. Use only the supplied context."}, {"role": "user", "content": f"Context: {context}\nQuestion: {question}"}], "temperature": 0.2}
        headers = {"Authorization": f"Bearer {settings.groq_api_key}", "Content-Type": "application/json"}
        async with httpx.AsyncClient(timeout=25) as client:
            response = await client.post("https://api.groq.com/openai/v1/chat/completions", json=payload, headers=headers)
            response.raise_for_status()
        return {"text": response.json()["choices"][0]["message"]["content"], "provider": "groq"}

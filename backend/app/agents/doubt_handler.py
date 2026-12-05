from ..services.llm import LLMClient
async def answer(question: str, context: str) -> dict:
    return await LLMClient().answer(question, context)

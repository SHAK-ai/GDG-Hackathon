from uuid import UUID, uuid4
from .tavus import TavusClient
_sessions: dict[UUID, dict] = {}
async def start_session(topic: str, difficulty: str) -> dict:
    session_id = uuid4()
    tavus = await TavusClient().create_conversation(topic, difficulty)
    session = {"id": session_id, "topic": topic, "difficulty": difficulty, "status": "teaching", "tavus_conversation_url": tavus.get("conversation_url") or tavus.get("conversation_url_web")}
    _sessions[session_id] = session
    return session
def get_session(session_id: UUID) -> dict | None: return _sessions.get(session_id)

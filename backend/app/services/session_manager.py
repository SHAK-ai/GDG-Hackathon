from datetime import datetime, timezone
from uuid import UUID, uuid4
from .tavus import TavusClient
from ..models.database import connection
from ..agents.memory_agent import weak_concepts
from ..agents.planner import build_lesson
async def start_session(topic: str, difficulty: str, user_id: str | None = None) -> dict:
    session_id = uuid4()
    tavus = await TavusClient().create_conversation(topic, difficulty)
    revision = weak_concepts(user_id) if user_id else []
    plan = build_lesson(topic, difficulty, revision)
    session = {"id": session_id, "topic": topic, "difficulty": difficulty, "status": "teaching", "tavus_conversation_url": tavus.get("conversation_url") or tavus.get("conversation_url_web"), "plan": plan}
    with connection() as conn: conn.execute("INSERT INTO sessions (id,user_id,topic,difficulty,status,tavus_url,started_at) VALUES (?, ?, ?, ?, ?, ?, ?)", (str(session_id), user_id, topic, difficulty, "teaching", session["tavus_conversation_url"], datetime.now(timezone.utc).isoformat()))
    return session
def get_session(session_id: UUID) -> dict | None:
    with connection() as conn: row = conn.execute("SELECT id,topic,difficulty,status,tavus_url AS tavus_conversation_url FROM sessions WHERE id = ?", (str(session_id),)).fetchone()
    if not row: return None
    session = dict(row)
    session["plan"] = build_lesson(session["topic"], session["difficulty"], [])
    return session

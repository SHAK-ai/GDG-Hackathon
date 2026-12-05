from datetime import datetime, timezone
import json
from ..models.database import connection
def weak_concepts(user_id: str) -> list[str]:
    with connection() as conn: rows = conn.execute("SELECT concept FROM mastery WHERE user_id = ? AND is_weak = 1", (user_id,)).fetchall()
    return [row["concept"] for row in rows]
def update_mastery(user_id: str, concepts: list[str], score: float):
    now = datetime.now(timezone.utc).isoformat()
    with connection() as conn:
        for concept in concepts:
            old = conn.execute("SELECT mastery FROM mastery WHERE user_id = ? AND concept = ?", (user_id, concept)).fetchone()
            mastery = 0.6 * (old["mastery"] if old else 0) + 0.4 * score
            conn.execute("INSERT INTO mastery VALUES (?, ?, ?, ?, ?) ON CONFLICT(user_id, concept) DO UPDATE SET mastery=excluded.mastery,is_weak=excluded.is_weak,updated_at=excluded.updated_at", (user_id, concept, mastery, int(mastery < 0.6), now))

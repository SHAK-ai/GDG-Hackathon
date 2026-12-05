from fastapi import APIRouter, Depends
from ..core.dependencies import get_current_user
from ..models.database import connection
router = APIRouter(prefix="/api/progress", tags=["progress"])
@router.get("")
async def progress(user: dict = Depends(get_current_user)):
    with connection() as conn:
        mastery = [dict(row) for row in conn.execute("SELECT concept, mastery, is_weak, updated_at FROM mastery WHERE user_id = ?", (user["id"],)).fetchall()]
        history = [dict(row) for row in conn.execute("SELECT id, topic, difficulty, status, started_at, ended_at FROM sessions WHERE user_id = ? ORDER BY started_at DESC", (user["id"],)).fetchall()]
    return {"mastery": mastery, "history": history}

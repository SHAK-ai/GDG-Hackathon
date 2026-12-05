from uuid import UUID
from fastapi import APIRouter, HTTPException
from fastapi import Depends
from ..core.dependencies import get_current_user
from ..schemas.session import SessionResponse, StartSessionRequest
from ..services.session_manager import get_session, start_session
from ..schemas.evaluation import EvaluationRequest, EvaluationResponse
from ..agents.evaluator import evaluate_answer, summarize
from ..agents.memory_agent import update_mastery
from ..models.database import connection
import json
from datetime import datetime, timezone
router = APIRouter(prefix="/api/sessions", tags=["sessions"])
@router.post("", response_model=SessionResponse)
async def create_session(request: StartSessionRequest, user: dict = Depends(get_current_user)): return await start_session(request.topic, request.difficulty, user["id"])
@router.get("/{session_id}", response_model=SessionResponse)
async def read_session(session_id: UUID, user: dict = Depends(get_current_user)):
    session = get_session(session_id)
    if not session: raise HTTPException(status_code=404, detail="Session not found")
    return session

@router.post("/{session_id}/evaluate", response_model=EvaluationResponse)
async def evaluate_session(session_id: UUID, request: EvaluationRequest, user: dict = Depends(get_current_user)):
    session = get_session(session_id)
    if not session: raise HTTPException(status_code=404, detail="Session not found")
    concepts = session.get("plan", {}).get("concepts", ["understanding"])
    result = evaluate_answer(request.answer, session["topic"])
    summary = summarize([result], concepts)
    update_mastery(user["id"], concepts, summary["score"])
    with connection() as conn:
        conn.execute("INSERT OR REPLACE INTO evaluations (session_id,score,summary,weak_concepts,created_at) VALUES (?, ?, ?, ?, ?)", (str(session_id), summary["score"], summary["summary"], json.dumps(summary["weak_concepts"]), datetime.now(timezone.utc).isoformat()))
        conn.execute("UPDATE sessions SET status = 'ended', ended_at = ? WHERE id = ?", (datetime.now(timezone.utc).isoformat(), str(session_id)))
    return {**summary, "feedback": result["feedback"]}

@router.get("/{session_id}/summary")
async def session_summary(session_id: UUID, user: dict = Depends(get_current_user)):
    with connection() as conn:
        row = conn.execute("SELECT score, summary, weak_concepts, created_at FROM evaluations WHERE session_id = ?", (str(session_id),)).fetchone()
    if not row: raise HTTPException(status_code=404, detail="Evaluation not found")
    return {"score": row["score"], "summary": row["summary"], "weak_concepts": json.loads(row["weak_concepts"]), "created_at": row["created_at"]}

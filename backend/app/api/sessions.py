from uuid import UUID
from fastapi import APIRouter, HTTPException
from ..schemas.session import SessionResponse, StartSessionRequest
from ..services.session_manager import get_session, start_session
router = APIRouter(prefix="/api/sessions", tags=["sessions"])
@router.post("", response_model=SessionResponse)
async def create_session(request: StartSessionRequest): return await start_session(request.topic, request.difficulty)
@router.get("/{session_id}", response_model=SessionResponse)
async def read_session(session_id: UUID):
    session = get_session(session_id)
    if not session: raise HTTPException(status_code=404, detail="Session not found")
    return session

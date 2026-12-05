from fastapi import APIRouter
from ..services.curriculum import list_subjects, list_topics
router = APIRouter(prefix="/api", tags=["curriculum"])
@router.get("/subjects")
async def subjects(): return list_subjects()
@router.get("/subjects/{subject_id}/topics")
async def topics(subject_id: str): return list_topics(subject_id)

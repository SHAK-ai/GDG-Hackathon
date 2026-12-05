from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import auth, sessions, topics, progress
from .core.config import get_settings
from .models.database import init_db
from .ws.lesson import router as lesson_router
settings = get_settings()
app = FastAPI(title=settings.app_name)
init_db()
app.add_middleware(CORSMiddleware, allow_origins=[str(settings.frontend_origin)], allow_credentials=True, allow_methods=["GET", "POST"], allow_headers=["Authorization", "Content-Type"])
app.include_router(auth.router); app.include_router(sessions.router); app.include_router(topics.router); app.include_router(progress.router); app.include_router(lesson_router)
@app.on_event("startup")
async def startup(): init_db()
@app.get("/health")
async def health(): return {"status": "ok", "service": settings.app_name}

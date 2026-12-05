from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import auth, sessions
from .core.config import get_settings
from .ws.lesson import router as lesson_router
settings = get_settings()
app = FastAPI(title=settings.app_name)
app.add_middleware(CORSMiddleware, allow_origins=[str(settings.frontend_origin)], allow_credentials=True, allow_methods=["GET", "POST"], allow_headers=["Authorization", "Content-Type"])
app.include_router(auth.router); app.include_router(sessions.router); app.include_router(lesson_router)
@app.get("/health")
async def health(): return {"status": "ok", "service": settings.app_name}

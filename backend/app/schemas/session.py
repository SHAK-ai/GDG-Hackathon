from uuid import UUID
from pydantic import BaseModel, Field
class StartSessionRequest(BaseModel):
    topic: str = Field(min_length=1, max_length=160)
    difficulty: str = Field(default="beginner", max_length=32)
class SessionResponse(BaseModel):
    id: UUID
    topic: str
    difficulty: str
    status: str
    tavus_conversation_url: str | None = None

from functools import lru_cache
from pathlib import Path
from pydantic import AnyHttpUrl, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=str(Path(__file__).resolve().parents[3] / ".env"), extra="ignore")
    app_name: str = "EduAvatar"
    environment: str = "development"
    frontend_origin: AnyHttpUrl = "http://localhost:5173"
    jwt_secret: str = Field(min_length=32)
    encryption_key: str = Field(min_length=32)
    tavus_api_key: str | None = None
    tavus_api_base_url: AnyHttpUrl = "https://tavusapi.com/v2"
    tavus_replica_id: str | None = None
    tavus_persona_id: str | None = None
    groq_api_key: str | None = None
    groq_model: str = "llama-3.3-70b-versatile"
    database_path: str = "./eduavatar.db"

@lru_cache
def get_settings() -> Settings:
    return Settings()

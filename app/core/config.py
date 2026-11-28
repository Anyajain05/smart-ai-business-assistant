import os
from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[2]
ON_VERCEL = bool(os.getenv("VERCEL"))


class Settings(BaseSettings):
    app_name: str = "Smart AI Business Assistant"
    app_secret: str = "change-me-before-production"
    database_url: str = "data/app.db"
    upload_dir: str = "uploads"
    chroma_path: str = "data/chroma"
    access_token_minutes: int = 480
    allow_demo_bootstrap: bool = True
    huggingface_api_key: str | None = None
    huggingface_model: str | None = None
    force_llm: bool = False
    redis_url: str | None = None
    rag_cache_ttl_seconds: int = 120
    webhook_timeout_seconds: float = 10.0
    openai_api_key: str | None = None

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    @property
    def database_path(self) -> Path:
        p = Path(self.database_url)
        if ON_VERCEL:
            return Path("/tmp") / p.name
        return p if p.is_absolute() else BASE_DIR / p

    @property
    def upload_path(self) -> Path:
        if ON_VERCEL:
            return Path("/tmp/uploads")
        return BASE_DIR / self.upload_dir

    @property
    def chroma_dir(self) -> Path:
        if ON_VERCEL:
            return Path("/tmp/chroma")
        return BASE_DIR / self.chroma_path


@lru_cache
def get_settings() -> Settings:
    return Settings()

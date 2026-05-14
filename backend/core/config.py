from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    database_url: str = "postgresql+asyncpg://roomviz:roomviz@localhost:5432/roomviz"
    redis_url: str = "redis://localhost:6379/0"

    backend_public_url: str = "http://localhost:8000"
    next_public_api_url: str = "http://localhost:8000"
    next_public_site_url: str = "http://localhost:3000"
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"

    storage_backend: str = "local"
    local_storage_dir: str = "backend/storage"

    supabase_url: str | None = None
    supabase_service_key: str | None = None
    supabase_bucket: str = "furniture-models"

    next_public_eighthwall_app_key: str | None = None
    next_public_default_glb_url: str = (
        "https://modelviewer.dev/shared-assets/models/Astronaut.glb"
    )

    meshy_api_key: str | None = None

    replicate_api_token: str | None = None
    replicate_model: str = "stability-ai/sdxl"

    amazon_access_key: str | None = None
    amazon_secret_key: str | None = None
    amazon_partner_tag: str | None = None
    amazon_region: str = "IN"

    secret_key: str = "change-me"
    auto_create_tables: bool = True
    mock_external_services: bool = True

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

    @property
    def resolved_storage_dir(self) -> Path:
        base = Path(__file__).resolve().parents[1]
        candidate = Path(self.local_storage_dir)
        if candidate.is_absolute():
            return candidate
        return (base.parent / candidate).resolve()


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()

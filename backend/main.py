from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from core.config import get_settings
from core.errors import AppError, app_error_handler, unhandled_error_handler
from db.session import init_models
from routers import analytics, catalog, models, render


settings = get_settings()
settings.resolved_storage_dir.mkdir(parents=True, exist_ok=True)
(settings.resolved_storage_dir / "uploads").mkdir(parents=True, exist_ok=True)
allow_origins = ["*"] if settings.mock_external_services else (settings.cors_origin_list or ["*"])
allow_credentials = not settings.mock_external_services


@asynccontextmanager
async def lifespan(_: FastAPI):
    if settings.auto_create_tables:
        await init_models()
    yield


app = FastAPI(
    title="RoomViz API",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=allow_credentials,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=settings.resolved_storage_dir), name="static")

app.add_exception_handler(AppError, app_error_handler)
app.add_exception_handler(Exception, unhandled_error_handler)

app.include_router(catalog.router)
app.include_router(models.router)
app.include_router(render.router)
app.include_router(analytics.router)


@app.get("/health")
async def healthcheck() -> dict[str, str]:
    return {"status": "ok", "service": "roomviz-api"}

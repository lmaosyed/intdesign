from celery.result import AsyncResult
from fastapi import APIRouter, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession

from core.errors import AppError
from db.models import FurnitureItem
from db.session import get_db
from schemas.api import ModelGenerateRequest, ModelGenerateResponse, ModelStatusResponse
from workers.celery_app import celery_app
from workers.meshy_worker import generate_3d_model


router = APIRouter(prefix="/models", tags=["models"])


@router.post("/generate", response_model=ModelGenerateResponse)
async def generate_model(
    payload: ModelGenerateRequest,
    db: AsyncSession = Depends(get_db),
) -> ModelGenerateResponse:
    item = await db.get(FurnitureItem, payload.furniture_id)
    if not item:
        raise AppError("not_found", "Furniture item not found.", 404)

    task = generate_3d_model.delay(str(payload.furniture_id))
    item.model_status = "generating"
    await db.commit()

    return ModelGenerateResponse(job_id=task.id, status="queued")


@router.get("/status/{job_id}", response_model=ModelStatusResponse)
async def get_model_status(job_id: str) -> ModelStatusResponse:
    result = AsyncResult(job_id, app=celery_app)
    if result.failed():
        return ModelStatusResponse(status="failed", detail=str(result.result))

    if result.successful():
        payload = result.result or {}
        return ModelStatusResponse(
            status=payload.get("status", "ready"),
            glb_url=payload.get("glb_url"),
            detail=payload.get("detail"),
        )

    if result.status == "STARTED":
        return ModelStatusResponse(status="processing")

    return ModelStatusResponse(status="queued")


@router.get("/{furniture_id}/download")
async def download_model(
    furniture_id: str,
    db: AsyncSession = Depends(get_db),
) -> RedirectResponse:
    item = await db.get(FurnitureItem, furniture_id)
    if not item or not item.glb_url:
        raise AppError("not_found", "No GLB model available for this furniture item.", 404)
    return RedirectResponse(url=item.glb_url, status_code=302)

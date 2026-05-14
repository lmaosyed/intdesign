import uuid
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from core.errors import AppError
from db.models import FurnitureItem, RenderJob
from db.session import get_db
from schemas.api import RenderStatusResponse, RenderSubmitResponse
from services.storage import storage_service
from workers.render_worker import generate_render


router = APIRouter(prefix="/render", tags=["render"])


@router.post("/submit", response_model=RenderSubmitResponse)
async def submit_render_job(
    furniture_id: str = Form(...),
    room_photo: UploadFile = File(...),
    ar_screenshot: UploadFile | None = File(default=None),
    db: AsyncSession = Depends(get_db),
) -> RenderSubmitResponse:
    item = await db.get(FurnitureItem, furniture_id)
    if not item:
        raise AppError("not_found", "Furniture item not found.", 404)

    room_path = await storage_service.save_upload(
        room_photo,
        directory="uploads/rooms",
        filename=f"{uuid.uuid4()}{Path(room_photo.filename or 'room.jpg').suffix or '.jpg'}",
    )

    if ar_screenshot is not None:
        ar_path = await storage_service.save_upload(
            ar_screenshot,
            directory="uploads/ar",
            filename=f"{uuid.uuid4()}{Path(ar_screenshot.filename or 'ar.png').suffix or '.png'}",
        )
        ar_reference = ar_path
    else:
        ar_reference = item.thumbnail_url

    job = RenderJob(
        furniture_id=item.id,
        room_photo_url=room_path,
        ar_screenshot_url=ar_reference,
        status="queued",
    )
    db.add(job)
    item.placement_count += 1
    await db.commit()
    await db.refresh(job)

    generate_render.delay(str(job.id))

    return RenderSubmitResponse(job_id=job.id, status=job.status)


@router.get("/status/{job_id}", response_model=RenderStatusResponse)
async def get_render_status(job_id: str, db: AsyncSession = Depends(get_db)) -> RenderStatusResponse:
    job = await db.get(RenderJob, job_id)
    if not job:
        raise AppError("not_found", "Render job not found.", 404)
    return RenderStatusResponse(
        status=job.status,
        result_url=job.result_url,
        error_detail=job.error_detail,
    )

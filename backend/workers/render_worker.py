import asyncio
from datetime import datetime, timezone
from pathlib import Path

from celery.utils.log import get_task_logger

from db.models import FurnitureItem, RenderJob
from db.session import AsyncSessionLocal
from services.replicate_api import replicate_service
from services.storage import storage_service
from workers.celery_app import celery_app


logger = get_task_logger(__name__)


@celery_app.task(bind=True)
def generate_render(self, job_id: str) -> dict:
    return asyncio.run(_generate_render_impl(job_id))


async def _generate_render_impl(job_id: str) -> dict:
    async with AsyncSessionLocal() as db:
        job = await db.get(RenderJob, job_id)
        if not job:
            raise ValueError(f"Render job {job_id} not found")

        furniture = await db.get(FurnitureItem, job.furniture_id)
        if not furniture:
            raise ValueError(f"Furniture item {job.furniture_id} not found")

        job.status = "processing"
        await db.commit()

        try:
            image_bytes = await replicate_service.create_render(
                room_photo_url=job.room_photo_url,
                ar_screenshot_url=job.ar_screenshot_url,
                furniture_name=furniture.name,
            )
            path = await storage_service.save_bytes(
                image_bytes,
                directory="uploads/renders",
                filename=f"{job.id}.png",
                content_type="image/png",
            )
            job.result_url = storage_service.public_url(path)
            job.status = "done"
            job.completed_at = datetime.now(timezone.utc)
            await db.commit()

            logger.info("Render complete for job %s", job_id)
            return {"status": "done", "result_url": job.result_url}
        except Exception as exc:
            job.status = "failed"
            job.error_detail = str(exc)
            await db.commit()
            logger.exception("Render failed for %s", job_id)
            raise

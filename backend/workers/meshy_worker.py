import asyncio

import httpx
from celery.utils.log import get_task_logger
from sqlalchemy import select

from db.models import FurnitureItem
from db.session import AsyncSessionLocal
from services.meshy_api import meshy_service
from services.storage import storage_service
from workers.celery_app import celery_app


logger = get_task_logger(__name__)


@celery_app.task(bind=True, max_retries=3)
def generate_3d_model(self, furniture_id: str) -> dict:
    return asyncio.run(_generate_3d_model_impl(self, furniture_id))


async def _generate_3d_model_impl(task, furniture_id: str) -> dict:
    async with AsyncSessionLocal() as db:
        item = await db.get(FurnitureItem, furniture_id)
        if not item:
            raise ValueError(f"Furniture item {furniture_id} not found")

        item.model_status = "generating"
        await db.commit()

        try:
            async with httpx.AsyncClient(timeout=60) as client:
                thumbnail = await client.get(item.thumbnail_url)
                thumbnail.raise_for_status()
                meshy_task = await meshy_service.submit_image_to_3d(thumbnail.content)

            if meshy_task.get("model_urls", {}).get("glb"):
                glb_url = meshy_task["model_urls"]["glb"]
            else:
                task_id = meshy_task["id"]
                latest = await _poll_meshy_task(task_id)
                glb_url = latest.get("model_urls", {}).get("glb")

            if glb_url and meshy_service.enabled:
                glb_bytes = await meshy_service.download_glb_bytes(glb_url)
                scaled = meshy_service.rescale_glb(
                    glb_bytes,
                    item.width_cm,
                    item.depth_cm,
                    item.height_cm,
                )
                path = await storage_service.save_bytes(
                    scaled,
                    directory="uploads/models",
                    filename=f"{item.id}.glb",
                    content_type="model/gltf-binary",
                )
                item.glb_url = storage_service.public_url(path)
            else:
                item.glb_url = glb_url or item.glb_url

            item.model_status = "ready"
            await db.commit()
            logger.info("Model ready for furniture %s", furniture_id)
            return {"status": "ready", "glb_url": item.glb_url, "detail": "Model ready"}
        except Exception as exc:
            item.model_status = "failed"
            await db.commit()
            logger.exception("Model generation failed for %s", furniture_id)
            raise task.retry(exc=exc, countdown=10)


async def _poll_meshy_task(task_id: str, attempts: int = 30, delay_seconds: int = 10) -> dict:
    latest: dict = {}
    for _ in range(attempts):
        latest = await meshy_service.get_task(task_id)
        status = latest.get("status")
        if status in {"SUCCEEDED", "succeeded", "ready"}:
            return latest
        if status in {"FAILED", "failed"}:
            raise RuntimeError(f"Meshy task {task_id} failed.")
        await asyncio.sleep(delay_seconds)
    raise TimeoutError(f"Meshy task {task_id} did not finish within the polling window.")

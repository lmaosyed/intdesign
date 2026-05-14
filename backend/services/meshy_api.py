from __future__ import annotations

import base64
import io

import httpx
import trimesh

from core.config import get_settings


settings = get_settings()


class MeshyService:
    def __init__(self) -> None:
        self.settings = settings
        self.base_url = "https://api.meshy.ai/openapi/v1/image-to-3d"

    @property
    def enabled(self) -> bool:
        return bool(self.settings.meshy_api_key) and not self.settings.mock_external_services

    async def submit_image_to_3d(self, image_bytes: bytes) -> dict:
        if not self.enabled:
            return {
                "status": "SUCCEEDED",
                "model_urls": {"glb": self.settings.next_public_default_glb_url},
                "detail": "Mock Meshy result returned because live credentials are not configured.",
            }

        data_uri = "data:image/png;base64," + base64.b64encode(image_bytes).decode("utf-8")
        payload = {
            "image_url": data_uri,
            "ai_model": "latest",
            "model_type": "standard",
            "should_texture": True,
            "enable_pbr": True,
            "target_formats": ["glb"],
        }
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                self.base_url,
                headers={"Authorization": f"Bearer {self.settings.meshy_api_key}"},
                json=payload,
            )
            response.raise_for_status()
            return response.json()

    async def get_task(self, task_id: str) -> dict:
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.get(
                f"{self.base_url}/{task_id}",
                headers={"Authorization": f"Bearer {self.settings.meshy_api_key}"},
            )
            response.raise_for_status()
            return response.json()

    async def download_glb_bytes(self, glb_url: str) -> bytes:
        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.get(glb_url)
            response.raise_for_status()
            return response.content

    def rescale_glb(
        self,
        glb_bytes: bytes,
        width_cm: float,
        depth_cm: float,
        height_cm: float,
    ) -> bytes:
        mesh = trimesh.load(io.BytesIO(glb_bytes), file_type="glb", force="scene")
        bounds = mesh.bounding_box.extents
        if 0 in bounds:
            return glb_bytes

        sx = (width_cm / 100) / bounds[0]
        sy = (height_cm / 100) / bounds[1]
        sz = (depth_cm / 100) / bounds[2]
        mesh.apply_transform(
            [
                [sx, 0, 0, 0],
                [0, sy, 0, 0],
                [0, 0, sz, 0],
                [0, 0, 0, 1],
            ]
        )
        exported = mesh.export(file_type="glb")
        return exported if isinstance(exported, bytes) else bytes(exported)


meshy_service = MeshyService()

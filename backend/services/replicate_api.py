from __future__ import annotations

import io
from pathlib import Path
from urllib.parse import urlparse

import httpx
import replicate
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from core.config import get_settings
from services.storage import storage_service


settings = get_settings()


class ReplicateService:
    def __init__(self) -> None:
        self.settings = settings

    @property
    def enabled(self) -> bool:
        return bool(self.settings.replicate_api_token) and not self.settings.mock_external_services

    async def create_render(
        self,
        room_photo_url: str,
        ar_screenshot_url: str,
        furniture_name: str,
    ) -> bytes:
        if not self.enabled:
            return await self._mock_render(room_photo_url, ar_screenshot_url, furniture_name)

        output = replicate.run(
            self.settings.replicate_model,
            input={
                "prompt": (
                    f"photorealistic interior room, {furniture_name}, "
                    "modern Indian apartment, natural window light, "
                    "consistent with room in reference photo"
                ),
                "image": ar_screenshot_url,
            },
        )
        first = output[0] if isinstance(output, list) else output
        if hasattr(first, "read"):
            return first.read()
        if isinstance(first, str):
            async with httpx.AsyncClient(timeout=120) as client:
                response = await client.get(first)
                response.raise_for_status()
                return response.content
        return bytes(first)

    async def _mock_render(
        self,
        room_photo_url: str,
        ar_screenshot_url: str,
        furniture_name: str,
    ) -> bytes:
        room = await self._load_image(room_photo_url, fallback_size=(1400, 900))
        overlay = await self._load_image(ar_screenshot_url, fallback_size=(900, 700))

        base = room.convert("RGB").resize((1400, 900))
        canvas = Image.new("RGBA", base.size)
        canvas.alpha_composite(base.convert("RGBA"))

        dimmer = Image.new("RGBA", base.size, (8, 8, 8, 48))
        canvas.alpha_composite(dimmer)

        item = overlay.convert("RGBA")
        item.thumbnail((440, 320))
        item = item.filter(ImageFilter.GaussianBlur(radius=1.2))
        item.putalpha(165)

        shadow = Image.new("RGBA", (item.width + 60, item.height + 60), (0, 0, 0, 0))
        shadow_draw = ImageDraw.Draw(shadow)
        shadow_draw.ellipse((40, item.height + 12, item.width + 18, item.height + 40), fill=(0, 0, 0, 90))
        canvas.alpha_composite(shadow, (840, 510))
        canvas.alpha_composite(item, (860, 300))

        draw = ImageDraw.Draw(canvas)
        title_font = ImageFont.load_default()
        body_font = ImageFont.load_default()
        brass = (200, 149, 74, 255)
        paper = (245, 240, 232, 255)
        mist = (190, 185, 176, 255)

        draw.rounded_rectangle((70, 70, 650, 255), radius=28, fill=(14, 14, 14, 188), outline=(200, 149, 74, 55))
        draw.text((105, 100), "ROOMVIZ AI PREVIEW", font=title_font, fill=brass)
        draw.text((105, 138), furniture_name.upper(), font=body_font, fill=paper)
        draw.text(
            (105, 178),
            "Mock render generated locally while Replicate is disconnected.\n"
            "The full pipeline is ready to switch over once your token is added.",
            font=body_font,
            fill=mist,
            spacing=8,
        )

        out = io.BytesIO()
        canvas.convert("RGB").save(out, format="PNG")
        return out.getvalue()

    async def _load_image(self, source: str, fallback_size: tuple[int, int]) -> Image.Image:
        local_path = storage_service.resolve_local_path(source)
        if local_path and local_path.exists():
            return Image.open(local_path)

        parsed = urlparse(source)
        if parsed.scheme in {"http", "https"}:
            try:
                async with httpx.AsyncClient(timeout=60) as client:
                    response = await client.get(source)
                    response.raise_for_status()
                    return Image.open(io.BytesIO(response.content))
            except Exception:
                pass

        image = Image.new("RGB", fallback_size, color=(26, 21, 16))
        placeholder = ImageDraw.Draw(image)
        placeholder.text((40, 40), Path(source).name or "RoomViz", fill=(245, 240, 232))
        return image


replicate_service = ReplicateService()

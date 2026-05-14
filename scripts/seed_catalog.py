import argparse
import asyncio
import sys
from pathlib import Path

from sqlalchemy import delete, select

ROOT = Path(__file__).resolve().parents[1]
container_backend_dir = Path("/app")
BACKEND_DIR = container_backend_dir if container_backend_dir.exists() else ROOT / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from db.models import FurnitureItem
from db.session import AsyncSessionLocal, init_models
from services.amazon_api import CATEGORY_KEYWORDS, amazon_product_service


async def seed(category: str | None, count: int, reset: bool) -> None:
    await init_models()
    categories = [category] if category else list(CATEGORY_KEYWORDS.keys())

    async with AsyncSessionLocal() as db:
        if reset:
            await db.execute(delete(FurnitureItem))
            await db.commit()

        created = 0
        for name in categories:
            items = amazon_product_service.fetch_seed_items(name, count)
            for item in items:
                existing = await db.execute(
                    select(FurnitureItem).where(FurnitureItem.name == item.name)
                )
                if existing.scalar_one_or_none():
                    continue
                db.add(
                    FurnitureItem(
                        name=item.name,
                        category=item.category,
                        brand=item.brand,
                        width_cm=item.width_cm,
                        depth_cm=item.depth_cm,
                        height_cm=item.height_cm,
                        amazon_asin=item.amazon_asin,
                        affiliate_url=item.affiliate_url,
                        price_inr=item.price_inr,
                        thumbnail_url=item.thumbnail_url,
                        glb_url=item.glb_url,
                        model_status=item.model_status,
                        description=item.description,
                        details_json=item.details_json,
                    )
                )
                created += 1

        await db.commit()
        print(f"Seeded {created} furniture items across {', '.join(categories)}.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Seed RoomViz catalog items.")
    parser.add_argument("--category", default=None)
    parser.add_argument("--count", type=int, default=10)
    parser.add_argument("--reset", action="store_true")
    args = parser.parse_args()
    asyncio.run(seed(args.category, args.count, args.reset))


if __name__ == "__main__":
    main()

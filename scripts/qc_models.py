import asyncio
import sys
from pathlib import Path

from sqlalchemy import select

ROOT = Path(__file__).resolve().parents[1]
BACKEND_DIR = ROOT / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from db.models import FurnitureItem
from db.session import AsyncSessionLocal


async def run_qc() -> None:
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(FurnitureItem).order_by(FurnitureItem.category, FurnitureItem.name))
        items = result.scalars().all()

        missing = [item for item in items if not item.glb_url or item.model_status != "ready"]
        print(f"Catalog items checked: {len(items)}")
        print(f"Ready models: {len(items) - len(missing)}")
        if missing:
            print("Items needing attention:")
            for item in missing:
                print(f"- {item.category}: {item.name} [{item.model_status}]")


if __name__ == "__main__":
    asyncio.run(run_qc())

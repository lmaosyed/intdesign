from fastapi import APIRouter, Depends, Query
from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from core.errors import AppError
from db.models import FurnitureItem
from db.session import get_db
from schemas.api import AnalyticsItem, AnalyticsResponse, PlacementEventRequest


router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/top-placed", response_model=AnalyticsResponse)
async def top_placed_items(
    limit: int = Query(default=10, ge=1, le=50),
    db: AsyncSession = Depends(get_db),
) -> AnalyticsResponse:
    result = await db.execute(
        select(FurnitureItem).order_by(desc(FurnitureItem.placement_count)).limit(limit)
    )
    items = result.scalars().all()
    return AnalyticsResponse(
        items=[
            AnalyticsItem(
                furniture_id=item.id,
                name=item.name,
                category=item.category,
                placement_count=item.placement_count,
            )
            for item in items
        ]
    )


@router.post("/placement", response_model=AnalyticsResponse)
async def register_placement(
    payload: PlacementEventRequest,
    db: AsyncSession = Depends(get_db),
) -> AnalyticsResponse:
    item = await db.get(FurnitureItem, payload.furniture_id)
    if not item:
        raise AppError("not_found", "Furniture item not found.", 404)

    item.placement_count += 1
    await db.commit()

    result = await db.execute(
        select(FurnitureItem).order_by(desc(FurnitureItem.placement_count)).limit(10)
    )
    items = result.scalars().all()
    return AnalyticsResponse(
        items=[
            AnalyticsItem(
                furniture_id=entry.id,
                name=entry.name,
                category=entry.category,
                placement_count=entry.placement_count,
            )
            for entry in items
        ]
    )

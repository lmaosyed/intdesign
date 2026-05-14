from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from core.errors import AppError
from db.models import FurnitureItem
from db.session import get_db
from schemas.api import CatalogListResponse, CatalogSeedRequest, CatalogSeedResponse, FurnitureItemSchema
from services.amazon_api import CATEGORY_KEYWORDS, amazon_product_service


router = APIRouter(prefix="/catalog", tags=["catalog"])


@router.get("", response_model=CatalogListResponse)
async def list_catalog(
    category: str | None = Query(default=None),
    q: str | None = Query(default=None),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: AsyncSession = Depends(get_db),
) -> CatalogListResponse:
    base_query = select(FurnitureItem).where(FurnitureItem.model_status == "ready")
    count_query = select(func.count()).select_from(FurnitureItem).where(FurnitureItem.model_status == "ready")

    if category:
        base_query = base_query.where(FurnitureItem.category == category)
        count_query = count_query.where(FurnitureItem.category == category)

    if q:
        pattern = f"%{q.strip()}%"
        search_filter = or_(
            FurnitureItem.name.ilike(pattern),
            FurnitureItem.category.ilike(pattern),
            func.coalesce(FurnitureItem.brand, "").ilike(pattern),
            func.coalesce(FurnitureItem.description, "").ilike(pattern),
        )
        base_query = base_query.where(search_filter)
        count_query = count_query.where(search_filter)

    result = await db.execute(
        base_query.order_by(FurnitureItem.created_at.desc()).offset(offset).limit(limit)
    )
    items = result.scalars().all()
    total = await db.scalar(count_query)

    return CatalogListResponse(
        items=[FurnitureItemSchema.model_validate(item) for item in items],
        total=total or 0,
    )


@router.get("/{item_id}", response_model=FurnitureItemSchema)
async def get_catalog_item(item_id: str, db: AsyncSession = Depends(get_db)) -> FurnitureItemSchema:
    item = await db.get(FurnitureItem, item_id)
    if not item:
        raise AppError("not_found", "Furniture item not found.", 404)
    return FurnitureItemSchema.model_validate(item)


@router.post("/seed", response_model=CatalogSeedResponse)
async def seed_catalog(
    payload: CatalogSeedRequest,
    db: AsyncSession = Depends(get_db),
) -> CatalogSeedResponse:
    categories = [payload.category] if payload.category else list(CATEGORY_KEYWORDS.keys())
    created_items = 0
    job_ids: list[str] = []

    for category in categories:
        if category not in CATEGORY_KEYWORDS:
            raise AppError("invalid_category", f"Unsupported category: {category}", 422)
        items = amazon_product_service.fetch_seed_items(category, payload.count)

        for candidate in items:
            existing = await db.execute(select(FurnitureItem).where(FurnitureItem.name == candidate.name))
            if existing.scalar_one_or_none():
                continue

            db.add(
                FurnitureItem(
                    name=candidate.name,
                    category=candidate.category,
                    brand=candidate.brand,
                    width_cm=candidate.width_cm,
                    depth_cm=candidate.depth_cm,
                    height_cm=candidate.height_cm,
                    amazon_asin=candidate.amazon_asin,
                    affiliate_url=candidate.affiliate_url,
                    price_inr=candidate.price_inr,
                    thumbnail_url=candidate.thumbnail_url,
                    glb_url=candidate.glb_url,
                    model_status=candidate.model_status,
                    description=candidate.description,
                    details_json=candidate.details_json,
                )
            )
            created_items += 1

    await db.commit()

    return CatalogSeedResponse(
        created_items=created_items,
        job_ids=job_ids,
        categories=categories,
    )

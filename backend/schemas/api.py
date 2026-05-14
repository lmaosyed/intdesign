import uuid
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class FurnitureItemSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str
    category: str
    brand: str | None = None
    width_cm: float
    depth_cm: float
    height_cm: float
    amazon_asin: str | None = None
    affiliate_url: str | None = None
    price_inr: int | None = None
    thumbnail_url: str
    glb_url: str | None = None
    model_status: str
    description: str | None = None
    details_json: dict[str, Any] | None = None
    placement_count: int
    created_at: datetime


class CatalogListResponse(BaseModel):
    items: list[FurnitureItemSchema]
    total: int


class CatalogSeedRequest(BaseModel):
    category: str | None = Field(default=None, description="Filter to one category if provided.")
    count: int = Field(default=12, ge=1, le=50)


class CatalogSeedResponse(BaseModel):
    created_items: int
    job_ids: list[str]
    categories: list[str]


class ModelGenerateRequest(BaseModel):
    furniture_id: uuid.UUID


class ModelGenerateResponse(BaseModel):
    job_id: str
    status: str


class ModelStatusResponse(BaseModel):
    status: str
    glb_url: str | None = None
    detail: str | None = None


class RenderSubmitResponse(BaseModel):
    job_id: uuid.UUID
    status: str


class RenderStatusResponse(BaseModel):
    status: str
    result_url: str | None = None
    error_detail: str | None = None


class PlacementEventRequest(BaseModel):
    furniture_id: uuid.UUID


class AnalyticsItem(BaseModel):
    furniture_id: uuid.UUID
    name: str
    category: str
    placement_count: int


class AnalyticsResponse(BaseModel):
    items: list[AnalyticsItem]

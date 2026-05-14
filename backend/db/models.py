import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class FurnitureItem(Base):
    __tablename__ = "furniture_items"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    category: Mapped[str] = mapped_column(String(50), nullable=False)
    brand: Mapped[str | None] = mapped_column(String(100), nullable=True)
    width_cm: Mapped[float] = mapped_column(nullable=False)
    depth_cm: Mapped[float] = mapped_column(nullable=False)
    height_cm: Mapped[float] = mapped_column(nullable=False)
    amazon_asin: Mapped[str | None] = mapped_column(String(20), nullable=True)
    affiliate_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    price_inr: Mapped[int | None] = mapped_column(Integer, nullable=True)
    thumbnail_url: Mapped[str] = mapped_column(Text, nullable=False)
    glb_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    model_status: Mapped[str] = mapped_column(String(20), nullable=False, default="pending")
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    details_json: Mapped[dict | None] = mapped_column(JSONB, nullable=True, default=dict)
    placement_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    render_jobs: Mapped[list["RenderJob"]] = relationship(back_populates="furniture")


class RenderJob(Base):
    __tablename__ = "render_jobs"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    furniture_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("furniture_items.id", ondelete="CASCADE"),
        nullable=False,
    )
    room_photo_url: Mapped[str] = mapped_column(Text, nullable=False)
    ar_screenshot_url: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="queued")
    result_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    replicate_id: Mapped[str | None] = mapped_column(String(100), nullable=True)
    error_detail: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    furniture: Mapped[FurnitureItem] = relationship(back_populates="render_jobs")

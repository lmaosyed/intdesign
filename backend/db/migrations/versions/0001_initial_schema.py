"""Initial RoomViz schema."""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


revision = "0001_initial_schema"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute('CREATE EXTENSION IF NOT EXISTS "pgcrypto";')

    op.create_table(
        "furniture_items",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text("gen_random_uuid()")),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("category", sa.String(length=50), nullable=False),
        sa.Column("brand", sa.String(length=100), nullable=True),
        sa.Column("width_cm", sa.Float(), nullable=False),
        sa.Column("depth_cm", sa.Float(), nullable=False),
        sa.Column("height_cm", sa.Float(), nullable=False),
        sa.Column("amazon_asin", sa.String(length=20), nullable=True),
        sa.Column("affiliate_url", sa.Text(), nullable=True),
        sa.Column("price_inr", sa.Integer(), nullable=True),
        sa.Column("thumbnail_url", sa.Text(), nullable=False),
        sa.Column("glb_url", sa.Text(), nullable=True),
        sa.Column("model_status", sa.String(length=20), nullable=False, server_default="pending"),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("details_json", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("placement_count", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
    )

    op.create_table(
        "render_jobs",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, server_default=sa.text("gen_random_uuid()")),
        sa.Column("furniture_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("furniture_items.id", ondelete="CASCADE"), nullable=False),
        sa.Column("room_photo_url", sa.Text(), nullable=False),
        sa.Column("ar_screenshot_url", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False, server_default="queued"),
        sa.Column("result_url", sa.Text(), nullable=True),
        sa.Column("replicate_id", sa.String(length=100), nullable=True),
        sa.Column("error_detail", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
    )

    op.create_index("ix_furniture_items_category", "furniture_items", ["category"])
    op.create_index("ix_furniture_items_model_status", "furniture_items", ["model_status"])
    op.create_index("ix_render_jobs_status", "render_jobs", ["status"])


def downgrade() -> None:
    op.drop_index("ix_render_jobs_status", table_name="render_jobs")
    op.drop_index("ix_furniture_items_model_status", table_name="furniture_items")
    op.drop_index("ix_furniture_items_category", table_name="furniture_items")
    op.drop_table("render_jobs")
    op.drop_table("furniture_items")

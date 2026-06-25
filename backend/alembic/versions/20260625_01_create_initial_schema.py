"""create initial schema

Revision ID: 20260625_01
Revises:
Create Date: 2026-06-25

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "20260625_01"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

service_interest_enum = postgresql.ENUM(
    "mobile_app", "ai_automation", "web_development", "other",
    name="service_interest_enum", create_type=False,
)
inquiry_status_enum = postgresql.ENUM(
    "new", "read", "replied", "archived",
    name="inquiry_status_enum", create_type=False,
)
portfolio_category_enum = postgresql.ENUM(
    "mobile_app", "ai_automation", "web_development", "saas",
    name="portfolio_category_enum", create_type=False,
)


def upgrade() -> None:
    op.execute("CREATE TYPE service_interest_enum AS ENUM ('mobile_app','ai_automation','web_development','other')")
    op.execute("CREATE TYPE inquiry_status_enum AS ENUM ('new','read','replied','archived')")
    op.execute("CREATE TYPE portfolio_category_enum AS ENUM ('mobile_app','ai_automation','web_development','saas')")

    op.create_table(
        "inquiries",
        sa.Column("id", postgresql.UUID(as_uuid=True), server_default=sa.text("gen_random_uuid()"), primary_key=True),
        sa.Column("full_name", sa.String(100), nullable=False),
        sa.Column("email", sa.String(255), nullable=False),
        sa.Column("phone", sa.String(20), nullable=True),
        sa.Column("company", sa.String(100), nullable=True),
        sa.Column("service_interest", service_interest_enum, nullable=False),
        sa.Column("message", sa.Text(), nullable=False),
        sa.Column("status", inquiry_status_enum, server_default="new", nullable=False),
        sa.Column("ip_address", postgresql.INET(), nullable=True),
        sa.Column("honeypot_triggered", sa.Boolean(), server_default="false", nullable=False),
        sa.Column("utm_source", sa.String(100), nullable=True),
        sa.Column("utm_medium", sa.String(100), nullable=True),
        sa.Column("utm_campaign", sa.String(100), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("NOW()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint("char_length(message) <= 2000", name="inquiries_message_length"),
    )

    op.create_table(
        "portfolio_projects",
        sa.Column("id", postgresql.UUID(as_uuid=True), server_default=sa.text("gen_random_uuid()"), primary_key=True),
        sa.Column("title", sa.String(160), nullable=False),
        sa.Column("slug", sa.String(180), nullable=False, unique=True),
        sa.Column("short_description", sa.String(280), nullable=False),
        sa.Column("full_description", sa.Text(), nullable=False),
        sa.Column("tech_stack", postgresql.JSONB(), server_default="[]", nullable=False),
        sa.Column("thumbnail_url", sa.Text(), nullable=True),
        sa.Column("live_url", sa.Text(), nullable=True),
        sa.Column("github_url", sa.Text(), nullable=True),
        sa.Column("category", portfolio_category_enum, nullable=False),
        sa.Column("is_featured", sa.Boolean(), server_default="false", nullable=False),
        sa.Column("sort_order", sa.Integer(), server_default="0", nullable=False),
        sa.Column("published_at", sa.DateTime(timezone=True), nullable=True),
    )

    op.create_table(
        "contact_rate_limits",
        sa.Column("ip_address", postgresql.INET(), primary_key=True),
        sa.Column("request_count", sa.Integer(), server_default="0", nullable=False),
        sa.Column("window_start", sa.DateTime(timezone=True), nullable=False),
    )

    op.create_table(
        "newsletter_subscribers",
        sa.Column("id", postgresql.UUID(as_uuid=True), server_default=sa.text("gen_random_uuid()"), primary_key=True),
        sa.Column("email", sa.String(255), nullable=False, unique=True),
        sa.Column("subscribed_at", sa.DateTime(timezone=True), server_default=sa.text("NOW()"), nullable=False),
        sa.Column("is_active", sa.Boolean(), server_default="true", nullable=False),
    )

    op.create_index("idx_inquiries_email", "inquiries", ["email"])
    op.create_index("idx_inquiries_status", "inquiries", ["status"])
    op.create_index("idx_inquiries_created_at", "inquiries", [sa.text("created_at DESC")])
    op.create_index("idx_portfolio_slug", "portfolio_projects", ["slug"])
    op.create_index("idx_portfolio_published_at", "portfolio_projects", [sa.text("published_at DESC")])
    op.create_index("idx_portfolio_sort_order", "portfolio_projects", ["sort_order"])
    op.create_index("idx_newsletter_email", "newsletter_subscribers", ["email"])


def downgrade() -> None:
    op.drop_table("newsletter_subscribers")
    op.drop_table("contact_rate_limits")
    op.drop_table("portfolio_projects")
    op.drop_table("inquiries")
    op.execute("DROP TYPE portfolio_category_enum")
    op.execute("DROP TYPE inquiry_status_enum")
    op.execute("DROP TYPE service_interest_enum")

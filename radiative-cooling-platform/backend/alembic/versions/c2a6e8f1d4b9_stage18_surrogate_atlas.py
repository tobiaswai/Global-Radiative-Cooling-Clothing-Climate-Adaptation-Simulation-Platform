"""Stage 18: surrogate climate atlas (ADR 0018).

Revision ID: c2a6e8f1d4b9
Revises: b7d1e3f5a9c2
"""

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision = "c2a6e8f1d4b9"
down_revision = "b7d1e3f5a9c2"
branch_labels = None
depends_on = None

JSONB = postgresql.JSONB(astext_type=sa.Text())


def upgrade() -> None:
    op.create_table(
        "surrogate_atlases",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("model_id", sa.String(36), nullable=True),
        sa.Column("status", sa.String(30), nullable=False),
        sa.Column("stage", sa.String(100), nullable=False),
        sa.Column("progress", sa.Integer(), server_default="0", nullable=False),
        sa.Column("request_json", JSONB, nullable=False),
        sa.Column("context_path", sa.Text(), nullable=True),
        sa.Column("context_sha256", sa.String(64), nullable=True),
        sa.Column("summary_json", JSONB, nullable=True),
        sa.Column("verifications_json", JSONB, nullable=True),
        sa.Column("model_version", sa.String(20), nullable=False),
        sa.Column("parameter_fingerprint", sa.String(64), nullable=False),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("cancel_requested_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(["model_id"], ["surrogate_models.id"], ondelete="SET NULL"),
    )
    op.create_index("ix_surrogate_atlases_status", "surrogate_atlases", ["status"])
    op.create_index("ix_surrogate_atlases_model_id", "surrogate_atlases", ["model_id"])


def downgrade() -> None:
    op.drop_table("surrogate_atlases")
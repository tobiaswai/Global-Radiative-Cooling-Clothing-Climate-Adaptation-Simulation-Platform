"""Stage 15: physics anchors for surrogate chunks, surrogate screening jobs (ADR 0014, 0015).

Revision ID: d9e2f6a4b7c1
Revises: c3f5a8d1e924
"""

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision = "d9e2f6a4b7c1"
down_revision = "c3f5a8d1e924"
branch_labels = None
depends_on = None

JSONB = postgresql.JSONB(astext_type=sa.Text())


def upgrade() -> None:
    op.add_column("surrogate_dataset_chunks", sa.Column("anchor_file_path", sa.Text(), nullable=True))
    op.add_column("surrogate_dataset_chunks", sa.Column("anchor_file_sha256", sa.String(64), nullable=True))
    op.add_column(
        "surrogate_datasets",
        sa.Column("anchored_chunks", sa.Integer(), server_default="0", nullable=False),
    )

    op.create_table(
        "surrogate_screenings",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("model_id", sa.String(36), nullable=True),
        sa.Column("status", sa.String(30), nullable=False),
        sa.Column("stage", sa.String(100), nullable=False),
        sa.Column("progress", sa.Integer(), server_default="0", nullable=False),
        sa.Column("request_json", JSONB, nullable=False),
        sa.Column("result_json", JSONB, nullable=True),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("cancel_requested_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(["model_id"], ["surrogate_models.id"], ondelete="SET NULL"),
    )
    op.create_index("ix_surrogate_screenings_status", "surrogate_screenings", ["status"])
    op.create_index("ix_surrogate_screenings_model_id", "surrogate_screenings", ["model_id"])


def downgrade() -> None:
    op.drop_table("surrogate_screenings")
    op.drop_column("surrogate_datasets", "anchored_chunks")
    op.drop_column("surrogate_dataset_chunks", "anchor_file_sha256")
    op.drop_column("surrogate_dataset_chunks", "anchor_file_path")
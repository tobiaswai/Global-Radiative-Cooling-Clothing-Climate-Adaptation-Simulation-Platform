"""Stage 17: assumption-robustness studies for inverse design (ADR 0017).

Revision ID: b7d1e3f5a9c2
Revises: f1c3a5e7b9d2
"""

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision = "b7d1e3f5a9c2"
down_revision = "f1c3a5e7b9d2"
branch_labels = None
depends_on = None

JSONB = postgresql.JSONB(astext_type=sa.Text())


def upgrade() -> None:
    op.create_table(
        "robustness_studies",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(200), nullable=False),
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
        sa.Column("finalize_started_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_robustness_studies_status", "robustness_studies", ["status"])

    op.add_column("optimization_jobs", sa.Column("robustness_study_id", sa.String(36), nullable=True))
    op.add_column("optimization_jobs", sa.Column("variant_key", sa.String(40), nullable=True))
    op.create_foreign_key(
        "fk_optimization_jobs_robustness_study_id", "optimization_jobs", "robustness_studies",
        ["robustness_study_id"], ["id"], ondelete="SET NULL",
    )
    op.create_index("ix_optimization_jobs_robustness_study_id", "optimization_jobs", ["robustness_study_id"])


def downgrade() -> None:
    op.drop_index("ix_optimization_jobs_robustness_study_id", table_name="optimization_jobs")
    op.drop_constraint("fk_optimization_jobs_robustness_study_id", "optimization_jobs", type_="foreignkey")
    op.drop_column("optimization_jobs", "variant_key")
    op.drop_column("optimization_jobs", "robustness_study_id")
    op.drop_table("robustness_studies")
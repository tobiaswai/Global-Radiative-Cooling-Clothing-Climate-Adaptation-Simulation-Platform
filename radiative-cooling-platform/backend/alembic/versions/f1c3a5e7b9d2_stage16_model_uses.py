"""Stage 16: use-specific surrogate acceptance (ADR 0016).

Revision ID: f1c3a5e7b9d2
Revises: d9e2f6a4b7c1
"""

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision = "f1c3a5e7b9d2"
down_revision = "d9e2f6a4b7c1"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "surrogate_models",
        sa.Column("accepted_uses", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
    )
    # Models trained before Stage 16 were only validated for prediction.
    op.execute(
        "UPDATE surrogate_models SET accepted_uses = "
        "CASE WHEN accepted THEN '[\"prediction\"]'::jsonb ELSE '[]'::jsonb END "
        "WHERE status = 'completed'"
    )


def downgrade() -> None:
    op.drop_column("surrogate_models", "accepted_uses")
"""Stage 14: surrogate bundle format; retire format-1 models (no conformal calibration).

Revision ID: c3f5a8d1e924
Revises: 7fb86c07f070
"""

import sqlalchemy as sa
from alembic import op

revision = "c3f5a8d1e924"
down_revision = "7fb86c07f070"  # the empty "check" revision left by Stage 13 is the current head
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("surrogate_models", sa.Column("bundle_format", sa.Integer(), nullable=True))
    op.execute(
        "UPDATE surrogate_models SET accepted = false, "
        "error_message = 'Stage 14: artifact format 1 has no conformal calibration; retrain this model' "
        "WHERE status = 'completed'"
    )


def downgrade() -> None:
    op.drop_column("surrogate_models", "bundle_format")
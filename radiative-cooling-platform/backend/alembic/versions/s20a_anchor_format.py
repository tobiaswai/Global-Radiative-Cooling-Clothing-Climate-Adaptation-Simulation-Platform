"""Stage 20: anchor file format per surrogate dataset chunk (ADR 0020).

Revision ID: s20a_anchor_format
Revises: d4f8a2c6e1b3
"""

import sqlalchemy as sa
from alembic import op

revision = "s20a_anchor_format"
down_revision = "d4f8a2c6e1b3"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("surrogate_dataset_chunks", sa.Column("anchor_format", sa.Integer(), nullable=True))
    op.execute(
        "UPDATE surrogate_dataset_chunks "
        "SET anchor_format = 1 "
        "WHERE anchor_file_path IS NOT NULL"
    )


def downgrade() -> None:
    op.drop_column("surrogate_dataset_chunks", "anchor_format")

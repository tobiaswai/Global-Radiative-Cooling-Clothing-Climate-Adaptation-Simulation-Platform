"""Stage 19: weather year on surrogate dataset chunks (ADR 0019).

Revision ID: d4f8a2c6e1b3
Revises: c2a6e8f1d4b9
"""

import sqlalchemy as sa
from alembic import op

revision = "d4f8a2c6e1b3"
down_revision = "c2a6e8f1d4b9"
branch_labels = None
depends_on = None

TABLE = "surrogate_dataset_chunks"
NAME = "uq_surrogate_chunk"
OLD_COLUMNS = {"dataset_id", "city_id", "month"}
NEW_COLUMNS = {"dataset_id", "city_id", "year", "month"}


def _drop_chunk_unique_constraints() -> None:
    for constraint in sa.inspect(op.get_bind()).get_unique_constraints(TABLE):
        if set(constraint["column_names"]) in (OLD_COLUMNS, NEW_COLUMNS):
            if constraint["name"]:
                op.drop_constraint(constraint["name"], TABLE, type_="unique")


def upgrade() -> None:
    op.add_column(TABLE, sa.Column("year", sa.Integer(), nullable=True))
    op.execute(
        "UPDATE surrogate_dataset_chunks AS c SET year = (d.spec_json ->> 'year')::int "
        "FROM surrogate_datasets AS d WHERE c.dataset_id = d.id"
    )
    missing = op.get_bind().execute(
        sa.text("SELECT count(*) FROM surrogate_dataset_chunks WHERE year IS NULL")
    ).scalar_one()
    if missing:
        raise RuntimeError(f"{missing} chunk(s) have no year in their dataset spec; fix spec_json first")
    op.alter_column(TABLE, "year", nullable=False)
    _drop_chunk_unique_constraints()
    op.create_unique_constraint(NAME, TABLE, ["dataset_id", "city_id", "year", "month"])


def downgrade() -> None:
    multi = op.get_bind().execute(sa.text(
        "SELECT count(*) FROM (SELECT dataset_id FROM surrogate_dataset_chunks "
        "GROUP BY dataset_id HAVING count(DISTINCT year) > 1) AS m"
    )).scalar_one()
    if multi:
        raise RuntimeError(f"{multi} multi-year dataset(s) exist; delete them before downgrading")
    _drop_chunk_unique_constraints()
    op.create_unique_constraint(NAME, TABLE, ["dataset_id", "city_id", "month"])
    op.drop_column(TABLE, "year")

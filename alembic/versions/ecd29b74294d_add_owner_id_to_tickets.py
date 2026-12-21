"""add owner_id to tickets

Revision ID: ecd29b74294d
Revises: 456baa827d85
Create Date: 2026-12-21 23:21:47.096691

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ecd29b74294d'
down_revision: Union[str, Sequence[str], None] = '456baa827d85'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Add as nullable so existing rows don't break
    op.add_column("tickets", sa.Column("owner_id", sa.Integer(), nullable=True))

    # 2. Backfill: give old tickets to the first user; drop them if no users exist
    op.execute("UPDATE tickets SET owner_id = (SELECT MIN(id) FROM users)")
    op.execute("DELETE FROM tickets WHERE owner_id IS NULL")

    # 3. Lock it down
    op.alter_column("tickets", "owner_id", nullable=False)

    op.create_index("ix_tickets_owner_id", "tickets", ["owner_id"])
    op.create_foreign_key(
        "fk_tickets_owner_id_users",
        "tickets", "users",
        ["owner_id"], ["id"],
        ondelete="CASCADE",
    )


def downgrade() -> None:
    op.drop_constraint("fk_tickets_owner_id_users", "tickets", type_="foreignkey")
    op.drop_index("ix_tickets_owner_id", table_name="tickets")
    op.drop_column("tickets", "owner_id")

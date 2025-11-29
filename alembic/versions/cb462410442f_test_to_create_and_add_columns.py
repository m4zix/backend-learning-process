"""test to create and add columns

Revision ID: cb462410442f
Revises:
Create Date: 2025-11-29 13:23:09.952813

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "cb462410442f"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "poster",
        sa.Column("id", sa.Integer, nullable=False, primary_key=True),
        sa.Column("img", sa.String(255), nullable=False),
    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("poster")
    pass

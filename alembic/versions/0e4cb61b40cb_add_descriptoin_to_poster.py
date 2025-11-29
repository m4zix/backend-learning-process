"""add descriptoin to poster

Revision ID: 0e4cb61b40cb
Revises: cb462410442f
Create Date: 2025-11-29 14:43:27.402832

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "0e4cb61b40cb"
down_revision: Union[str, Sequence[str], None] = "cb462410442f"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("poster", sa.Column("description", sa.String(255), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('poster')
    pass

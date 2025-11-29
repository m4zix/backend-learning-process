"""test to add and drop column to poster

Revision ID: d67cf97bc546
Revises: 0e4cb61b40cb
Create Date: 2025-11-29 15:03:29.330912

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "d67cf97bc546"
down_revision: Union[str, Sequence[str], None] = "0e4cb61b40cb"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("poster", sa.Column("test", sa.String(22)))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass

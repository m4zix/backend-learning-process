"""test to add and drop column to poster

Revision ID: 4bb8fbea32dc
Revises: d67cf97bc546
Create Date: 2025-11-29 15:05:12.157816

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "4bb8fbea32dc"
down_revision: Union[str, Sequence[str], None] = "d67cf97bc546"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("test", sa.Integer))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "test")
    pass

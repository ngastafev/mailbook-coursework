"""V3_contract: drop old email column

Revision ID: 70477b27e34f
Revises: 651120dd0076
Create Date: 2026-12-16 00:40:27.952418

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '70477b27e34f'
down_revision: Union[str, None] = '651120dd0076'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None



def upgrade() -> None:
    # Теперь мы можем удалить старую колонку, так как все данные уже в work_email,
    # а код приложения использует только work_email.
    op.drop_column('users', 'email')

def downgrade() -> None:
    # Восстанавливаем колонку (данные в ней будут пустыми, но схема восстановится)
    op.add_column('users', sa.Column('email', sa.String(100), nullable=True))

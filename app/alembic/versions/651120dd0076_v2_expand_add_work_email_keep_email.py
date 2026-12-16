"""V2_expand: add work_email, keep email

Revision ID: 651120dd0076
Revises: 429e6370467e
Create Date: 2026-12-16 00:28:50.905746

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '651120dd0076'
down_revision: Union[str, None] = 'e8ef991923ae'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    # 1. Добавляем новые колонки (пока nullable, чтобы не ломать старые вставки)
    op.add_column('users', sa.Column('work_email', sa.String(100), nullable=True))
    op.add_column('users', sa.Column('personal_email', sa.String(100), nullable=True))

def downgrade() -> None:
    # БЕЗОПАСНЫЙ ОТКАТ: мы удаляем только НОВЫЕ, еще не заполненные (или дублирующие) колонки.
    # Старая колонка 'email' с реальными данными остается нетронутой!
    op.drop_column('users', 'personal_email')
    op.drop_column('users', 'work_email')
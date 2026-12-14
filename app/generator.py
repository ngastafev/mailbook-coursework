import random
import string
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models import User

def random_login(length: int = 8) -> str:
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

async def generate_users(session: AsyncSession, count: int = 10000):
    # Проверяем, есть ли уже данные
    result = await session.execute(select(User))
    if result.scalars().first():
        return

    logins = set()
    while len(logins) < count:
        logins.add(random_login())

    users = [User(login=l, email=f"{l}@krutayapochta.ru") for l in logins]
    session.add_all(users)
    await session.commit()
    print(f"[generator] Создано {count} записей")
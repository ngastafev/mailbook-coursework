import asyncio
from sqlalchemy import update, text
from database import engine

async def backfill():
    print("Начинаю перенос данных из email в work_email...")
    async with engine.begin() as conn:
        # Копируем данные: UPDATE users SET work_email = email WHERE work_email IS NULL
        result = await conn.execute(text("""
            UPDATE users 
            SET work_email = email 
            WHERE work_email IS NULL
        """))
        print(f"Обновлено записей: {result.rowcount}")

if __name__ == "__main__":
    asyncio.run(backfill())
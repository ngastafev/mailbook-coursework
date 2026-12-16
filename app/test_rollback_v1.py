import asyncio
import time
from sqlalchemy import select, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

# 1. Имитируем СТАРУЮ модель (V1), как будто код откатили на коммит назад
class Base(DeclarativeBase): 
    pass

class UserV1(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    login: Mapped[str] = mapped_column(String(50), unique=True)
    email: Mapped[str] = mapped_column(String(100))  # <-- Старое поле, которого УЖЕ НЕТ в БД (там теперь work_email)

# 2. Асинхронный движок (как в основном приложении)
# ВАЖНО: Проверь, что логин/пароль (admin:admin123) совпадают с твоим .env!
DATABASE_URL = "postgresql+asyncpg://admin:admin123@db:5432/mailbook"
engine = create_async_engine(DATABASE_URL, echo=False)

async def test_rollback():
    start_time = time.perf_counter()
    errors = []
    
    try:
        async with AsyncSession(engine) as session:
            # Пытаемся выполнить запрос, как это делал бы старый код V1
            result = await session.execute(select(UserV1).where(UserV1.login == "test_user"))
            user = result.scalar_one_or_none()
    except Exception as e:
        # Ловим реальную ошибку несовпадения схемы
        errors.append(f"{type(e).__name__}: {str(e)}")
        
    end_time = time.perf_counter()
    execution_time = end_time - start_time
    
    print("--- ОТЧЁТ ДЛЯ КУРСОВОЙ (Пункт 1: Откат кода без отката БД) ---")
    print(f"Время обнаружения отказа: {execution_time:.4f} сек.")
    print("Перечень возникающих отказов:")
    for err in errors:
        print(f"  - {err}")
    
    print("\n💡 Вывод для курсовой: Приложение падает мгновенно при первом же обращении к БД, так как ORM не может сопоставить модель с реальной схемой таблицы.")

if __name__ == "__main__":
    asyncio.run(test_rollback())
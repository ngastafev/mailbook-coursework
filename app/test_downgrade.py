import asyncio
import time
import subprocess
from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import create_async_engine

DATABASE_URL = "postgresql+asyncpg://admin:admin123@db:5432/mailbook"
engine = create_async_engine(DATABASE_URL, echo=False)

async def check_data():
    """Проверяет количество записей и наличие данных в колонках"""
    async with engine.connect() as conn:
        # Считаем общее количество юзеров
        total_users = await conn.scalar(select(text("COUNT(*)")).select_from(text("users")))
        
        # Проверяем, есть ли колонка email (вернёт True/False)
        # Для PostgreSQL проверяем information_schema
        res = await conn.execute(text("""
            SELECT EXISTS (
                SELECT 1 FROM information_schema.columns 
                WHERE table_name = 'users' AND column_name = 'email'
            )
        """))
        has_email = res.scalar()
        
        return total_users, has_email

async def main():
    print("--- ЗАМЕР НАИВНОГО ОТКАТА (Downgrade) ---")
    
    # 1. Состояние ДО отката
    total_before, has_email_before = await check_data()
    print(f"1. ДО отката: Записей = {total_before}, Колонка 'email' существует = {has_email_before}")
    
    # 2. Замер времени отката
    print("2. Выполняю alembic downgrade -1 ...")
    start_time = time.perf_counter()
    
    # Вызываем alembic как подпроцесс
    result = subprocess.run(
        ["python", "-m", "alembic", "downgrade", "-1"],
        capture_output=True,
        text=True,
        cwd="/app"
    )
    
    end_time = time.perf_counter()
    downgrade_time = end_time - start_time
    
    if result.returncode != 0:
        print(f"❌ Ошибка отката:\n{result.stderr}")
        return
        
    print(f"✅ Откат завершён за {downgrade_time:.4f} сек.")
    
    # 3. Состояние ПОСЛЕ отката
    total_after, has_email_after = await check_data()
    print(f"3. ПОСЛЕ отката: Записей = {total_after}, Колонка 'email' существует = {has_email_after}")
    
    print("\n💡 ВЫВОД ДЛЯ КУРСОВОЙ:")
    print(f"- Время восстановления (downgrade): {downgrade_time:.4f} сек.")
    print(f"- Потери данных: При использовании op.drop_column данные из удаляемой колонки безвозвратно теряются.")
    print(f"- Целостность строк: Общее количество строк ({total_after}) сохраняется, но содержимое удалённых колонок утрачено.")

if __name__ == "__main__":
    asyncio.run(main())
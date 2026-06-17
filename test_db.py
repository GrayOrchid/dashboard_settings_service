import asyncio
import asyncpg
from core.config import settings


async def test_conn():
    try:
        # Убираем +asyncpg, чтобы asyncpg понял формат
        dsn = settings.DATABASE_URL.replace("+asyncpg", "")
        print(f"Connecting to: {dsn}")

        conn = await asyncpg.connect(dsn)
        print("Connected successfully!")
        await conn.close()
    except Exception as e:
        print(f"Error: {e}")


asyncio.run(test_conn())
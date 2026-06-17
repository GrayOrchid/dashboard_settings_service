from sqlalchemy.ext.declarative import declarative_base
import ssl
import asyncpg
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.exc import DisconnectionError
from core.config import settings

ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE

engine = create_async_engine(
    settings.DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
    pool_size=3,
    max_overflow=0,
    pool_timeout=60,
    pool_recycle=600,
    pool_reset_on_return='rollback',
    connect_args={
        "ssl": ssl_context,
        "server_settings": {
            "jit": "off",
            "tcp_keepalives": "1",
            "tcp_keepalives_idle": "30",
            "tcp_keepalives_interval": "10",
            "tcp_keepalives_count": "5"
        }
    }
)

direct_engine = create_async_engine(
    settings.DIRECT_DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
    connect_args={"ssl": ssl_context}
)

async_session = async_sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

Base = declarative_base()


async def get_db():
    async with async_session() as session:
        try:
            # Более надёжная проверка соединения
            await session.execute(text("SELECT 1"))
            yield session
        except (DisconnectionError, ConnectionResetError,
                asyncpg.exceptions.ConnectionDoesNotExistError,
                asyncpg.exceptions.InterfaceError, Exception) as e:
            print(f"[DB] Connection error: {type(e).__name__}: {e}")  # для отладки
            await session.rollback()
            await session.close()
            raise
        finally:
            await session.close()
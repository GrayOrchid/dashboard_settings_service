import asyncio
from logging.config import fileConfig

from sqlalchemy import pool
from sqlalchemy.ext.asyncio import async_engine_from_config
from alembic import context

from core.config import settings
# 👇 СЮДА ВСТАВЛЯЕШЬ ТОТ САМЫЙ ПРАВИЛЬНЫЙ ИМПОРТ ИЗ МОДЕЛИ
from core.db import Base      # Alembic берет метаданные отсюда
import models


config = context.config

# Читаем логгеры из alembic.ini
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# 3. Передаем Alembic метаданные наших моделей
target_metadata = Base.metadata

# 4. Подсовываем URL для миграций (DIRECT_DATABASE_URL на порт 5432)
# Миграции нельзя гонять через Transaction Pooler (порт 6543)
config.set_main_option("sqlalchemy.url", settings.DIRECT_DATABASE_URL)


def run_migrations_offline() -> None:
    """Запуск миграций в offline-режиме."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection):
    context.configure(connection=connection, target_metadata=target_metadata)
    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """Запуск миграций в асинхронном online-режиме (для asyncpg)."""
    import ssl

    # 1. Создаем SSL-контекст, который доверяет Supabase на локальной машине
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE  # Отключаем строгую верификацию цепи

    # 2. Передаем этот контекст вместо обычного True
    connect_args = {"ssl": ssl_context}

    configuration = config.get_section(config.config_ini_section, {})
    configuration["sqlalchemy.url"] = settings.DIRECT_DATABASE_URL
    connectable = async_engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
        connect_args=connect_args,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    """Точка входа для online-режима."""
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
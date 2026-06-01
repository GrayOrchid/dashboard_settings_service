# main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI
from core import settings
from core.db import engine
from models import Base
from routes import v1_router

# Убедись, что здесь в скобках написано app: FastAPI
@asynccontextmanager
async def lifespan(app: FastAPI):
    # При старте создаем таблицы
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # При выключении закрываем коннект
    await engine.dispose()

app = FastAPI(
    title="Bot Dashboard Backend",
    version="1.0.0",
    docs_url="/docs" if settings.ENV == "development" else None,
    lifespan=lifespan
)

app.include_router(v1_router, prefix="/api")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8080, reload=True)
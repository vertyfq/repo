"""Точка входа FastAPI."""
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import router
from app.database import engine, Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Создание таблиц при старте (для упрощения; в проде — только миграции)."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(
    title="MarketIntelligence API",
    description="Отслеживание количества объявлений по запросу и региону",
    lifespan=lifespan,
)
app.include_router(router)

"""
Воркер: раз в час опрашивает все задачи и записывает счётчик в БД.
Запуск: python -m app.worker
"""
import asyncio
import logging
from datetime import datetime

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.database import AsyncSessionLocal, engine, Base
from app.models import Stat, Task
from app.scraper import get_listings_count

logging.basicConfig(level=getattr(logging, settings.log_level))
logger = logging.getLogger(__name__)


async def poll_all() -> None:
    """Для каждой задачи получает счётчик и пишет в stats."""
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(Task))
        tasks = result.scalars().all()
    for task in tasks:
        try:
            count = await get_listings_count(task.query, task.region)
            async with AsyncSessionLocal() as session:
                session.add(Stat(task_id=task.id, count=count))
                await session.commit()
            logger.info("task_id=%s count=%s", task.id, count)
        except Exception as e:
            logger.exception("task_id=%s error=%s", task.id, e)


async def main() -> None:
    """Создаёт таблицы и запускает планировщик раз в час."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    scheduler = AsyncIOScheduler()
    scheduler.add_job(poll_all, "interval", hours=1, next_run_time=datetime.utcnow())
    scheduler.start()
    logger.info("Worker started, polling every 1 hour")
    while True:
        await asyncio.sleep(3600)


if __name__ == "__main__":
    asyncio.run(main())

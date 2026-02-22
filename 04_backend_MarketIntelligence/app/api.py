"""Эндпоинты API."""
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import Stat, Task
from app.schemas import AddRequest, AddResponse, StatPoint, StatResponse

router = APIRouter(prefix="/api", tags=["api"])


@router.post("/add", response_model=AddResponse)
async def add(body: AddRequest, db: AsyncSession = Depends(get_db)) -> AddResponse:
    """
    Регистрирует пару (поисковая фраза, регион) и возвращает её id.
    """
    task = Task(query=body.query, region=body.region)
    db.add(task)
    await db.flush()
    await db.refresh(task)
    return AddResponse(id=task.id)


@router.get("/stat", response_model=StatResponse)
async def stat(
    task_id: int = Query(..., description="ID задачи"),
    from_ts: datetime | None = Query(None, description="Начало интервала"),
    to_ts: datetime | None = Query(None, description="Конец интервала"),
    db: AsyncSession = Depends(get_db),
) -> StatResponse:
    """
    Возвращает счётчики и временные метки по задаче за указанный интервал.
    """
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    q = select(Stat).where(Stat.task_id == task_id).order_by(Stat.recorded_at)
    if from_ts is not None:
        q = q.where(Stat.recorded_at >= from_ts)
    if to_ts is not None:
        q = q.where(Stat.recorded_at <= to_ts)
    result = await db.execute(q)
    rows = result.scalars().all()
    return StatResponse(
        task_id=task_id,
        stats=[StatPoint(timestamp=r.recorded_at, count=r.count) for r in rows],
    )

"""Pydantic-схемы API."""
from datetime import datetime

from pydantic import BaseModel, Field


class AddRequest(BaseModel):
    """Тело POST /add."""

    query: str
    region: str


class AddResponse(BaseModel):
    """Ответ POST /add."""

    id: int


class StatPoint(BaseModel):
    """Одна точка статистики."""

    timestamp: datetime
    count: int


class StatResponse(BaseModel):
    """Ответ GET /stat."""

    task_id: int
    stats: list[StatPoint] = Field(default_factory=list)

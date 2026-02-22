"""Модели БД."""
from sqlalchemy import BigInteger, Column, DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import relationship

from app.database import Base


class Task(Base):
    """Пара запрос + регион."""

    __tablename__ = "tasks"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    query = Column(String(512), nullable=False)
    region = Column(String(256), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    stats = relationship("Stat", back_populates="task", order_by="Stat.recorded_at")


class Stat(Base):
    """Счётчик объявлений на момент времени."""

    __tablename__ = "stats"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    task_id = Column(BigInteger, ForeignKey("tasks.id"), nullable=False)
    count = Column(Integer, nullable=False)
    recorded_at = Column(DateTime(timezone=True), server_default=func.now())

    task = relationship("Task", back_populates="stats")

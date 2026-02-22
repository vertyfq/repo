"""БД и кеш погоды."""
import os
from datetime import datetime, timedelta

from sqlalchemy import Column, DateTime, Float, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()
_engine = None
_Session = None


class WeatherCache(Base):
    """Кеш погоды по городу."""

    __tablename__ = "weather_cache"

    city = Column(String(128), primary_key=True)
    temp_c = Column(Float, nullable=False)
    pressure_mm = Column(Float, nullable=False)
    wind_speed = Column(Float, nullable=False)
    cached_at = Column(DateTime, nullable=False)

    def is_fresh(self, ttl_minutes: int = 30) -> bool:
        return datetime.utcnow() - self.cached_at < timedelta(minutes=ttl_minutes)


def get_engine():
    global _engine
    if _engine is None:
        url = os.environ.get("DATABASE_URL", "sqlite:///weather.db")
        if url.startswith("postgresql://"):
            url = url.replace("postgresql://", "postgresql+psycopg2://", 1)
        _engine = create_engine(url)
    return _engine


def get_session():
    global _Session
    if _Session is None:
        _Session = sessionmaker(bind=get_engine(), expire_on_commit=False)
    return _Session()


def init_db():
    Base.metadata.create_all(get_engine())

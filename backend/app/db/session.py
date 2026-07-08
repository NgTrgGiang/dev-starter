"""Engine + session factory + dependency cho FastAPI.

Dùng trong router/service:
    from fastapi import Depends
    from app.db.session import get_db

    @router.get("/...")
    def handler(db: Session = Depends(get_db)):
        ...
"""
from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import settings

engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db() -> Generator[Session, None, None]:
    """Mở session cho một request, đóng khi xong."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

"""Base class cho mọi model SQLAlchemy.

Mọi model kế thừa `Base`. Alembic dùng `Base.metadata` để autogenerate migration,
nên MỌI model phải được import (xem app/models/__init__.py).
"""
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass

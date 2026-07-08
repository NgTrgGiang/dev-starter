# models/ — bảng DB (SQLAlchemy)

Mỗi bảng một file, kế thừa `Base` (từ `app.db.base`). Đây là **nguồn sự thật** của
cấu trúc dữ liệu; Alembic sinh migration từ đây.

## Khuôn mẫu / Pattern
```python
# app/models/user.py
from datetime import datetime
from sqlalchemy import String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
```

## Quan trọng
- Sau khi thêm/sửa model → **import** nó trong `app/models/__init__.py`.
- Rồi tạo migration: `make revision m="add users table"` và review file sinh ra.
- Cột vector (pgvector): `from pgvector.sqlalchemy import Vector` → `mapped_column(Vector(1536))`.

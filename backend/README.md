# Backend

FastAPI + SQLAlchemy + Alembic + Postgres/pgvector.

## Chạy nhanh / Quick run

```bash
uv sync                          # cài deps
cp ../.env.example ../.env       # nếu chưa có
alembic upgrade head             # migrate DB
uvicorn app.main:app --reload    # -> http://localhost:8000/docs
```

## Cây thư mục / Tree

```
app/
├── main.py          # điểm vào FastAPI, gắn router
├── core/            # config (.env), security (JWT/hash), deps dùng chung
├── api/             # router — mỏng, chỉ gọi service
├── services/        # business logic (nơi test nhiều nhất)
├── models/          # bảng DB (SQLAlchemy)
├── schemas/         # hợp đồng dữ liệu API (Pydantic)
├── db/              # engine, session, base
├── llm/             # adapter LLM (đổi provider dễ)
└── worker.py        # tác vụ nền (arq)
alembic/             # migration
tests/               # pytest
```

Luồng: **api → service → model/db**. Chi tiết: [../docs/ARCHITECTURE.md](../docs/ARCHITECTURE.md).

## Migration

```bash
make revision m="add users table"   # sinh migration từ thay đổi model
make migrate                        # áp dụng
```

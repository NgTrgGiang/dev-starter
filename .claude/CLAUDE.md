# Hướng dẫn cho AI coding tools / Context for AI assistants

File này cho Claude Code (và các trợ lý khác) hiểu nhanh dự án. Cập nhật khi kiến trúc đổi.

## Dự án là gì
App AI full-stack dựng từ khung `dev-starter`. Xem [README.md](../README.md).

## Stack
- Backend: FastAPI, SQLAlchemy 2.0, Alembic, Postgres + pgvector, JWT tự host, arq worker.
- Frontend: React + Vite + TypeScript + Tailwind.
- Infra: Docker Compose (dev), Caddy (prod).

## Quy tắc khi sửa code
1. **Kiến trúc phân lớp**: api → service → model/db. Router mỏng, logic ở service.
   Chi tiết: [docs/ARCHITECTURE.md](../docs/ARCHITECTURE.md).
2. **Quy ước**: [docs/CONVENTIONS.md](../docs/CONVENTIONS.md).
   - Docs/chú thích: tiếng Việt. Code/tên: tiếng Anh.
3. **Config** đọc qua `app/core/config.py`, không `os.getenv` rải rác.
4. Đổi model DB ⇒ tạo migration (`make revision m="..."`), review trước khi commit.
5. Frontend gọi API chỉ qua `src/lib/api.ts`.
6. Không commit `.env` / secret.

## Lệnh hay dùng
- `make dev` — chạy backend hot reload.
- `make web` — chạy frontend.
- `make migrate` / `make revision m="..."` — migration.
- `make test` — pytest.

## Quyết định kiến trúc quan trọng
Ghi ở [docs/DECISIONS.md](../docs/DECISIONS.md). Đọc trước khi đề xuất đổi lớn.

# Bắt đầu / Getting Started

Hướng dẫn dựng dự án mới từ khung `dev-starter`.

## 1. Chuẩn bị / Prerequisites

- Python 3.11+ và [uv](https://docs.astral.sh/uv/) (hoặc `pip` + `venv`)
- Node.js 20+ và `npm`
- Docker Desktop (cho db + redis)

## 2. Clone khung & khởi tạo

```bash
cp -r dev-starter my-project && cd my-project
rm -rf .git && git init
cp .env.example .env          # điền secrets thật
```

Đổi tên project ở 3 chỗ:
- `backend/pyproject.toml` → `name = "..."`
- `frontend/package.json` → `"name": "..."`
- `docker-compose.yml` → nếu cần đổi tên volume/service

Sinh JWT secret:
```bash
openssl rand -hex 32   # dán vào JWT_SECRET trong .env
```

## 3. Dựng hạ tầng

```bash
docker compose up -d db redis   # chỉ db + redis
# hoặc: docker compose up -d     # cả stack trong docker
```

## 4. Backend

```bash
cd backend
uv sync                          # cài deps từ pyproject.toml
alembic upgrade head             # tạo bảng (sau khi bạn viết model + migration đầu tiên)
uvicorn app.main:app --reload    # http://localhost:8000/docs
```

## 5. Frontend

```bash
cd frontend
npm install
npm run dev                      # http://localhost:5173
```

## 6. Thứ tự khuyến nghị khi bắt tay code

1. Định nghĩa **model** (`backend/app/models/`) → tạo migration (`make revision m="..."`).
2. Viết **schema** Pydantic (`backend/app/schemas/`).
3. Viết **service** (business logic, `backend/app/services/`).
4. Expose qua **router** (`backend/app/api/`).
5. Gọi từ frontend qua **api client** (`frontend/src/lib/api.ts`).

> Mẹo: giữ router mỏng, đẩy logic xuống service. Xem [CONVENTIONS.md](CONVENTIONS.md).

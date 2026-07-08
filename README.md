# dev-starter

> Khung xương (skeleton) cho các dự án **full-stack AI app** trong tương lai.
> A reusable skeleton for future full-stack AI applications.

**Stack mặc định / Default stack**

| Lớp / Layer | Công nghệ / Tech |
|---|---|
| Backend | Python 3.11+, FastAPI, SQLAlchemy 2.0, Alembic, Pydantic |
| Database | PostgreSQL + `pgvector` |
| Auth | JWT (HS256) tự host, bcrypt |
| LLM | `anthropic` / `openai` (adapter đổi provider dễ dàng) |
| Async job | `arq` + Redis (worker chạy tác vụ nền) |
| Frontend | React + Vite + TypeScript + Tailwind |
| Infra | Docker Compose (dev), Caddy reverse proxy (prod) |

Đây là **khung rỗng có hướng dẫn**: cấu trúc thư mục + file cấu hình + placeholder kèm chú thích.
Bạn điền code vào các chỗ đánh dấu `TODO`. Mỗi thư mục có `README.md` nói rõ "cái gì nằm ở đây".

---

## Bắt đầu một dự án mới / Start a new project

```bash
# 1. Copy khung này sang thư mục dự án mới
cp -r dev-starter my-new-project && cd my-new-project

# 2. Khởi tạo git sạch
rm -rf .git && git init

# 3. Tạo file môi trường từ mẫu
cp .env.example .env      # rồi điền secrets thật vào .env

# 4. Đổi tên project trong: pyproject.toml, frontend/package.json, docker-compose.yml
# 5. Dựng hạ tầng dev
docker compose up -d db redis
```

Chi tiết từng bước xem [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md).

---

## Cấu trúc / Structure

```
dev-starter/
├── README.md                 # file này
├── .env.example              # mẫu biến môi trường (KHÔNG commit .env thật)
├── .gitignore
├── Makefile                  # lệnh tắt: make dev / make migrate / make test
├── docker-compose.yml        # dev: db + redis + backend + frontend + worker
├── docker-compose.prod.yml   # prod (placeholder)
├── Caddyfile.example         # reverse proxy cho prod
│
├── docs/                     # tài liệu: kiến trúc, quy ước, quyết định
├── backend/                  # FastAPI + DB + LLM + worker
├── frontend/                 # React + Vite + TS + Tailwind
├── scripts/                  # script tiện ích (bootstrap, seed, ...)
└── .claude/                  # cấu hình cho AI coding tools
```

Đọc tiếp:
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) — kiến trúc tổng thể & luồng dữ liệu.
- [docs/CONVENTIONS.md](docs/CONVENTIONS.md) — quy ước code, đặt tên, commit.
- [docs/DECISIONS.md](docs/DECISIONS.md) — nhật ký quyết định kiến trúc (ADR).

---

## Quy ước ngôn ngữ / Language convention

- **Văn xuôi, chú thích, docs**: tiếng Việt.
- **Tên biến/hàm/class, tên file, thuật ngữ kỹ thuật**: tiếng Anh.

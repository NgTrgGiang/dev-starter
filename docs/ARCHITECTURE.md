# Kiến trúc / Architecture

## Tổng quan / Overview

```
                    ┌──────────────┐        HTTP/JSON       ┌──────────────────┐
   Người dùng  ───▶ │   Frontend   │ ─────────────────────▶ │     Backend      │
   (browser)        │ React + Vite │  VITE_API_BASE_URL      │     FastAPI      │
                    └──────────────┘                         └───────┬──────────┘
                                                                     │
                       ┌─────────────────────────┬───────────────────┼─────────────────┐
                       ▼                          ▼                   ▼                 ▼
                 ┌───────────┐            ┌──────────────┐     ┌────────────┐    ┌────────────┐
                 │ Postgres  │            │    Redis     │     │  LLM API   │    │   Worker   │
                 │ +pgvector │            │ queue/cache  │     │anthropic/  │    │   (arq)    │
                 └───────────┘            └──────────────┘     │  openai    │    └────────────┘
                                                               └────────────┘
```

## Backend — kiến trúc phân lớp / Layered

Luồng một request: **api → service → model/db**. Router mỏng, logic nằm ở service.

| Lớp | Thư mục | Trách nhiệm |
|---|---|---|
| **api** | `app/api/` | Khai báo route, validate input/output (schema), gọi service. Không chứa business logic. |
| **service** | `app/services/` | Business logic thuần: điều phối, tính toán, gọi LLM/DB. Dễ test độc lập. |
| **models** | `app/models/` | Bảng DB (SQLAlchemy). Nguồn sự thật của cấu trúc dữ liệu. |
| **schemas** | `app/schemas/` | Hợp đồng dữ liệu vào/ra API (Pydantic). Tách khỏi model DB. |
| **db** | `app/db/` | Engine, session, base class. |
| **core** | `app/core/` | Config (đọc `.env`), security (JWT, hash), dependencies dùng chung. |
| **llm** | `app/llm/` | Adapter cho LLM — đổi provider mà không sửa service. |
| **worker** | `app/worker.py` | Tác vụ nền (import file, gọi LLM lâu) chạy ngoài request để API không timeout. |

**Vì sao tách schema khỏi model?** Model phản ánh DB; schema phản ánh API. Tách ra để đổi
DB không lộ ra ngoài, và ẩn được field nhạy cảm (vd `password_hash`).

## Async job — vì sao cần worker?

Tác vụ nặng (xử lý file lớn, gọi LLM nhiều bước) không nên chạy trong request HTTP.
API đẩy job vào Redis, trả về ngay; `worker` (arq) tiêu thụ job nền. Client hỏi trạng thái sau.

## Frontend

- `src/pages/` — màn hình theo route.
- `src/components/` — UI tái sử dụng.
- `src/lib/api.ts` — nơi DUY NHẤT gọi backend (gắn base URL, token, xử lý lỗi).

## Nguyên tắc / Principles

1. **Một chiều phụ thuộc**: api → service → db. Không đi ngược.
2. **Config qua env**, không hard-code secret/URL.
3. **Adapter cho thứ dễ đổi**: LLM provider, storage — giấu sau interface.

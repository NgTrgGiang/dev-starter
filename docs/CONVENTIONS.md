# Quy ước / Conventions

## Ngôn ngữ / Language
- **Docs, chú thích, commit message mô tả**: tiếng Việt.
- **Code** (tên biến/hàm/class/file, thuật ngữ): tiếng Anh.

## Đặt tên / Naming

| Đối tượng | Quy tắc | Ví dụ |
|---|---|---|
| Biến, hàm (Python) | `snake_case` | `get_user_by_id` |
| Class | `PascalCase` | `UserService` |
| Hằng số | `UPPER_SNAKE` | `JWT_EXPIRE_MINUTES` |
| File Python | `snake_case.py` | `auth_service.py` |
| Component React | `PascalCase.tsx` | `LoginForm.tsx` |
| Biến/hàm TS | `camelCase` | `fetchUser` |
| Route API | `kebab` số nhiều | `/api/users`, `/api/chat-sessions` |
| Bảng DB | `snake_case` số nhiều | `users`, `chat_messages` |

## Backend
- Router chỉ điều phối; đẩy logic xuống **service**.
- Mọi input/output API đi qua **schema** Pydantic, không trả thẳng model.
- Đọc cấu hình qua `app/core/config.py` (pydantic-settings), **không** `os.getenv` rải rác.
- Mỗi thay đổi schema DB ⇒ một **migration** (`make revision m="..."`), review file sinh ra trước khi commit.
- Format & lint: `ruff format` + `ruff check`.

## Frontend
- Gọi backend chỉ qua `src/lib/api.ts`. Không `fetch` rải rác trong component.
- State server (dữ liệu từ API) tách khỏi state UI.

## Git / Commit
Dùng [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: thêm đăng nhập bằng JWT
fix: sửa lỗi timeout khi import file lớn
docs: cập nhật hướng dẫn deploy
refactor: tách llm adapter khỏi chat service
chore: nâng cấp deps
```

- Branch: `feature/<mô-tả-ngắn>`, `fix/<...>`.
- Không commit `.env`, secret, file build, `node_modules/`.

## Test
- Backend: `pytest`, test **service** là ưu tiên (logic ở đó).
- Đặt test cạnh tầng nó kiểm: `backend/tests/`.

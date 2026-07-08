# api/ — tầng route

Chứa các **router**. Nguyên tắc: router **mỏng** — chỉ nhận request, validate qua
schema, gọi **service**, trả về schema. KHÔNG viết business logic ở đây.

```
api/
├── router.py        # gom mọi router con -> api_router (main.py gắn 1 lần)
├── deps.py          # (TODO) dependency dùng chung: get_current_user, phân quyền...
└── routes/
    ├── health.py    # router mẫu
    └── <feature>.py # mỗi nhóm chức năng một file: users.py, auth.py, chat.py...
```

## Thêm một endpoint mới
1. Tạo `routes/<feature>.py` với `router = APIRouter(prefix="/<feature>", tags=[...])`.
2. Import & `include_router` trong `router.py`.
3. Logic thật đặt ở `app/services/<feature>_service.py`.

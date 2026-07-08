# scripts/

Script tiện ích cho dev/vận hành. Ví dụ nên có:

- `new-project.ps1` / `new-project.sh` — nhân bản khung này thành dự án mới.
- `seed.py` — nạp dữ liệu mẫu vào DB khi dev.
- `deploy.sh` — quy trình deploy (khi lên prod).

Giữ script **idempotent** (chạy nhiều lần không hỏng) và có mô tả ở đầu file.

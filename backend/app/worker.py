"""Worker chạy tác vụ nền / Background worker (arq + Redis).

Chạy: arq app.worker.WorkerSettings
Dùng cho việc nặng/lâu (xử lý file, gọi LLM nhiều bước) để API không bị timeout.
API đẩy job vào Redis; worker này tiêu thụ.
"""
from arq.connections import RedisSettings

from app.core.config import settings


async def example_task(ctx: dict, payload: dict) -> dict:
    """Task mẫu. TODO: thay bằng job thật (vd: import_document)."""
    # ... xử lý nặng ở đây ...
    return {"ok": True, "received": payload}


class WorkerSettings:
    """arq đọc class này để biết chạy task gì, kết nối Redis nào."""

    functions = [example_task]
    redis_settings = RedisSettings.from_dsn(settings.REDIS_URL)


# Đẩy job từ API (ví dụ, đặt trong service):
#   from arq import create_pool
#   from arq.connections import RedisSettings
#   pool = await create_pool(RedisSettings.from_dsn(settings.REDIS_URL))
#   await pool.enqueue_job("example_task", {"doc_id": 1})

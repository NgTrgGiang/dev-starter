"""Router mẫu / Example router — health check.

Dùng làm khuôn mẫu cho router thật: router MỎNG, chỉ validate và gọi service.
"""
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict:
    """Kiểm tra service sống. TODO: có thể check thêm DB/Redis."""
    return {"status": "ok"}

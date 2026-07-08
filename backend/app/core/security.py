"""Bảo mật / Security — hash mật khẩu (bcrypt) và JWT (HS256).

Đây là stub tối thiểu, đủ chạy. Mở rộng khi cần (refresh token, scopes, ...).
"""
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from app.core.config import settings


def hash_password(plain: str) -> str:
    return bcrypt.hashpw(plain.encode(), bcrypt.gensalt()).decode()


def verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode(), hashed.encode())


def create_access_token(subject: str, expires_minutes: int | None = None) -> str:
    """Tạo JWT với `sub` = định danh user (vd user id)."""
    exp = datetime.now(timezone.utc) + timedelta(
        minutes=expires_minutes or settings.JWT_EXPIRE_MINUTES
    )
    payload = {"sub": subject, "exp": exp}
    return jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)


def decode_token(token: str) -> dict:
    """Giải mã & xác thực JWT. Ném jwt.PyJWTError nếu sai/hết hạn."""
    return jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])


# TODO: dependency lấy current_user từ header Authorization -> đặt ở app/api/deps.py

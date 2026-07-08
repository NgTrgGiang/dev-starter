"""Gom mọi router con vào một `api_router` để main.py gắn một lần.

Thêm router mới:
    from app.api.routes import users
    api_router.include_router(users.router)
"""
from fastapi import APIRouter

from app.api.routes import health

api_router = APIRouter()
api_router.include_router(health.router)
# TODO: include thêm router khi bạn tạo (users, auth, chat, ...)

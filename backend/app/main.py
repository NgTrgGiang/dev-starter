"""Điểm vào ứng dụng FastAPI / Application entrypoint.

Chạy: uvicorn app.main:app --reload
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router
from app.core.config import settings

app = FastAPI(title=settings.APP_NAME, debug=settings.DEBUG)

# CORS — cho frontend gọi tới. TODO: siết origin khi lên prod.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Gắn toàn bộ router dưới prefix /api
app.include_router(api_router, prefix="/api")


@app.get("/")
def root() -> dict:
    return {"app": settings.APP_NAME, "status": "ok"}

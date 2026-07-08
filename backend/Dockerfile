# Backend image — Python 3.11 slim + uv.
FROM python:3.11-slim

# uv: trình quản lý package nhanh (thay pip). Bỏ nếu bạn thích pip.
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Cài deps trước (tận dụng cache layer khi chỉ code thay đổi)
COPY pyproject.toml ./
RUN uv sync --no-install-project || pip install -e . || true

# Copy code
COPY . .
RUN uv sync || pip install -e . || true

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

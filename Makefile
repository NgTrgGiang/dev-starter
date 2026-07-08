# Makefile — lệnh tắt cho vòng lặp phát triển / dev shortcuts.
# Windows: cài `make` (choco install make) hoặc chạy trực tiếp lệnh bên phải mỗi rule.
.DEFAULT_GOAL := help

help:  ## Liệt kê các lệnh có sẵn
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-14s\033[0m %s\n", $$1, $$2}'

# --- Hạ tầng / Infra ---
up:        ## Dựng toàn bộ stack (db, redis, backend, frontend, worker)
	docker compose up -d
down:      ## Tắt stack
	docker compose down
infra:     ## Chỉ dựng db + redis (để chạy backend/frontend ngoài docker)
	docker compose up -d db redis
logs:      ## Xem log realtime
	docker compose logs -f

# --- Backend ---
dev:       ## Chạy backend dev (hot reload)
	cd backend && uvicorn app.main:app --reload --port 8000
migrate:   ## Áp dụng migration mới nhất
	cd backend && alembic upgrade head
revision:  ## Tạo migration mới:  make revision m="add users table"
	cd backend && alembic revision --autogenerate -m "$(m)"
test:      ## Chạy test backend
	cd backend && pytest -q
lint:      ## Kiểm tra & format (ruff)
	cd backend && ruff check . && ruff format .

# --- Frontend ---
web:       ## Chạy frontend dev
	cd frontend && npm run dev
web-build: ## Build frontend production
	cd frontend && npm run build

.PHONY: help up down infra logs dev migrate revision test lint web web-build

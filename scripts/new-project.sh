#!/usr/bin/env bash
# new-project.sh — nhân bản khung dev-starter thành dự án mới (Git Bash / macOS / Linux).
# Dùng:  ./scripts/new-project.sh my-project [thư-mục-cha]
set -euo pipefail

name="${1:?Thiếu tên dự án. Dùng: ./scripts/new-project.sh my-project}"
dest="${2:-..}"

src="$(cd "$(dirname "$0")/.." && pwd)"   # thư mục dev-starter
target="$dest/$name"

[ -e "$target" ] && { echo "Đã tồn tại: $target"; exit 1; }

cp -r "$src" "$target"
rm -rf "$target/.git" "$target/node_modules" "$target/frontend/node_modules"
cp "$target/.env.example" "$target/.env" 2>/dev/null || true

( cd "$target" && git init -q )

echo "Đã tạo dự án tại: $target"
echo "Việc cần làm tiếp:"
echo "  1. Điền secrets vào .env (JWT_SECRET: openssl rand -hex 32)"
echo "  2. Đổi 'name' trong backend/pyproject.toml và frontend/package.json"
echo "  3. docker compose up -d db redis"

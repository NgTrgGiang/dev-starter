# new-project.ps1 — nhân bản khung dev-starter thành một dự án mới (Windows/PowerShell).
# Dùng:  ./scripts/new-project.ps1 -Name my-project -Dest C:\path\to\parent
param(
  [Parameter(Mandatory = $true)][string]$Name,
  [string]$Dest = ".."
)

$src = Split-Path -Parent $PSScriptRoot          # thư mục dev-starter
$target = Join-Path $Dest $Name

if (Test-Path $target) { Write-Error "Đã tồn tại: $target"; exit 1 }

# Copy, bỏ các thứ không cần
Copy-Item $src $target -Recurse
Remove-Item (Join-Path $target ".git") -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item (Join-Path $target "node_modules") -Recurse -Force -ErrorAction SilentlyContinue

# Tạo .env từ mẫu
Copy-Item (Join-Path $target ".env.example") (Join-Path $target ".env") -ErrorAction SilentlyContinue

Push-Location $target
git init | Out-Null
Pop-Location

Write-Host "Đã tạo dự án tại: $target"
Write-Host "Việc cần làm tiếp:"
Write-Host "  1. Điền secrets vào .env (sinh JWT_SECRET)"
Write-Host "  2. Đổi 'name' trong backend/pyproject.toml và frontend/package.json"
Write-Host "  3. docker compose up -d db redis"

# pages/ — màn hình theo route

Mỗi trang một file (vd `LoginPage.tsx`, `DashboardPage.tsx`). Trang lắp ghép các
`components/` và gọi dữ liệu qua `lib/api.ts`.

Khi cần điều hướng nhiều trang, cài `react-router-dom` và khai báo route trong `App.tsx`.

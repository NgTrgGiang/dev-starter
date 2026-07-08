# Frontend

React + Vite + TypeScript + Tailwind.

## Chạy / Run
```bash
npm install
npm run dev      # http://localhost:5173
```

## Cây thư mục / Tree
```
src/
├── main.tsx         # điểm vào, mount React vào #root
├── App.tsx          # component gốc
├── index.css        # Tailwind directives
├── lib/
│   └── api.ts       # NƠI DUY NHẤT gọi backend (base URL, token, xử lý lỗi)
├── components/      # UI tái sử dụng (Button, Card, ...)
└── pages/           # màn hình theo route
```

## Quy ước
- Mọi gọi API đi qua `src/lib/api.ts`, không `fetch` rải rác trong component.
- Base URL đọc từ `VITE_API_BASE_URL` (khi dev, Vite proxy `/api` sang backend — xem `vite.config.ts`).
- Alias `@/` trỏ tới `src/` (vd `import { api } from "@/lib/api"`).

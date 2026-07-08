/// <reference types="vite/client" />

// Khai báo kiểu cho biến môi trường VITE_* để TypeScript hiểu import.meta.env.
interface ImportMetaEnv {
  readonly VITE_API_BASE_URL: string;
}
interface ImportMeta {
  readonly env: ImportMetaEnv;
}

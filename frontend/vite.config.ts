import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Cấu hình Vite. Proxy /api sang backend để tránh CORS khi dev.
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      "/api": {
        target: process.env.VITE_API_BASE_URL || "http://localhost:8000",
        changeOrigin: true,
      },
    },
  },
});

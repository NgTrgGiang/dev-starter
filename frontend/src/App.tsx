import { useEffect, useState } from "react";
import { api } from "@/lib/api";

// Component gốc mẫu: gọi /api/health để kiểm tra kết nối backend.
// TODO: thay bằng router + các trang thật (src/pages/).
export default function App() {
  const [status, setStatus] = useState("đang kiểm tra...");

  useEffect(() => {
    api<{ status: string }>("/api/health")
      .then((d) => setStatus(d.status))
      .catch(() => setStatus("không kết nối được backend"));
  }, []);

  return (
    <main className="min-h-screen flex items-center justify-center bg-slate-50">
      <div className="text-center">
        <h1 className="text-3xl font-bold text-slate-800">dev-starter</h1>
        <p className="mt-2 text-slate-500">
          Backend: <span className="font-mono">{status}</span>
        </p>
      </div>
    </main>
  );
}

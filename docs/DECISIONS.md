# Nhật ký quyết định kiến trúc / Architecture Decision Records (ADR)

> Ghi lại **những quyết định quan trọng** và **lý do**, để sau này (hoặc người khác)
> hiểu "vì sao làm thế này". Mỗi quyết định một mục. Không xóa mục cũ — nếu đổi ý,
> thêm mục mới với trạng thái "Thay thế ADR-xxx".

Mẫu / Template:

---

## ADR-000 — Chọn khung dev-starter làm nền

- **Ngày**: 2026-07-09
- **Trạng thái**: Đã chấp nhận (Accepted)
- **Bối cảnh**: Cần một khung chung để khởi động nhanh các app AI full-stack, tránh
  dựng lại hạ tầng mỗi lần.
- **Quyết định**: Dùng FastAPI + Postgres/pgvector + React/Vite + Docker làm stack mặc định.
- **Hệ quả**: Thống nhất cấu trúc giữa các project; chi phí học một lần, dùng nhiều lần.

---

## ADR-001 — <tiêu đề quyết định>

- **Ngày**: YYYY-MM-DD
- **Trạng thái**: Đề xuất | Đã chấp nhận | Đã thay thế bởi ADR-xxx
- **Bối cảnh**: <vấn đề đang gặp, ràng buộc>
- **Quyết định**: <chọn phương án gì>
- **Phương án khác đã cân nhắc**: <A, B — vì sao loại>
- **Hệ quả**: <đánh đổi, ảnh hưởng về sau>

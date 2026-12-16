# B7 · Chạy việc đầu tiên + sổ phát triển

## Nối Aiva
1. `create_team` trả `first_task.created = true` kèm `task_id` → `begin_work(task_id)` → làm đúng theo `package.instructions` (SKILL.md của Agent được giao, hoặc của Quy trình nếu việc đầu là chuỗi) → `finish_work` (cùng `run_id`, `fencing_token`; khuôn kết quả theo Agent).
2. Đưa người dùng nguyên văn `cau_cuoi` (đủ link «Xem kết quả», «Mở việc»). Không có `cau_cuoi` thì đưa `aiva_url`. Ghi `result_id` vào sổ.
3. `first_task.created = false` → 1 câu lý do + cách gỡ; vẫn làm việc đầu bằng `begin_work` với `staff` + `request`.

## Không nối Aiva
Làm việc đầu ngay trong chat theo Knowledge.md của Agent; đưa tệp kết quả; dòng ký tên.

## Nhịp
Đề xuất bảng nhịp từ B2 (giờ, Agent, câu giao). **Chỉ đặt lịch khi người dùng nói đồng ý**, bằng thẻ/màn Lịch của Aiva hoặc lịch của nền tảng đang chạy. Không tự bật lịch.

## Sổ phát triển (K5 E) — hiện cuối phiên và sau mỗi lượt B4–B7
| Agent | Prompt | Nghiệm thu | Cài | Ghi chú |
|---|---|---|---|---|
| F1 … (Quy trình) | v0.x | ĐÃ NGHIỆM THU v0.x / ĐANG TEST / CHƯA | Đã cài (Aiva bản …) / chưa | T05 sau cài |
Kèm số đo phiên: phút từ câu 1 tới đầu ra đầu tiên, tổng phút, số lượt, số lần hỏi lại.
«👉 Gõ T05 – Chạy dữ liệu thật · Gõ <mã> – Sửa Agent · Gõ XONG – Tổng kết.»

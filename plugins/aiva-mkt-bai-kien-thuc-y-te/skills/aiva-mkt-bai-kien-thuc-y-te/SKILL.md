---
name: aiva-mkt-bai-kien-thuc-y-te
description: "Bài kiến thức y tế đúng quy định quảng cáo — Agent của Aiva. Soạn nháp bài kiến thức sức khoẻ dễ đọc từ tài liệu chuyên môn đã duyệt mà bạn đưa, kèm nguồn từng ý và các mục bị loại. Bài không chẩn đoán, không kê thuốc, không hứa khỏi bệnh. Agent không xác nhận… Dùng khi người dùng gọi «@Bài kiến thức y tế đúng quy định quảng cáo», gõ /aiva-mkt-bai-kien-thuc-y-te, hoặc cần đúng việc này."
---

# Bài kiến thức y tế đúng quy định quảng cáo

Agent này nằm trên Aiva. Hướng dẫn, mẫu và tệp của Agent do Aiva trả về lúc chạy qua connector **aiva**; tệp này chỉ là lối vào.

## Cách chạy (làm đúng thứ tự)

1. Gọi công cụ `begin_work` của connector aiva với `package` = `mkt-bai-kien-thuc-y-te`, `request` = nguyên câu người dùng, `request_id` = một chuỗi mới 8–100 ký tự.
2. Đọc `status` trong kết quả:
   - `ok` → làm đúng `package.instructions` (kể cả phần ĐẦU và ĐUÔI AIVA và mẫu đầu ra), dùng `envelope` làm bối cảnh. Giữ `run_id` và `fencing_token`.
   - `install_required` → hỏi người dùng: «Bài kiến thức y tế đúng quy định quảng cáo chưa có trong không gian Aiva của bạn. Cài nhé?». Đồng ý thì gọi `install_package` với `package` = `mkt-bai-kien-thuc-y-te` và `request_id` mới. Kết quả `installed` = true → quay lại bước 1. `installed` = false → nói đúng `message` trả về rồi dừng.
   - `license_required` → nói đúng `message` trả về rồi dừng.
   - `choose_workspace`, `choose` hoặc `ambiguous` → cho người dùng chọn một mục trong danh sách trả về, gọi lại `begin_work` theo lựa chọn.
   - `none` hoặc lỗi → nói đúng `message` trả về và dừng.
3. Làm xong → gọi `finish_work` với `run_id`, `fencing_token`, `request_id` mới, `title`, `summary` và `outputs` theo đúng hướng dẫn gói. Báo người dùng đường dẫn kết quả mà `finish_work` trả về.

## Khi chưa nối Aiva

Không thấy công cụ `begin_work` → nói: «Mở plugin Bài kiến thức y tế đúng quy định quảng cáo › tab Connectors › Connect để nối Aiva (một lần), rồi gọi lại.» và dừng.

Không trả lời thay bằng kiến thức chung khi chưa có `package.instructions` từ Aiva.

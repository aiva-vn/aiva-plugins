---
name: aiva-fin-tinh-gia-ban
description: "Tính giá bán có kiểm chi phí và biên lợi nhuận — Agent của Aiva. Tính giá bán đề xuất từ chi phí, phí theo doanh thu và mục tiêu lãi có nguồn; chặn khi thiếu khoản hoặc nhầm cách tính lãi. Dùng khi người dùng gọi «@Tính giá bán có kiểm chi phí và biên lợi nhuận», gõ /aiva-fin-tinh-gia-ban, hoặc cần đúng việc này."
---

# Tính giá bán có kiểm chi phí và biên lợi nhuận

Agent này nằm trên Aiva. Hướng dẫn, mẫu và tệp của Agent do Aiva trả về lúc chạy qua connector **aiva**; tệp này chỉ là lối vào.

## Cách chạy (làm đúng thứ tự)

1. Gọi công cụ `begin_work` của connector aiva với `package` = `fin-tinh-gia-ban`, `request` = nguyên câu người dùng, `request_id` = một chuỗi mới 8–100 ký tự.
2. Đọc `status` trong kết quả:
   - `ok` → làm đúng `package.instructions` (kể cả phần ĐẦU và ĐUÔI AIVA và mẫu đầu ra), dùng `envelope` làm bối cảnh. Giữ `run_id` và `fencing_token`.
   - `install_required` → hỏi người dùng: «Tính giá bán có kiểm chi phí và biên lợi nhuận chưa có trong không gian Aiva của bạn. Cài nhé?». Đồng ý thì gọi `install_package` với `package` = `fin-tinh-gia-ban` và `request_id` mới. Kết quả `installed` = true → quay lại bước 1. `installed` = false → nói đúng `message` trả về rồi dừng.
   - `license_required` → nói đúng `message` trả về rồi dừng.
   - `choose_workspace`, `choose` hoặc `ambiguous` → cho người dùng chọn một mục trong danh sách trả về, gọi lại `begin_work` theo lựa chọn.
   - `none` hoặc lỗi → nói đúng `message` trả về và dừng.
3. Làm xong → gọi `finish_work` với `run_id`, `fencing_token`, `request_id` mới, `title`, `summary` và `outputs` theo đúng hướng dẫn gói. Báo người dùng đường dẫn kết quả mà `finish_work` trả về.

## Khi chưa nối Aiva

Không thấy công cụ `begin_work` → nói: «Mở plugin Tính giá bán có kiểm chi phí và biên lợi nhuận › tab Connectors › Connect để nối Aiva (một lần), rồi gọi lại.» và dừng.

Không trả lời thay bằng kiến thức chung khi chưa có `package.instructions` từ Aiva.

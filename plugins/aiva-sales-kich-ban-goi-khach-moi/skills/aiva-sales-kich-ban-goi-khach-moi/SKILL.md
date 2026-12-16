---
name: aiva-sales-kich-ban-goi-khach-moi
description: "Kịch bản gọi khách mới — Agent của Aiva. Soạn kịch bản gọi khách tiềm năng có quyền liên hệ, câu hỏi nhu cầu và ba nhánh xử lý; chặn gọi khi nguồn không hợp lệ. Dùng khi người dùng gọi «@Kịch bản gọi khách mới», gõ /aiva-sales-kich-ban-goi-khach-moi, hoặc cần đúng việc này."
---

# Kịch bản gọi khách mới

Agent này nằm trên Aiva. Hướng dẫn, mẫu và tệp của Agent do Aiva trả về lúc chạy qua connector **aiva**; tệp này chỉ là lối vào.

## Cách chạy (làm đúng thứ tự)

1. Gọi công cụ `begin_work` của connector aiva với `package` = `sales-kich-ban-goi-khach-moi`, `request` = nguyên câu người dùng, `request_id` = một chuỗi mới 8–100 ký tự.
2. Đọc `status` trong kết quả:
   - `ok` → làm đúng `package.instructions` (kể cả phần ĐẦU và ĐUÔI AIVA và mẫu đầu ra), dùng `envelope` làm bối cảnh. Giữ `run_id` và `fencing_token`.
   - `install_required` → hỏi người dùng: «Kịch bản gọi khách mới chưa có trong không gian Aiva của bạn. Cài nhé?». Đồng ý thì gọi `install_package` với `package` = `sales-kich-ban-goi-khach-moi` và `request_id` mới. Kết quả `need_confirm` (Agent trả phí) → nói đúng `price_label`, chỉ gọi lại với `confirm_paid` = true và `request_id` mới khi người dùng đồng ý trả. Cài xong → quay lại bước 1.
   - `license_required` → đưa người dùng link `https://aiva.vn` + `redeem_url` để nhập mã, rồi dừng.
   - `choose_workspace`, `choose` hoặc `ambiguous` → cho người dùng chọn một mục trong danh sách trả về, gọi lại `begin_work` theo lựa chọn.
   - `none` hoặc lỗi → nói đúng `message` trả về và dừng.
3. Làm xong → gọi `finish_work` với `run_id`, `fencing_token`, `request_id` mới, `title`, `summary` và `outputs` theo đúng hướng dẫn gói. Báo người dùng đường dẫn kết quả mà `finish_work` trả về.

## Khi chưa nối Aiva

Không thấy công cụ `begin_work` → nói: «Mở plugin Kịch bản gọi khách mới › tab Connectors › Connect để nối Aiva (một lần), rồi gọi lại.» và dừng.

Không trả lời thay bằng kiến thức chung khi chưa có `package.instructions` từ Aiva.

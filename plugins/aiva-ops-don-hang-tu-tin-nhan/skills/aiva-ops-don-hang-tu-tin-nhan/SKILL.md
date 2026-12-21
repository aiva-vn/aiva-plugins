---
name: aiva-ops-don-hang-tu-tin-nhan
description: "Lên đơn hàng từ tin nhắn và ảnh phiếu — Agent của Aiva. Từ tin Zalo và ảnh phiếu, ra phiếu xác nhận gửi khách, phiếu xuất kho và bảng nhập phần mềm; khách sửa đơn thì theo tin sau, chữ không rõ thì hỏi lại, không đoán. Dùng khi người dùng gọi «@Lên đơn hàng từ tin nhắn và ảnh phiếu», gõ /aiva-ops-don-hang-tu-tin-nhan, hoặc cần đúng việc này."
---

# Lên đơn hàng từ tin nhắn và ảnh phiếu

Agent này nằm trên Aiva. Hướng dẫn, mẫu và tệp của Agent do Aiva trả về lúc chạy qua connector **aiva**; tệp này chỉ là lối vào.

## Cách chạy (làm đúng thứ tự)

1. Gọi công cụ `begin_work` của connector aiva với `package` = `ops-don-hang-tu-tin-nhan`, `request` = nguyên câu người dùng, `request_id` = một chuỗi mới 8–100 ký tự.
2. Đọc `status` trong kết quả:
   - `ok` → làm đúng `package.instructions` (kể cả phần ĐẦU và ĐUÔI AIVA và mẫu đầu ra), dùng `envelope` làm bối cảnh. Giữ `run_id` và `fencing_token`.
   - `install_required` → hỏi người dùng: «Lên đơn hàng từ tin nhắn và ảnh phiếu chưa có trong không gian Aiva của bạn. Cài nhé?». Đồng ý thì gọi `install_package` với `package` = `ops-don-hang-tu-tin-nhan` và `request_id` mới. Kết quả `installed` = true → quay lại bước 1. `installed` = false → nói đúng `message` trả về rồi dừng.
   - `license_required` → nói đúng `message` trả về rồi dừng.
   - `choose_workspace`, `choose` hoặc `ambiguous` → cho người dùng chọn một mục trong danh sách trả về, gọi lại `begin_work` theo lựa chọn.
   - `none` hoặc lỗi → nói đúng `message` trả về và dừng.
3. Làm xong → gọi `finish_work` với `run_id`, `fencing_token`, `request_id` mới, `title`, `summary` và `outputs` theo đúng hướng dẫn gói. Báo người dùng đường dẫn kết quả mà `finish_work` trả về.

## Khi chưa nối Aiva

Không thấy công cụ `begin_work` → nói: «Mở plugin Lên đơn hàng từ tin nhắn và ảnh phiếu › tab Connectors › Connect để nối Aiva (một lần), rồi gọi lại.» và dừng.

Không trả lời thay bằng kiến thức chung khi chưa có `package.instructions` từ Aiva.

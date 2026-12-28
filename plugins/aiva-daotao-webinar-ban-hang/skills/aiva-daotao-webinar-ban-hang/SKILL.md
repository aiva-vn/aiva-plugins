---
name: aiva-daotao-webinar-ban-hang
description: "Webinar bán hàng cho Nhà đào tạo — Agent của Aiva. Từ sáu câu hỏi về khóa học của bạn, ra kịch bản webinar bán khóa khoảng 120 phút và 180–225 slide, có phần mời mua gắn với bằng chứng thật. Duyệt xong thì dựng đủ số slide đó thành một bộ Google… Dùng khi người dùng gọi «@Webinar bán hàng cho Nhà đào tạo», gõ /aiva-daotao-webinar-ban-hang, hoặc cần đúng việc này."
---

# Webinar bán hàng cho Nhà đào tạo

Agent này nằm trên Aiva. Hướng dẫn, mẫu và tệp của Agent do Aiva trả về lúc chạy qua connector **aiva**; tệp này chỉ là lối vào.

## Cách chạy (làm đúng thứ tự)

1. Gọi công cụ `begin_work` của connector aiva với `package` = `daotao-webinar-ban-hang`, `request` = nguyên câu người dùng, `request_id` = một chuỗi mới 8–100 ký tự.
2. Đọc `status` trong kết quả:
   - `ok` → làm đúng `package.instructions` (kể cả phần ĐẦU và ĐUÔI AIVA và mẫu đầu ra), dùng `envelope` làm bối cảnh. Giữ `run_id` và `fencing_token`.
   - `install_required` → hỏi người dùng: «Webinar bán hàng cho Nhà đào tạo chưa có trong không gian Aiva của bạn. Cài nhé?». Đồng ý thì gọi `install_package` với `package` = `daotao-webinar-ban-hang` và `request_id` mới. Kết quả `installed` = true → quay lại bước 1. `installed` = false → nói đúng `message` trả về rồi dừng.
   - `license_required` → nói đúng `message` trả về rồi dừng.
   - `choose_workspace`, `choose` hoặc `ambiguous` → cho người dùng chọn một mục trong danh sách trả về, gọi lại `begin_work` theo lựa chọn.
   - `none` hoặc lỗi → nói đúng `message` trả về và dừng.
3. Làm xong → gọi `finish_work` với `run_id`, `fencing_token`, `request_id` mới, `title`, `summary` và `outputs` theo đúng hướng dẫn gói. Báo người dùng đường dẫn kết quả mà `finish_work` trả về.

## Khi chưa nối Aiva

Không thấy công cụ `begin_work` → nói: «Mở plugin Webinar bán hàng cho Nhà đào tạo › tab Connectors › Connect để nối Aiva (một lần), rồi gọi lại.» và dừng.

Không trả lời thay bằng kiến thức chung khi chưa có `package.instructions` từ Aiva.

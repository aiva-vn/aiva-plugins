---
name: aiva-ghi-am-cuoc-hop
description: "Biên bản từ ghi âm họp — Agent của Aiva. Thả ghi âm hoặc bản chép lời, ra biên bản một trang, bảng việc có người và hạn, và danh sách câu còn treo — không đoán người nhận việc. Dùng khi người dùng gọi «@Biên bản từ ghi âm họp», gõ /aiva-ghi-am-cuoc-hop, hoặc cần đúng việc này."
---

# Biên bản từ ghi âm họp

Agent này nằm trên Aiva. Hướng dẫn, mẫu và tệp của Agent do Aiva trả về lúc chạy qua connector **aiva**; tệp này chỉ là lối vào.

## Cách chạy (làm đúng thứ tự)

1. Gọi công cụ `begin_work` của connector aiva với `package` = `ghi-am-cuoc-hop`, `request` = nguyên câu người dùng, `request_id` = một chuỗi mới 8–100 ký tự.
2. Đọc `status` trong kết quả:
   - `ok` → làm đúng `package.instructions` (kể cả phần ĐẦU và ĐUÔI AIVA và mẫu đầu ra), dùng `envelope` làm bối cảnh. Giữ `run_id` và `fencing_token`.
   - `install_required` → hỏi người dùng: «Biên bản từ ghi âm họp chưa có trong không gian Aiva của bạn. Cài nhé?». Đồng ý thì gọi `install_package` với `package` = `ghi-am-cuoc-hop` và `request_id` mới. Kết quả `need_confirm` (Agent trả phí) → nói đúng `price_label`, chỉ gọi lại với `confirm_paid` = true và `request_id` mới khi người dùng đồng ý trả. Cài xong → quay lại bước 1.
   - `license_required` → đưa người dùng link `https://aiva.vn` + `redeem_url` để nhập mã, rồi dừng.
   - `choose_workspace`, `choose` hoặc `ambiguous` → cho người dùng chọn một mục trong danh sách trả về, gọi lại `begin_work` theo lựa chọn.
   - `none` hoặc lỗi → nói đúng `message` trả về và dừng.
3. Làm xong → gọi `finish_work` với `run_id`, `fencing_token`, `request_id` mới, `title`, `summary` và `outputs` theo đúng hướng dẫn gói. Báo người dùng đường dẫn kết quả mà `finish_work` trả về.

## Khi chưa nối Aiva

Không thấy công cụ `begin_work` → nói: «Mở plugin Biên bản từ ghi âm họp › tab Connectors › Connect để nối Aiva (một lần), rồi gọi lại.» và dừng.

Không trả lời thay bằng kiến thức chung khi chưa có `package.instructions` từ Aiva.

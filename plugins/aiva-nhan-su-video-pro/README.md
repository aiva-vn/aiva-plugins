# Agent Video

Xưởng video ngắn: chiến dịch → lịch video trong Lịch nội dung trên Aiva (dùng chung với Agent Content) → 8 khuôn kịch bản → phiếu quay một buổi cho cả tuần → cắt livestream → ảnh bìa → lệnh dựng Googl

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Agent Video**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-nhan-su-video-pro --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Agent Video» hoặc gõ `/aiva-nhan-su-video-pro` kèm việc bạn cần.

Lần đầu dùng, nếu Agent chưa có trong không gian Aiva của bạn, Claude sẽ hỏi cài; Agent trả phí luôn hỏi lại trước khi trừ tiền.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/nhan-su-video-pro

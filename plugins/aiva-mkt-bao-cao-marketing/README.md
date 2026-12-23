# Báo cáo marketing theo kênh

Từ số chi quảng cáo, tin nhắn và khách chốt của từng kênh, ra chi phí mỗi tin, mỗi khách có phép chia, kênh nên tăng hoặc giảm theo ngưỡng và số hai nơi ghi lệch; thiếu số thì để trống, không ước.

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

Đã nối Aiva rồi thì chỉ cần gọi «@Báo cáo marketing theo kênh» kèm việc bạn cần, không cần cài. Chưa nối thì làm một lần theo các bước dưới.

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Báo cáo marketing theo kênh**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-mkt-bao-cao-marketing --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Báo cáo marketing theo kênh» hoặc gõ `/aiva-mkt-bao-cao-marketing` kèm việc bạn cần.

Agent chưa có trong không gian Aiva của bạn thì Claude hỏi cài; không cài được thì Claude nói rõ lý do và dừng.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/mkt-bao-cao-marketing

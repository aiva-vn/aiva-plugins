# Bài kiến thức y tế đúng quy định quảng cáo

Soạn nháp bài kiến thức sức khoẻ dễ đọc từ tài liệu chuyên môn đã duyệt mà bạn đưa, kèm nguồn từng ý và các mục bị loại. Bài không chẩn đoán, không kê thuốc, không hứa khỏi bệnh. Agent không xác nhận…

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

Đã nối Aiva rồi thì chỉ cần gọi «@Bài kiến thức y tế đúng quy định quảng cáo» kèm việc bạn cần, không cần cài. Chưa nối thì làm một lần theo các bước dưới.

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Bài kiến thức y tế đúng quy định quảng cáo**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-mkt-bai-kien-thuc-y-te --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Bài kiến thức y tế đúng quy định quảng cáo» hoặc gõ `/aiva-mkt-bai-kien-thuc-y-te` kèm việc bạn cần.

Agent chưa có trong không gian Aiva của bạn thì Claude hỏi cài; không cài được thì Claude nói rõ lý do và dừng.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/compliant-health-article

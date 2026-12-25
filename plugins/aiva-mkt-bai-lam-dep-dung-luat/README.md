# Bài làm đẹp đúng luật quảng cáo

Soạn nháp bài giới thiệu dịch vụ làm đẹp từ phiếu dịch vụ và ảnh bạn được phép dùng. Agent kiểm căn cứ từng câu, loại ảnh trước–sau, câu so sánh và câu hứa hiệu quả, kèm lý do. Agent không xác nhận…

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

Đã nối Aiva rồi thì chỉ cần gọi «@Bài làm đẹp đúng luật quảng cáo» kèm việc bạn cần, không cần cài. Chưa nối thì làm một lần theo các bước dưới.

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Bài làm đẹp đúng luật quảng cáo**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-mkt-bai-lam-dep-dung-luat --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Bài làm đẹp đúng luật quảng cáo» hoặc gõ `/aiva-mkt-bai-lam-dep-dung-luat` kèm việc bạn cần.

Agent chưa có trong không gian Aiva của bạn thì Claude hỏi cài; không cài được thì Claude nói rõ lý do và dừng.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/mkt-bai-lam-dep-dung-luat

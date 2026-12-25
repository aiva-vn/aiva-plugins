# Đọc hồ sơ, yêu cầu ra danh sách việc

Từ hồ sơ mời thầu hoặc yêu cầu kỹ thuật, ra bảng yêu cầu có số trang và mục nguồn, bên mình đáp ứng hay chưa kèm phép so, các mốc hạn, mỗi yêu cầu một việc phải làm và câu hỏi làm rõ gửi bên mời; chỗ…

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

Đã nối Aiva rồi thì chỉ cần gọi «@Đọc hồ sơ, yêu cầu ra danh sách việc» kèm việc bạn cần, không cần cài. Chưa nối thì làm một lần theo các bước dưới.

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Đọc hồ sơ, yêu cầu ra danh sách việc**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-ops-doc-ho-so-yeu-cau --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Đọc hồ sơ, yêu cầu ra danh sách việc» hoặc gõ `/aiva-ops-doc-ho-so-yeu-cau` kèm việc bạn cần.

Agent chưa có trong không gian Aiva của bạn thì Claude hỏi cài; không cài được thì Claude nói rõ lý do và dừng.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/ops-doc-ho-so-yeu-cau

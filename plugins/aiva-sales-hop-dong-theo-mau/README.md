# Soạn hợp đồng, phụ lục theo mẫu

Từ mẫu hợp đồng hoặc phụ lục của công ty, ra bản đã điền đủ ô, tính đúng giá trị, chỉ áp các đổi đã có người đồng ý, kèm bảng chỗ đã đổi, việc người phụ trách phải quyết và chỗ còn thiếu; không tự…

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

Đã nối Aiva rồi thì chỉ cần gọi «@Soạn hợp đồng, phụ lục theo mẫu» kèm việc bạn cần, không cần cài. Chưa nối thì làm một lần theo các bước dưới.

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Soạn hợp đồng, phụ lục theo mẫu**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-sales-hop-dong-theo-mau --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Soạn hợp đồng, phụ lục theo mẫu» hoặc gõ `/aiva-sales-hop-dong-theo-mau` kèm việc bạn cần.

Agent chưa có trong không gian Aiva của bạn thì Claude hỏi cài; không cài được thì Claude nói rõ lý do và dừng.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/sales-hop-dong-theo-mau

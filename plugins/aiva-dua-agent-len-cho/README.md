# Đưa Agent lên Chợ

Trước khi đăng bán một Agent lên Chợ: đọc hướng dẫn, tệp mẫu và kết quả mẫu của Agent, chỉ ra từng chỗ còn tên công ty, người, số điện thoại, email, kho, nhà cung cấp, số liệu riêng và đề xuất ô điền…

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

Đã nối Aiva rồi thì chỉ cần gọi «@Đưa Agent lên Chợ» kèm việc bạn cần, không cần cài. Chưa nối thì làm một lần theo các bước dưới.

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Đưa Agent lên Chợ**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-dua-agent-len-cho --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Đưa Agent lên Chợ» hoặc gõ `/aiva-dua-agent-len-cho` kèm việc bạn cần.

Agent chưa có trong không gian Aiva của bạn thì Claude hỏi cài; không cài được thì Claude nói rõ lý do và dừng.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/dua-agent-len-cho

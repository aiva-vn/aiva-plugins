# Ảnh và banner cho bài đăng

Từ bài viết hoặc ý bài, ra ba đề bài ảnh khác hướng nhau: câu lệnh vẽ chép dùng ngay, chữ trên ảnh, cỡ theo kênh, chỗ đặt logo; không tự thêm giá, ưu đãi, lời khen, chưa vẽ được thì nói rõ là chưa có…

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

Đã nối Aiva rồi thì chỉ cần gọi «@Ảnh và banner cho bài đăng» kèm việc bạn cần, không cần cài. Chưa nối thì làm một lần theo các bước dưới.

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Ảnh và banner cho bài đăng**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-mkt-anh-banner-bai-dang --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Ảnh và banner cho bài đăng» hoặc gõ `/aiva-mkt-anh-banner-bai-dang` kèm việc bạn cần.

Agent chưa có trong không gian Aiva của bạn thì Claude hỏi cài; không cài được thì Claude nói rõ lý do và dừng.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/mkt-anh-banner-bai-dang

# Webinar bán hàng cho Nhà đào tạo

Từ sáu câu hỏi về khóa học của bạn, ra kịch bản webinar bán khóa khoảng 120 phút và 180–225 slide, có phần mời mua gắn với bằng chứng thật. Duyệt xong thì dựng đủ số slide đó thành một bộ Google…

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

Đã nối Aiva rồi thì chỉ cần gọi «@Webinar bán hàng cho Nhà đào tạo» kèm việc bạn cần, không cần cài. Chưa nối thì làm một lần theo các bước dưới.

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Webinar bán hàng cho Nhà đào tạo**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-daotao-webinar-ban-hang --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Webinar bán hàng cho Nhà đào tạo» hoặc gõ `/aiva-daotao-webinar-ban-hang` kèm việc bạn cần.

Agent chưa có trong không gian Aiva của bạn thì Claude hỏi cài; không cài được thì Claude nói rõ lý do và dừng.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/daotao-webinar-ban-hang

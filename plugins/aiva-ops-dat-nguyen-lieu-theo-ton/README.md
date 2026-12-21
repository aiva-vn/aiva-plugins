# Lập đơn đặt nguyên liệu theo tồn kho

Lập đơn đặt nguyên liệu theo tồn kho từ bảng tồn và nhu cầu cho người phụ trách. Dùng khi cần xử lý việc “Lập đơn đặt nguyên liệu theo tồn” và bàn giao bản nháp có căn cứ.

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

Đã nối Aiva rồi thì chỉ cần gọi «@Lập đơn đặt nguyên liệu theo tồn kho» kèm việc bạn cần, không cần cài. Chưa nối thì làm một lần theo các bước dưới.

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Lập đơn đặt nguyên liệu theo tồn kho**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-ops-dat-nguyen-lieu-theo-ton --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Lập đơn đặt nguyên liệu theo tồn kho» hoặc gõ `/aiva-ops-dat-nguyen-lieu-theo-ton` kèm việc bạn cần.

Agent chưa có trong không gian Aiva của bạn thì Claude hỏi cài; không cài được thì Claude nói rõ lý do và dừng.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/ops-dat-nguyen-lieu-theo-ton

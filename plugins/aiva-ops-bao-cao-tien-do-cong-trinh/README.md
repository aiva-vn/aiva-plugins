# Báo cáo tiến độ công trình có ảnh

Báo cáo tiến độ công trình có ảnh từ hồ sơ được duyệt của nghề xay-dung-noi-that. Dùng khi người phụ trách cần báo cáo tiến độ công trình cho khách và kiểm tra nguồn trước khi bàn giao.

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

Đã nối Aiva rồi thì chỉ cần gọi «@Báo cáo tiến độ công trình có ảnh» kèm việc bạn cần, không cần cài. Chưa nối thì làm một lần theo các bước dưới.

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Báo cáo tiến độ công trình có ảnh**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-ops-bao-cao-tien-do-cong-trinh --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Báo cáo tiến độ công trình có ảnh» hoặc gõ `/aiva-ops-bao-cao-tien-do-cong-trinh` kèm việc bạn cần.

Agent chưa có trong không gian Aiva của bạn thì Claude hỏi cài; không cài được thì Claude nói rõ lý do và dừng.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/ops-bao-cao-tien-do-cong-trinh

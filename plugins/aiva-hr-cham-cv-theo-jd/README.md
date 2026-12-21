# Chấm hồ sơ theo mô tả công việc

Đối chiếu hồ sơ với tiêu chí tuyển dụng, chấm theo thang được duyệt, ghi rõ bằng chứng và điểm chưa xác minh.

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

Đã nối Aiva rồi thì chỉ cần gọi «@Chấm hồ sơ theo mô tả công việc» kèm việc bạn cần, không cần cài. Chưa nối thì làm một lần theo các bước dưới.

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Chấm hồ sơ theo mô tả công việc**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-hr-cham-cv-theo-jd --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Chấm hồ sơ theo mô tả công việc» hoặc gõ `/aiva-hr-cham-cv-theo-jd` kèm việc bạn cần.

Agent chưa có trong không gian Aiva của bạn thì Claude hỏi cài; không cài được thì Claude nói rõ lý do và dừng.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/score-cv-against-jd

# Trả lời yêu cầu hỗ trợ kỹ thuật

Soạn tin trả lời khách theo đúng tài liệu hướng dẫn của công ty; lỗi tài liệu không có thì lập phiếu chuyển kỹ sư, không đoán cách sửa.

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Trả lời yêu cầu hỗ trợ kỹ thuật**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-ops-tra-loi-ho-tro-ky-thuat --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Trả lời yêu cầu hỗ trợ kỹ thuật» hoặc gõ `/aiva-ops-tra-loi-ho-tro-ky-thuat` kèm việc bạn cần.

Lần đầu dùng, nếu Agent chưa có trong không gian Aiva của bạn, Claude sẽ hỏi cài; Agent trả phí luôn hỏi lại trước khi trừ tiền.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/ops-tra-loi-ho-tro-ky-thuat

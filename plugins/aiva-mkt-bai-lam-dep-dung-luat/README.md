# Bài làm đẹp đúng luật quảng cáo

Bài làm đẹp đúng luật quảng cáo từ hồ sơ được duyệt của nghề spa-lam-dep. Dùng khi người phụ trách cần bài trước/sau đúng luật quảng cáo làm đẹp và kiểm tra nguồn trước khi bàn giao.

Đây là một Agent của Aiva, đóng gói thành plugin để bạn cài thẳng trong Claude hoặc ChatGPT. Plugin chỉ là lối vào: hướng dẫn, mẫu và tệp của Agent nằm trên Aiva và được gửi về lúc chạy qua connector **aiva**.

## Cách dùng

1. Thêm chợ `aiva-vn/aiva-plugins` (Claude › Plugins › Add marketplace), rồi bấm Add ở plugin **Bài làm đẹp đúng luật quảng cáo**. Trên máy có Claude Code, một lệnh trong terminal là đủ:

   ```
   claude plugin install aiva-mkt-bai-lam-dep-dung-luat --marketplace aiva-vn/aiva-plugins
   ```
2. Mở plugin › tab Connectors › Connect để nối tài khoản Aiva của bạn (làm một lần).
3. Trong chat, gọi «@Bài làm đẹp đúng luật quảng cáo» hoặc gõ `/aiva-mkt-bai-lam-dep-dung-luat` kèm việc bạn cần.

Lần đầu dùng, nếu Agent chưa có trong không gian Aiva của bạn, Claude sẽ hỏi cài; Agent trả phí luôn hỏi lại trước khi trừ tiền.

## Dữ liệu đi đâu

Câu bạn nhờ và kết quả được gửi về không gian Aiva của bạn qua connector **aiva**, nằm ở trang Kết quả để bạn xem và duyệt. Xem trang Agent: https://aiva.vn/market/skills/mkt-bai-lam-dep-dung-luat

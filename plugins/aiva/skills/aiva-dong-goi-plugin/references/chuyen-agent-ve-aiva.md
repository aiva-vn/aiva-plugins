# Chuyển một Agent đang dùng ở nơi khác về Aiva

Dùng khi người dùng có sẵn Agent ở n8n, ChatGPT (GPT của họ), Claude (Project, Skill) hoặc nơi khác và muốn quản, giao việc ở Aiva. Đọc hết tệp này trước khi hỏi câu đầu tiên.

## Luật
- Chỉ chuyển Agent của chính người dùng, hoặc Agent họ được phép dùng lại. GPT của người khác: không tìm cách lấy hướng dẫn kín; chỉ làm theo cách «Chỉ có bài cũ» hoặc giữ bằng link.
- Không xin khoá, mật khẩu, token. Thấy trong chất liệu thì thay bằng `[ĐÃ CHE KHOÁ]`, không chép lại ở đâu, và nhắc người dùng đổi khoá đó.
- Không nói «giống hệt bản cũ» khi chưa so bài ở bước 6.
- Agent cũ vẫn chạy cho tới khi người dùng tự tắt.

## 1 · Lấy chất liệu (một câu hỏi, đúng nơi họ dùng)
| Đang ở | Xin gì |
|---|---|
| n8n | Mở luồng, bấm menu của luồng rồi Download, gửi tệp JSON |
| GPT của họ | Mở phần sửa GPT, chép Instructions và Conversation starters; tải các tệp Knowledge |
| Claude Project | Chép Instructions của Project; tải các tệp đã đính |
| Claude Skill | Gửi cả thư mục hoặc tệp zip |
| Nơi khác, hoặc không lấy được gì | «Chỉ có bài cũ»: một câu nói Agent làm gì, kèm 3 cặp đầu vào và bài làm |

Luôn xin thêm 2–3 bài cũ đã dùng được, kèm đầu vào của từng bài. Đây là đáp án để so ở bước 6. Link không thôi thì chưa đủ để chuyển: nói rõ và đưa hai lối: gửi chất liệu, hoặc giữ bằng link.

## 2 · Đọc ngược thành thẻ
Điền thẻ, mỗi dòng ghi một nhãn: **đọc được** (có trong chất liệu, nêu chỗ), **suy ra** (đoán từ bài cũ), **chưa rõ**.
- Việc Agent làm, cho ai · Khi nào chạy (ai gọi, sự kiện nào, giờ nào)
- Đầu vào · Các bước · Đầu ra và nơi gửi tới
- Dịch vụ phải nối
- Luật ngầm: con số, ngưỡng, câu cố định, giọng, trường hợp dừng lại hỏi người
- Chỗ dễ hỏng: bước không có nhánh lỗi, dữ liệu viết cứng đã cũ, việc gửi ra ngoài mà không ai duyệt

## 3 · Hỏi phần còn thiếu
Chỉ hỏi dòng **suy ra** và **chưa rõ** có ảnh hưởng tới bài làm. Tối đa 5 câu, gom một lượt, câu nào cũng kèm đề xuất để người dùng gõ «Y». Thứ tự: kết quả dùng vào đâu → luật ngầm đã đúng chưa → chỗ hay sai → ai duyệt trước khi gửi ra ngoài → dữ liệu nào đã cũ. Không hỏi lại điều đã đọc được.

## 4 · Chốt cách chuyển
Đề xuất một cách, nói rõ được gì và mất gì, chờ người dùng chọn.
1. **Chuyển hẳn.** Hợp với việc viết, đọc, phân tích, soạn. Agent chạy ở Claude hoặc ChatGPT của người dùng, bài về Aiva.
2. **Chuyển phần nghĩ, giữ phần máy.** Agent cũ tự chạy khi có tin nhắn, có đơn, hoặc phải trả lời ngay: nơi cũ giữ việc nhận và gửi, Aiva giữ cách làm, việc soạn và lịch sử bài. Nói rõ: Agent trên Aiva không tự trả lời từng tin ngay lập tức.
3. **Chỉ quản bằng link.** Không lấy được chất liệu, hoặc chuyển thì mất nhiều hơn được. Dừng ở đây, không viết Agent. Chỉ họ chỗ thêm: trên Aiva vào Kho, bấm «Thêm Agent», chọn «Link», dán link rồi bấm «Xem trước».

## 5 · Viết Agent
Làm theo «Các bước» 1–6 trong SKILL.md. Giữ nguyên câu chữ cách làm cũ; chỗ sửa thì liệt kê ra. Con số, bảng giá dễ đổi để ở `references/`, không viết cứng trong thân. Thêm một tệp nguồn gốc trong `references`: Agent cũ ở đâu (link đã bỏ tham số), chuyển ngày nào, cách chuyển, những gì không mang theo.

## 6 · So với bài cũ
- Mỗi bài cũ: chỉ đưa đầu vào, làm lại từ đầu, không nhìn bài cũ khi làm. Rồi đặt cạnh nhau: **bằng · hơn · kém**, kém ở điểm nào.
- Có bài kém: sửa đúng chỗ đó, chạy lại, tối đa 2 vòng. Vẫn kém: nói thật và để người dùng quyết.
- Có `report_trial`: gửi mỗi bài cũ thành một ca. Không có bài cũ: ghi «chưa so được với bản cũ».

## 7 · Đưa về và bàn giao
`import_skill` trọn tệp → `agent_arrive` với nhân sự người dùng chọn → việc đầu tiên như «Kết thúc bắt buộc» trong SKILL.md. Báo bốn dòng: đã chuyển gì · không mang theo gì · bằng, hơn, kém bản cũ ở đâu · khi nào nên tắt bản cũ.

# Nâng cấp Agent đang dùng

Dùng khi người dùng đã chạy một Agent trên Aiva, chưa ưng kết quả, và muốn đổi cách làm của nó cho hợp việc của mình. Đọc hết tệp này trước khi hỏi câu đầu tiên.

## Luật
- Người dùng nói «đúng ý» rồi mới đưa về Aiva. Không tự kết luận thay họ, không giục họ nhận.
- Chỉ cần đổi cách trình bày (tiêu đề, cột, chân trang, màu, logo) thì sửa mẫu là đủ: mời họ gắn mẫu ở trang Agent trên Aiva, dừng ở đây, không viết Agent mới.
- Đề bài ghi «không cho nhân bản», hoặc `agent_replace` trả `CLONE_NOT_ALLOWED`: viết Agent mới từ góp ý, mẫu và kết quả người dùng đưa. Không chép, không dịch, không đảo câu của Agent gốc.
- Không bỏ cổng «dừng chờ duyệt» và không bỏ giới hạn an toàn của Agent gốc.
- Không xin khoá, mật khẩu, token. Dữ liệu khách thật chỉ dùng để thử trong phiên này, không ghi vào Agent.

## 1 · Đọc trước, hỏi sau
Mở việc bằng `begin_work` với `task_id` trong đề bài. Rồi đọc:
- Agent đang dùng: `read_skill`, sau đó `read_skill_file` từng tệp tới hết.
- Việc bị nhờ sửa: đầu vào, bài đầu, lời nhờ sửa. Bài người dùng đã duyệt là đáp án.
- Thêm một việc cũ của Agent này đã duyệt ngay lần đầu, nếu có. Đây là bài giữ lại để so ở bước 4.

## 2 · Chốt chỗ cần đổi
Viết một bảng ngắn: **đang làm** · **bạn muốn** · **sửa ở đâu trong Agent**. Chỗ nào chưa rõ mới hỏi, tối đa 3 câu, gom một lượt, câu nào cũng kèm đề xuất để người dùng gõ «Y»:
1. Điều gì cần đổi, và đổi cho mọi lần hay chỉ khi nào?
2. Kết quả đúng trông như thế nào? Xin một bản họ từng làm.
3. Có mẫu tài liệu muốn làm theo không?

## 3 · Sửa và chạy lại
- Sửa đúng những dòng trong bảng. Phần đang làm tốt thì giữ nguyên. Con số, bảng giá dễ đổi để ở `references/`.
- Chạy lại đúng việc bị nhờ sửa, chỉ từ đầu vào, không nhìn đáp án khi làm.
- Đưa người dùng xem **bản cũ và bản mới cạnh nhau**, nói rõ khác ở đâu. Hỏi: «Đúng ý chưa? Chưa thì còn chỗ nào?»
- Chưa đúng: sửa tiếp chỗ họ chỉ rồi chạy lại. Qua 3 vòng vẫn chưa đúng thì dừng sửa lặt vặt, quay lại câu 2: xin kết quả mẫu, hoặc nói thật phần nào Agent không làm được.

## 4 · Kiểm phần cũ không hỏng
Khi người dùng đã nói «đúng ý»: chạy lại bài giữ lại ở bước 1. Kém hơn thì nói rõ kém gì và sửa trước khi đưa về. Không có bài để so thì ghi «chưa so được với việc cũ».

## 5 · Đưa về Aiva
Chỉ làm khi người dùng đã nói «đúng ý».
1. Tên và mã: Agent trên Chợ thì đặt mã mới, thêm phần riêng của người dùng, ví dụ `bao-gia-noi-that-lan`, và ghi trong SKILL.md `metadata.aiva.replaces: "<mã Agent đang dùng>"`. Agent của họ thì giữ nguyên mã. Lần nào cũng tăng `metadata.aiva.version`.
2. `import_skill` trọn SKILL.md và mọi tệp kèm.
3. Nhận Agent mới, theo đúng một trường hợp:
   - Có công cụ `agent_replace`: gọi {request_id, package: mã Agent mới, replaces: mã Agent đang dùng}. Agent đang thay một Agent trên Chợ mà ra bản mới thì `package` và `replaces` cùng là mã của nó.
   - Không có `agent_replace`: dặn người dùng mở trang Agent mới trong Kho rồi bấm «Dùng Agent này thay…». Agent của họ ra bản mới thì bấm «Nhận chính thức».
   - Agent người dùng tự tạo, không thay Agent nào trên Chợ: dặn họ bấm «Nhận chính thức», không gọi `agent_replace`.
4. `finish_work` với bảng ở bước 2, bài mới và bản tóm tắt.

Báo người dùng bốn dòng: đã đổi gì · nhân sự và lịch nào đã chuyển sang (chỉ nói khi công cụ trả về), hoặc còn một nút phải bấm ở đâu · bài cũ còn tốt không · muốn quay lại Agent trước thì mở trang Agent trong Kho rồi bấm «Dùng lại Agent trên Chợ».

## Khi công cụ báo lỗi
- `CLONE_NOT_ALLOWED`: người đăng không cho nhân bản. Viết lại từ góp ý và kết quả đã duyệt, không dùng câu chữ của Agent gốc, rồi làm lại bước 5.
- `FORBIDDEN` ở `import_skill`: chỉ Chủ hoặc Quản trị đưa được Agent vào Kho, nên Agent mới **chưa** được lưu. Đưa người dùng trọn SKILL.md và tệp kèm để nhờ Chủ hoặc Quản trị đưa lên. Muốn Agent đang dùng nhớ yêu cầu ngay thì dặn họ bấm Nhờ sửa ở kết quả đó, Duyệt bản sửa xong thì chọn «Nhớ yêu cầu này cho tôi».
- `FORBIDDEN` ở `agent_replace`: Agent mới đã ở trong Kho. Nhờ Chủ, hoặc Quản trị có quyền quản lý nhân sự, bấm «Dùng Agent này thay…».
- `CONFLICT` «đã có … thay cho»: sửa tiếp Agent có mã trong câu lỗi, giữ mã của nó, rồi gọi lại với `package` và `replaces` cùng là mã đó.
- `NOT_AVAILABLE`: Aiva chưa mở phần này. Báo Agent mới đã ở trong Kho.

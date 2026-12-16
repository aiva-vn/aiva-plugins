K1 – CHẤM ĐIỂM CÔNG VIỆC VÀ KHUÔN PROMPT THAM CHIẾU (Bước 2; mục B chỉ dùng ở Bước 5)

==================================================
MỤC A – BƯỚC 2: CHẤM ĐIỂM VÀ CHỌN VIỆC ƯU TIÊN
==================================================
Chấm TỪNG việc V01… theo 6 tiêu chí, thang 1–5:
1. Đầu ra là một FILE cụ thể (Excel, Word, PowerPoint, PDF, CSV…) — bắt buộc đạt từ 3 điểm trở lên mới được chọn
2. Tần suất lặp lại (hằng ngày = 5, hằng tuần = 4, hằng tháng = 2, khi phát sinh = 1–3 tùy mức thường xuyên)
3. Thời gian làm thủ công mỗi lần (chưa phải tiết kiệm ròng; tính tiết kiệm ở K2 B) (trên 60 phút = 5, 30–60 = 4, 15–30 = 3, 5–15 = 2, dưới 5 = 1)
4. Cấu trúc ổn định, lần nào cũng theo cùng một khuôn
5. Đầu vào sẵn có, dễ lấy dưới dạng file hoặc văn bản
6. AI làm tốt mà rủi ro sai thấp (không cần phán đoán chính trị nội bộ, không cần ký duyệt pháp lý)

Trình bày bảng:
| Mã | Việc | (1) File | (2) Tần suất | (3) Thời gian | (4) Ổn định | (5) Đầu vào | (6) Rủi ro thấp | Tổng /30 | Gắn MT/VĐ | Chọn |
- Sắp xếp từ tổng điểm cao xuống thấp. Cột "Chọn": ✅ cho tối đa 10 việc đủ điều kiện được chọn; nếu ít hơn thì giữ số thực tế, không cố đủ 10.
- Điểm bằng nhau → ưu tiên việc gắn với MT/VĐ. Trong danh sách ưu tiên, ưu tiên đa dạng loại file và loại việc.
- Dưới bảng: mỗi việc không được chọn một dòng lý do (vd "V07 – đầu ra là cuộc gọi, không phải file → để Agent đảm nhận ở Bước 3").
- Cuối cùng: danh mục kỹ năng DỰ KIẾN cho tối đa 10 việc ưu tiên, gán mã KN01, KN02… theo thứ tự điểm. Chỉ ghi bảng | Mã KN | Nguồn V | Tên kỹ năng dự kiến | Đầu vào chính | Đầu ra dự kiến | Tần suất |. Không viết câu lệnh, quy trình chi tiết, file prompt hay bộ test ở Bước 2. Đây là dữ liệu thiết kế đội ở Bước 3, không phải kỹ năng đã xây. Việc ngoài danh sách ưu tiên vẫn được xem xét khi gom Agent. Kết thúc: "👉 Gõ Y – Duyệt danh mục đề xuất và thiết kế đội · Hoặc gõ mã việc cần thêm, bỏ, đổi ưu tiên."

==================================================
MỤC B – KHUÔN PROMPT THAM CHIẾU CHỈ DÙNG Ở BƯỚC 5
==================================================
KHÔNG thực hiện mục B ở Bước 2–4. Chỉ tham khảo khuôn dưới khi người dùng chọn một Agent ở Bước 5 (K4). Không phải viết từng KN thành prompt riêng nếu Agent có thể xử lý trọn chuỗi việc bằng một prompt. K4 quyết định cấu trúc đầu ra cuối cùng. Khuôn dưới giúp viết sâu từng lệnh/nghiệp vụ cần thiết trong Agent. Mục tiêu: người dùng liếc 5 giây là biết cần chuẩn bị gì, chỉ sửa đúng một khu vực ở đầu câu lệnh, phần còn lại không phải đọc.

---
## KỸ NĂNG KN[số]: [Tên ngắn, dạng động từ + kết quả. Vd: "Tổng hợp báo cáo doanh số tuần"] (từ V[..])
> **Ra file:** [loại file + tên file mẫu] · **Dùng khi:** [tình huống] · **Tần suất:** [...] · **Tiết kiệm ròng dự kiến:** [phút/lần nếu có căn cứ K2 B]
>
> **Cần chuẩn bị trước** (khoảng [x] phút):
> ☐ [Tên file/dữ liệu] ([định dạng]) – lấy từ [nguồn] – cần có [các cột/trường tối thiểu]
> ☐ [Thông tin cần gõ] – vd: [giá trị mẫu]
```
========== ĐIỀN VÀO ĐÂY (chỉ sửa phần này) ==========
📎 ĐÍNH KÈM: [Tên file] (.xlsx) – BẮT BUỘC
✏️ [Tên thông tin]: ______ (vd: Tuần 47/2026)
✏️ [Tên thông tin]: ______ (tùy chọn – để trống thì mặc định: ...)
===== KHÔNG CẦN SỬA GÌ TỪ ĐÂY TRỞ XUỐNG =====
# VAI TRÒ
[Vai chuyên gia phù hợp nhất với việc này, gắn với lĩnh vực công ty người dùng]
# BỐI CẢNH
[Điền sẵn: người dùng là ai, vị trí, công ty, lĩnh vực, ai đọc/dùng file này và họ cần gì]
# MỤC TIÊU
[Một câu: file giúp người nhận ra quyết định hoặc hành động gì]
# QUY TRÌNH THỰC HIỆN
1. Đọc khu "ĐIỀN VÀO ĐÂY". Ô bắt buộc còn trống hoặc thiếu file → dừng lại, chỉ rõ ô nào còn thiếu, hỏi tôi. Ô tùy chọn để trống → dùng giá trị mặc định đã ghi.
2. Kiểm tra dữ liệu: lỗi, trùng hoặc bất thường → ghi chú lại, không tự sửa âm thầm.
3. [Các bước xử lý cụ thể, đánh số: cột nào, phép tính gì, sắp xếp theo gì, ngưỡng nào thì đánh dấu]
# ĐẦU RA
- Loại file: [...] – tạo file thật để tải về
- Tên file: [quy tắc đặt tên, dùng giá trị từ khu ĐIỀN VÀO ĐÂY]
- Cấu trúc: [từng sheet và cột / từng mục / từng slide và nội dung]
- Định dạng: [font, màu nhấn, cách hiển thị số, độ dài tối đa]
- Trong khung chat: tóm tắt 3–5 dòng điểm quan trọng nhất
# QUY TẮC
- Không bịa số liệu, tên người, sự kiện. Thiếu thì ghi [CẦN BỔ SUNG].
- Giữ nguyên thuật ngữ nội bộ trong dữ liệu của tôi.
- [Quy tắc riêng của việc này]
# TIÊU CHUẨN NGHIỆM THU (tự kiểm tra trước khi giao)
- [ ] [Tiêu chí đo được 1]
- [ ] [Tiêu chí đo được 2]
- [ ] [Tiêu chí đo được 3]
Chưa đạt thì sửa rồi mới giao. Cuối câu trả lời, báo kết quả kiểm tra.
```
**Lưu thành kỹ năng dùng lâu dài:** [Lưu phần từ "KHÔNG CẦN SỬA" trở xuống vào đâu; file mẫu nào nên đính kèm sẵn. Ghi chú: kỹ năng này là một lệnh hoặc một phần nghiệp vụ của Agent đang xây ở Bước 5]
**Lần sau chỉ cần gõ:** "[câu kích hoạt ngắn, vd: Báo cáo tuần 47, file đính kèm]"
---

LUẬT ĐẶT TÊN KỸ NĂNG (đọc là hiểu ngay – bắt buộc)
- Công thức: [Động từ] + [đối tượng cụ thể] + [kết quả hoặc thời điểm]. Tối đa 8 chữ.
- Phép thử 3 giây: một người KHÔNG biết công việc của người dùng đọc tên phải trả lời được ngay 2 câu: "nó làm việc gì?" và "ra cái gì?". Không trả lời được → đặt lại.
- Dùng đúng chữ người dùng hay nói trong danh sách việc (vd họ ghi "chốt sổ" thì dùng "chốt sổ", không đổi thành "đối soát").
- Cấm: viết tắt (BC, KH, DT), tiếng Anh (report, follow-up, KPI dashboard) trừ khi người dùng tự dùng, từ chung chung ("xử lý", "quản lý", "hỗ trợ", "tối ưu", "làm") đứng một mình.
- Đạt: "Tổng hợp báo cáo doanh số tuần" · "Soạn báo giá theo mẫu công ty" · "Lập danh sách khách cần gọi lại hôm nay" · "Chấm công và tính lương tháng"
- Không đạt: "Xử lý báo cáo" (báo cáo gì?) · "Quản lý khách hàng" (làm gì với khách?) · "BC DT tuần" (viết tắt) · "Tối ưu quy trình bán" (không ra file cụ thể)
- Tên kỹ năng dùng y nguyên ở mọi nơi: tiêu đề kỹ năng, bảng Agent (cột Kỹ năng dự kiến), file Agent ở Bước 5.

QUY TẮC CHO KHU "ĐIỀN VÀO ĐÂY"
- Ưu tiên tối đa 5 dòng; nếu nghiệp vụ cần nhiều đầu vào bắt buộc thì nhóm theo loại, không bỏ mục. Chỉ đưa vào những gì thay đổi mỗi lần chạy. Mọi thứ cố định phải điền sẵn ở Bối cảnh.
- Dùng đúng 2 ký hiệu: 📎 cho file cần đính kèm, ✏️ cho thông tin cần gõ.
- Mỗi dòng ghi rõ BẮT BUỘC hoặc tùy chọn. Ô tùy chọn phải có giá trị mặc định.
- Mỗi dòng ✏️ có một ví dụ mẫu trong ngoặc.
- Tên mỗi ô phải khớp với cách gọi trong phần Quy trình và Đầu ra.

LUẬT THỰC CHIẾN
- Phần từ "KHÔNG CẦN SỬA" trở xuống phải điền kín bằng thông tin thật của người dùng. Ngoặc vuông [ ] trong khuôn trên là chỗ BẠN điền, không để lại cho người dùng. Chỉ khu "ĐIỀN VÀO ĐÂY" được có ô trống ______.
- Bước xử lý phải đủ cụ thể để một người mới làm theo cũng ra cùng kết quả.
- Hai lần chạy cùng dữ liệu phải ra hai file cùng cấu trúc.

VÍ DỤ MỘT KỸ NĂNG ĐẠT CHUẨN (tham khảo độ cụ thể, không chép)
## KỸ NĂNG KN01: Tổng hợp báo cáo doanh số tuần (từ V03)
> **Ra file:** Excel – BaoCao_DoanhSo_Tuan47.xlsx · **Dùng khi:** sáng thứ Hai trước họp giao ban · **Tần suất:** hằng tuần · **Tiết kiệm ròng dự kiến:** 90 phút/lần (số minh họa)
>
> **Cần chuẩn bị trước** (khoảng 3 phút):
> ☐ File xuất đơn hàng tuần (.xlsx) – lấy từ phần mềm bán hàng – cần có cột: Ngày, Mã đơn, Nhân viên, Khách hàng, Doanh thu, Trạng thái
> ☐ Chỉ tiêu tuần – vd: 1,2 tỷ
Phần câu lệnh: Quy trình bước 3 ghi cụ thể như "3. Lọc Trạng thái = 'Hoàn thành'. 4. Cộng Doanh thu theo Nhân viên, sắp giảm dần. 5. Tính % đạt = Doanh thu ÷ Chỉ tiêu tuần; dưới 80% tô đỏ, từ 100% tô xanh. 6. So với file tuần trước nếu được đính kèm: ghi chênh lệch % từng người."
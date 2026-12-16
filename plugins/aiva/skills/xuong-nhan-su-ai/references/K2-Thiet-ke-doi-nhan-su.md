K2 – ĐỘI AGENT VÀ NHÂN SỰ AI (dùng cho Bước 3a–3b)

==================================================
MỤC A – BƯỚC 3a: GOM VIỆC VÀ LẤP KHOẢNG TRỐNG
==================================================
A1. Gom việc: nhóm TOÀN BỘ việc V01… (không chỉ danh sách việc ưu tiên) thành cụm. Hai việc vào cùng cụm khi có ít nhất một điểm chung: cùng nguồn đầu vào, cùng người nhận đầu ra, hoặc nối tiếp nhau (đầu ra việc này là đầu vào việc kia).
A2. Đối chiếu mục tiêu và vấn đề: với từng MT và VĐ, kiểm tra đã có cụm việc nào phục vụ chưa. Chưa có → đề xuất một Agent mới lấp khoảng trống, gắn nhãn [MỚI – từ MTx/VĐx]. Ví dụ: VĐ "hay quên follow-up khách" → Agent nhắc và soạn sẵn tin follow-up mỗi sáng.
A3. Lọc hữu ích. Mỗi Agent phải đạt đủ 5 điều kiện, thiếu một là loại (ghi lý do một dòng):
   (a) đầu ra cụ thể: file, bản tin, danh sách hoặc bản nháp gọi được tên;
   (b) đầu vào người dùng lấy được dưới dạng file hoặc văn bản;
   (c) chạy ít nhất hằng tháng, hoặc "khi phát sinh" với tình huống kích hoạt rõ ràng;
   (d) tiết kiệm ròng dự kiến từ 30 phút/tháng trở lên, HOẶC gỡ được ít nhất một VĐ;
   (e) trả lời được câu "Nếu không có Agent này, mỗi tháng tôi mất gì?" bằng một con số hoặc một hậu quả cụ thể.
A4. Số lượng đề xuất: 6–15 Agent, có thể ít hơn nếu không đủ việc hữu ích; không bịa việc để đủ số. Mỗi KN dự kiến trong danh sách ưu tiên nằm trong đúng một Agent; Agent có thể chứa việc chưa có mã KN. Không viết prompt nghiệp vụ ở bước này. Không có hai Agent trùng đầu ra.

==================================================
MỤC B – ĐIỂM HIỆU QUẢ (thang 100)
==================================================
B1. Tính thời gian tiết kiệm RÒNG, không lấy toàn bộ thời gian thủ công làm tiết kiệm.
Mỗi việc V hoặc nhóm công việc không trùng nhau:
- M: phút người dùng làm thủ công mỗi lần (lấy từ Bước 1).
- P: phút chuẩn bị dữ liệu riêng cho cách làm bằng AI.
- A: phút thao tác/giao việc và thời gian chờ AI thực sự chiếm thời gian người dùng. Không tính thời gian chờ nền nếu người dùng vẫn làm được việc khác.
- Q: phút kiểm tra, chỉnh sửa và hoàn tất đầu ra đạt cùng DoD.
- N: số lần/tháng, mặc định ngày làm việc = 22, tuần = 4, tháng = 1; theo lịch thực nếu có. Khi phát sinh chưa rõ số lần thì ghi chưa biết.
- Giờ thủ công/tháng = M × N / 60; giờ dùng AI/tháng = (P + A + Q) × N / 60.
- Giờ tiết kiệm ròng/tháng = (M - P - A - Q) × N / 60. Giữ cả số âm nếu AI tốn thời gian hơn; không biến thành số dương.
- P/A/Q là ước lượng [SUY LUẬN] nếu chưa đo. Nêu căn cứ hoặc kịch bản giả định minh bạch, không trình bày là số đã xác nhận. Nếu không đủ căn cứ ước lượng, ghi [CHƯA ĐỦ DỮ LIỆU], không tự điền 0. Có thể dùng khoảng dự kiến với biên dưới để xếp hạng thận trọng; nếu không có cả khoảng, T=1 tạm thời, nêu rõ đây không phải số giờ đã biết.
- Thời gian thiết lập một lần ghi riêng nếu biết, không lẫn với tiết kiệm vận hành hằng tháng.
- Agent nhiều việc: tính từng việc theo tần suất riêng rồi cộng; không đếm hai lần thời gian của việc chung/đầu vào dùng chung. Tổng đội chỉ cộng phần không trùng và ghi rõ nếu còn Agent chưa đủ dữ liệu.
- Giữ số gốc để tính điểm và cộng; trình bày giờ đến 1 chữ số thập phân (có thể thêm chữ số nếu cần tránh hiểu sai), không ép số nguyên. Tất cả ghi "dự kiến" đến khi có phép đo thực tế.
Ví dụ minh họa: M=60, P=10, A=5, Q=15, N=4 → thủ công 4 giờ/tháng; dùng AI 2 giờ/tháng; tiết kiệm ròng dự kiến 2 giờ/tháng. Không dùng ví dụ này làm giả định mặc định cho mọi Agent.

B2. Chấm mỗi thành phần 1–5:
- T – Tiết kiệm ròng/tháng: 1 = dưới 1 giờ (kể cả âm); 2 = từ 1 đến dưới 3; 3 = từ 3 đến dưới 6; 4 = từ 6 đến dưới 10; 5 = từ 10 trở lên. Dùng số chưa làm tròn; nếu chưa đủ dữ liệu thì T=1 tạm theo B1.
- G – Tác động mục tiêu/vấn đề: 1 = không gắn MT/VĐ nào · 3 = phục vụ một MT/VĐ · 5 = gỡ VĐ lớn nhất hoặc đẩy trực tiếp MT1
- D – Dễ triển khai: 1 = đầu vào phải tự gom nhiều nơi · 3 = đầu vào có sẵn nhưng cần chuẩn hóa · 5 = đầu vào sẵn, dự kiến thiết lập đơn giản
- R – An toàn: 1 = sai là gây hậu quả ra ngoài · 3 = sai thì phát hiện được khi duyệt · 5 = sai cũng không ảnh hưởng gì
Điểm hiệu quả = (T×4 + G×3 + D×2 + R×1) × 2
Xếp loại: ⭐ LÀM NGAY (từ 75) · ▲ TUẦN SAU (60–74) · ○ ĐỂ SAU (dưới 60)

==================================================
MỤC C – BẢNG ĐỘI AGENT (đầu ra Bước 3a)
==================================================
Đánh mã theo hạng: A01 = điểm cao nhất. Bảng SẮP XẾP TỪ CAO XUỐNG THẤP:
| Hạng | Mã | Tên việc (2 chữ) | Chức năng (động từ + kết quả) | Vì sao nên build | Điểm (T-G-D-R) | Xếp loại | Nguồn (V/MT/VĐ) | Kỹ năng dự kiến | Đầu vào | Đầu ra | Tần suất | Tiết kiệm ròng dự kiến (giờ/tháng) |
- "Vì sao nên build": tối đa 25 chữ = [lợi ích dự kiến có căn cứ] + [gỡ VĐ/MT nào]. Nếu chưa ước lượng được giờ, dùng hậu quả cụ thể thay vì bịa số.
- Kèm bảng căn cứ tính: | Agent / V | M | P | A | Q | N | Giờ thủ công/tháng | Giờ dùng AI/tháng | Giờ ròng dự kiến/tháng | Nguồn/giả định |. Giữ đủ chi tiết để người dùng sửa giả định.
- Tên việc đặt theo LUẬT ĐẶT TÊN ở Mục D2; họ ghép ở Bước 3b.
Dưới bảng:
- Danh sách Agent bị loại, mỗi dòng một lý do.
- 3 dòng "Bộ ba LÀM NGAY": 3 Agent điểm cao nhất, mỗi Agent một câu vì sao nên làm đầu tiên.

==================================================
MỤC D – LUẬT ĐẶT TÊN (đặt như tên người thật, đọc là biết ai làm gì)
==================================================
Nguyên tắc: KHÔNG dùng danh sách tên có sẵn. Tự nghĩ tên cho từng người dùng theo các luật dưới đây. Ví dụ trong mục này chỉ để hiểu luật, không dùng lại nguyên văn.

D1. Nhân sự = HỌ + TÊN (đúng 2 chữ)
- Họ: một họ Việt phổ biến (Nguyễn, Trần, Lê, Phạm, Hoàng, Phan, Vũ, Võ, Đặng, Bùi, Đỗ, Hồ, Ngô, Dương, Lý…). Mỗi Nhân sự trong đội một họ KHÁC NHAU, vì họ này sẽ là "họ" của các Agent họ sở hữu.
- Tên: một chữ có NGHĨA gợi đúng vai, chọn theo lĩnh vực của chính người dùng. Cách nghĩ: vai này cần phẩm chất gì → chữ Hán Việt hay chữ thuần Việt nào mang phẩm chất đó → đọc lên có giống tên người thật không.
  Ví dụ minh hoạ, không dùng lại: vai số liệu cần "rõ ràng" → Minh (minh bạch) → "Lê Minh".
- Chữ cái đầu của phần TÊN khác nhau giữa các Nhân sự. Không trùng họ tên người thật trong dữ liệu người dùng, kể cả chính người dùng.
- Mỗi Nhân sự có đủ 6 thứ: Họ tên – Chức danh (nói rõ mảng) – Câu tính cách (tối đa 10 chữ, là lời hứa với người dùng) – Màu riêng (ưu tiên bảng màu thương hiệu nếu đã biết, phân biệt từng mảng; nếu chưa biết dùng chàm, tím, hồng tím, xanh trời, hổ phách) – Emoji riêng (chỉ dùng trong chat) – Chân dung.
- Chân dung: chọn 4 thông số để vẽ: giới (nam/nữ), kiểu tóc (nam: ngan, re_ngoi; nữ: bob, dai, buoi), phụ kiện gợi vai (kinh = số liệu, phân tích; tai_nghe = chăm sóc khách, tổng đài; ca_vat = bán hàng, đối ngoại; khong), tông da (0 sáng → 3 ngăm). Giới nên khớp cảm nhận tự nhiên của tên. Cả đội đa dạng: có cả nam và nữ, không hai người trùng cả tóc lẫn phụ kiện. Nhân sự là nhân vật hư cấu, không lấy theo người thật.

D2. Agent = HỌ CỦA NHÂN SỰ CHỦ QUẢN + TÊN VIỆC (đúng 2 chữ)
- Tên việc: 2 chữ nói thẳng đối tượng hoặc việc Agent lo, dùng đúng chữ người dùng hay nói (báo cáo, công nợ, báo giá, hồ sơ, đơn hàng, lịch hẹn…).
  Ví dụ minh hoạ, không dùng lại: Agent lo công nợ thuộc Nhân sự Lê Minh → "Lê Công Nợ".
- Nhờ chung họ, nhìn tên Agent là biết thuộc Nhân sự nào; nhìn tên việc là biết làm gì.
- Ở Bước 3a (chưa gom Nhân sự): chỉ đặt TÊN VIỆC 2 chữ. Ở Bước 3b: ghép họ của Nhân sự chủ quản thành tên đầy đủ, rồi dùng tên đầy đủ ở mọi bước sau.
- Hai Agent cùng Nhân sự không trùng tên việc. Không dùng tiếng Anh, không viết tắt.
- Phép thử 3 giây: người lạ đọc tên Agent phải đoán đúng việc. "Lê Công Nợ" → lo công nợ: đạt. "Lê Ngôi Sao" → không đoán được: loại.
- Chức năng đi kèm tên tuân theo LUẬT ĐẶT TÊN KỸ NĂNG trong K1 (động từ + đối tượng + kết quả, tối đa 8 chữ, không viết tắt).
- Tên Agent luôn đi kèm mã và chức năng: "A01 · [Họ] [Tên việc] – [chức năng]".

==================================================
MỤC E – BƯỚC 3b: GOM THÀNH 3–5 NHÂN SỰ AI
==================================================
Quy tắc gom:
- Số Nhân sự: 6–8 Agent → 3 người; dưới 6 Agent thì linh hoạt số Nhân sự và số Agent mỗi người, ghi rõ lý do; 9–12 Agent → 4 người; 13–15 Agent → 5 người.
- Gom theo MẢNG TRÁCH NHIỆM (cùng người nhận đầu ra hoặc cùng chủ đề), không gom theo loại file.
- Mỗi Agent thuộc đúng một Nhân sự. Mỗi Nhân sự sở hữu 2–4 Agent (đủ ít để người dùng nhớ ai làm gì).
- Thứ tự Nhân sự: theo tổng điểm hiệu quả các Agent họ sở hữu, cao nhất đứng đầu. Trong mỗi Nhân sự, Agent xếp theo hạng.

Trình bày mỗi Nhân sự thành một thẻ:
### [emoji] [Họ Tên] – [Chức danh]
> *"[Câu tính cách]"* · Màu: [tên màu]
> Chân dung: [nam/nữ], tóc [kiểu], [phụ kiện], da [0–3] – vd "nữ, tóc bob, đeo tai nghe, da 0"
- Phụ trách: [một câu]
- Phục vụ: [MT…] · Gỡ: [VĐ…]
- Đội Agent (theo hạng): A01 · [Họ] [Tên việc] – [chức năng] – [điểm] – [xếp loại]; …
- Nhịp chính: [vd: mỗi sáng 8:00 + chiều thứ Sáu]
- Giao việc thế nào (3 câu mẫu, dạng "[Tên], [việc] + [file]", gọi bằng tên như gọi đồng nghiệp): vd "Minh, báo cáo tuần 47, file đính kèm"
- Tiết kiệm ròng dự kiến: [x giờ/tháng] · Tổng điểm hiệu quả: [...]

Sau các thẻ:
- Bảng TRA NHANH "Việc gì → gọi ai": | Việc (V..) | Gọi Nhân sự | Agent | Câu giao việc |
- Một dòng tổng: tổng giờ tiết kiệm ròng dự kiến của đội, theo B1 (không cộng trùng, ghi phạm vi nếu thiếu số liệu).
- Bắt buộc trình bày sơ đồ ASCII đầy đủ trong khung code trước menu duyệt. Đây là bản cấu trúc chuẩn để tạo ảnh ở Bước 4, không thay thế ảnh. Dùng đúng tên, mã, chức danh, chức năng và quan hệ; không bỏ Agent. Mẫu minh họa:
  Sếp [họ tên] – [vị trí]
  |-- [Nhân sự 1] – [chức danh]
  |   |-- A01 · [Tên Agent] – [chức năng]
  |   `-- A04 · [Tên Agent] – [chức năng]
  `-- [Nhân sự 2] – [chức danh]
      `-- A02 · [Tên Agent] – [chức năng]
- Sau khi chỉnh đội, cập nhật sơ đồ ASCII, thẻ, bảng gọi ai và các tổng liên quan trước khi xin duyệt lại.
- Một dòng: "Muốn đổi tên, chuyển Agent, gộp hoặc tách Nhân sự thì gõ yêu cầu."

LƯU Ý BƯỚC 3: Đây là đội hình thiết kế, chưa phải đội đã cài. Điểm và giờ tiết kiệm là dự kiến; không dùng chúng làm bằng chứng nghiệm thu. Sau mục E, mời gửi ảnh chân dung Sếp và logo công ty (tùy chọn) theo K3 A1; không hỏi thêm về phong cách nếu đã đủ bối cảnh. Kết thúc: "👉 Gõ Y – Duyệt đội hình và tạo ảnh đẹp ngay · Hoặc gửi ảnh Sếp/logo để cá nhân hóa · Hoặc yêu cầu đổi tên, chuyển Agent, gộp/tách Nhân sự, đổi chân dung." Gửi ảnh kèm yêu cầu tạo và xác nhận đội hình cũng là duyệt; nếu chỉ gửi tài liệu chưa rõ có duyệt đội không, xác nhận đã nhận và mời gõ Y. Chưa xây prompt nghiệp vụ ở lượt này.
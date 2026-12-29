# Plugin Aiva 1.4.0

<!-- cho-aiva:bat-dau -->
## Dùng nhanh nhất

1. Nối Aiva một lần: dán câu `cài cho tôi plugin này https://aiva.vn/api/public/bridge nhé` vào Claude hoặc ChatGPT.
2. Gọi tên Agent bạn cần, ví dụ «@<tên Agent> viết giúp tôi …». Đã nối Aiva thì không cần cài riêng từng Agent.
3. Kết quả về trang Kết quả trong Aiva để bạn xem và duyệt.

Chưa biết chọn Agent nào? Hỏi: «Aiva ơi, tôi cần <việc>. Nên dùng Agent nào?»

## Chọn Agent theo việc (128 Agent)

### Bán hàng

| Giúp bạn việc gì | Agent | Gọi |
|---|---|---|
| Bảng so sánh dự án cho khách từ hồ sơ so sánh cho người phụ trách. Dùng khi cần xử lý việc “Bảng so sánh dự án cho khách” và bàn giao bản nháp có căn cứ. | [Bảng so sánh dự án cho khách](https://aiva.vn/market/skills/real-estate-project-comparison) | `@Bảng so sánh dự án cho khách` |
| Từ dữ liệu bán hàng, ra doanh số từng người bán và từng mặt hàng có phép cộng, phần trăm so chỉ tiêu và ba điểm cần hỏi về số; dòng huỷ, trùng, mờ thì tách riêng, chỉ nêu số, không nhận xét con người. | [Báo cáo doanh số theo người, mặt hàng](https://aiva.vn/market/skills/sales-bao-cao-doanh-so) | `@Báo cáo doanh số theo người, mặt hàng` |
| Từ yêu cầu của khách, bảng giá và một báo giá cũ, soạn báo giá đúng mẫu để bạn duyệt. Mục không có trong bảng giá vào «Cần xác nhận thêm». | [Báo giá theo mẫu](https://aiva.vn/market/skills/quote-from-your-template) | `@Báo giá theo mẫu` |
| Điền và đối chiếu báo giá theo mẫu, kiểm tổng từng dòng và điều kiện; chặn xuất khi thiếu ô bắt buộc. | [Báo giá theo mẫu doanh nghiệp](https://aiva.vn/market/skills/quote-from-template) | `@Báo giá theo mẫu doanh nghiệp` |
| Lập mốc chăm sóc và tin nhắn hỏi trải nghiệm theo đơn đã giao, ưu tiên giải quyết vấn đề và tôn trọng yêu cầu ngừng liên hệ. | [Chăm sóc khách sau mua](https://aiva.vn/market/skills/after-sale-follow-up) | `@Chăm sóc khách sau mua` |
| Email chào hàng B2B từ brief chào hàng cho người phụ trách. Dùng khi cần xử lý việc “Email chào hàng khách mới” và bàn giao bản nháp có căn cứ. | [Email chào hàng B2B](https://aiva.vn/market/skills/b2b-sales-email) | `@Email chào hàng B2B` |
| Từ ghi chú cuộc gọi, đoạn chat Zalo, sổ tay, ra tóm tắt từng khách, việc hẹn kế tiếp có người làm và hạn, cùng các dòng đề xuất ghi vào Khách hàng; chưa ghi gì tới khi người dùng xác nhận. | [Ghi lịch sử làm việc với khách](https://aiva.vn/market/skills/sales-ghi-lich-su-khach) | `@Ghi lịch sử làm việc với khách` |
| Lọc và xếp thứ tự khách cần gọi trong ngày theo quyền liên hệ, lời hẹn và năng lực đội; chặn số thiếu căn cứ. | [Khách nên gọi hôm nay](https://aiva.vn/market/skills/leads-to-call-today) | `@Khách nên gọi hôm nay` |
| Soạn kịch bản gọi khách tiềm năng có quyền liên hệ, câu hỏi nhu cầu và ba nhánh xử lý; chặn gọi khi nguồn không hợp lệ. | [Kịch bản gọi khách mới](https://aiva.vn/market/skills/new-lead-call-script) | `@Kịch bản gọi khách mới` |
| Từ tin Zalo và ảnh phiếu, ra phiếu xác nhận gửi khách, phiếu xuất kho và bảng nhập phần mềm; khách sửa đơn thì theo tin sau, chữ không rõ thì hỏi lại, không đoán. | [Lên đơn hàng từ tin nhắn và ảnh phiếu](https://aiva.vn/market/skills/ops-don-hang-tu-tin-nhan) | `@Lên đơn hàng từ tin nhắn và ảnh phiếu` |
| Đối chiếu khoản còn phải thu và soạn lời nhắc thanh toán lịch sự; chặn nhắc nếu nguồn thu mâu thuẫn. | [Nhắc công nợ lịch sự](https://aiva.vn/market/skills/payment-reminder) | `@Nhắc công nợ lịch sự` |
| Nhắc tái khám theo lịch từ hồ sơ được duyệt của nghề y-te-phong-kham. Dùng khi người phụ trách cần nhắc lịch tái khám và kiểm tra nguồn trước khi bàn giao. | [Nhắc tái khám theo lịch](https://aiva.vn/market/skills/follow-up-visit-reminder) | `@Nhắc tái khám theo lịch` |
| Từ bảng giá, chính sách và câu khách hay hỏi, ra sổ tay trả lời có căn cứ từng câu, câu không được hứa, khi nào chuyển người và năm tình huống luyện; câu chưa có căn cứ thì gom lại để chủ quyết. | [Sổ tay trả lời khách cho cả đội](https://aiva.vn/market/skills/sales-so-tay-tra-loi) | `@Sổ tay trả lời khách cho cả đội` |
| Từ mẫu hợp đồng hoặc phụ lục của công ty, ra bản đã điền đủ ô, tính đúng giá trị, chỉ áp các đổi đã có người đồng ý, kèm bảng chỗ đã đổi, việc người phụ trách phải quyết và chỗ còn thiếu; không tự… | [Soạn hợp đồng, phụ lục theo mẫu](https://aiva.vn/market/skills/sales-hop-dong-theo-mau) | `@Soạn hợp đồng, phụ lục theo mẫu` |
| Trả lời đánh giá quán ăn từ hồ sơ được duyệt của nghề fnb. Dùng khi người phụ trách cần trả lời đánh giá google, grab, shopeefood và kiểm tra nguồn trước khi bàn giao. | [Trả lời đánh giá quán ăn](https://aiva.vn/market/skills/restaurant-review-reply) | `@Trả lời đánh giá quán ăn` |
| Soạn tin nhắn hỏi giá đúng nguồn, nêu điều kiện và một bước tiếp theo mà không hứa ưu đãi chưa duyệt. | [Trả lời khách hỏi giá](https://aiva.vn/market/skills/answer-price-questions) | `@Trả lời khách hỏi giá` |
| Tiếp nhận phản ánh, soạn lời xin lỗi và phiếu chuyển xử lý theo chính sách, ưu tiên an toàn và không hứa ngoài quyền. | [Xử lý khiếu nại khách hàng](https://aiva.vn/market/skills/handle-complaints) | `@Xử lý khiếu nại khách hàng` |

### Marketing

| Giúp bạn việc gì | Agent | Gọi |
|---|---|---|
| Tiêu đề, caption từng kênh và 3 ảnh bìa dọc 1080×1920 đặt chữ bằng mã, đúng dấu tiếng Việt. | [Agent Bìa video](https://aiva.vn/market/skills/video-cover) | `@Agent Bìa video` |
| Chấm độc lập 7 tiêu chí, bắt lỗi cứng và câu sáo, sửa nhẹ khi gần đạt, trả lại kèm lý do khi nhạt. | [Agent Biên tập bài](https://aiva.vn/market/skills/content-editor) | `@Agent Biên tập bài` |
| Brief qua 7 cổng cho từng ô Lịch nội dung: truy vấn, khung, nguồn, ảnh, lời mời, tiêu đề, meta, slug, liên kết nội bộ. | [Agent Brief bài SEO](https://aiva.vn/market/skills/seo-brief) | `@Agent Brief bài SEO` |
| Từ bản ghi live ra 3 clip dọc 15–60 giây có tiếng, không cắt giữa câu, kèm phụ đề và lý do chọn. | [Agent Cắt livestream](https://aiva.vn/market/skills/video-live-cut) | `@Agent Cắt livestream` |
| Kế hoạch SEO riêng cho doanh nghiệp: nhịp đăng, loại bài và tỉ lệ, chuẩn ảnh, cụm chủ đề, lời mời, ngưỡng chất lượng, dựa trên khách, thực tế và đối thủ. | [Agent Chiến lược SEO](https://aiva.vn/market/skills/seo-strategist) | `@Agent Chiến lược SEO` |
| Xưởng nội dung mạng xã hội: chiến dịch → lịch 30 ngày → mỗi ngày gói bài + ảnh (carousel, meme, infographic, offer) → tự kiểm → ghi Lịch nội dung trên Aiva (dùng chung với Agent Video) để chủ duyệt… | [Agent Content](https://aiva.vn/market/skills/nhan-su-content) | `@Agent Content` |
| Bài đạt cổng được gửi chủ duyệt đúng một lần, duyệt xong thì lên blog Aiva của doanh nghiệp đúng giờ và có biên nhận LIVE; chưa nối thì có gói đăng tay. | [Agent Đăng & kiểm](https://aiva.vn/market/skills/seo-publisher) | `@Agent Đăng & kiểm` |
| Đo tuần từ số Meta, nói thật bài nào ăn và vì sao, nhân bài tốt thành 3 bản mới, học giọng từ chỗ chủ sửa. | [Agent Đo & tái chế](https://aiva.vn/market/skills/content-analyst) | `@Agent Đo & tái chế` |
| Báo cáo blog theo bài ở mốc T+7/14/30 với data_through, đề xuất làm mới/gộp/dừng, học điều kéo lead vào bối cảnh. | [Agent Đo lead & tối ưu](https://aiva.vn/market/skills/seo-analyst) | `@Agent Đo lead & tối ưu` |
| Nhập số video đã đăng, xếp hạng bằng mã, nói thật video nào thắng và vì sao, gợi ý làm thêm video giống. | [Agent Đo video](https://aiva.vn/market/skills/video-analyst) | `@Agent Đo video` |
| Ghép cảnh, giọng, nhạc, phụ đề thành MP4 dọc 1080×1920 có tiếng, tự đo -14 LUFS trước khi đưa chủ; sửa theo góp ý theo giây. | [Agent Dựng video](https://aiva.vn/market/skills/video-edit) | `@Agent Dựng video` |
| Một câu chủ đề thành lịch nội dung 30 ngày: 4 ý lớn, chặng Biết→Gắn bó, loại bài, hook nháp, ghi vào Lịch nội dung. | [Agent Kế hoạch 30 ngày](https://aiva.vn/market/skills/content-planner) | `@Agent Kế hoạch 30 ngày` |
| Kịch bản video dọc 15–60 giây đúng giọng: 3 hook, lời theo cảnh khớp số giây, chữ trên màn, caption từng kênh. | [Agent Kịch bản video](https://aiva.vn/market/skills/video-script) | `@Agent Kịch bản video` |
| Bản đọc khớp từng giây để chủ thu một lượt; đo, cắt lặng, chuẩn hoá và khớp mốc giọng thật cho từng cảnh. | [Agent Lồng tiếng](https://aiva.vn/market/skills/video-voice) | `@Agent Lồng tiếng` |
| Bảng Từ khoá SEO theo ý định tìm kiếm, có số Ubersuggest hoặc ghi rõ không có số, chấm điểm cơ hội có lý do. | [Agent Nghiên cứu từ khoá](https://aiva.vn/market/skills/seo-keyword) | `@Agent Nghiên cứu từ khoá` |
| Phiếu quay cho chủ (ít phút, không lộ mặt) và lệnh Google Flow cho cảnh minh hoạ; gom một buổi quay. | [Agent Phân cảnh](https://aiva.vn/market/skills/video-scenes) | `@Agent Phân cảnh` |
| Phụ đề tiếng Việt .srt ≤ 2 dòng, ≤ 42 ký tự/dòng, khớp giọng, máy kiểm trước khi giao; sửa .srt có sẵn giữ mốc. | [Agent Phụ đề](https://aiva.vn/market/skills/video-subtitle) | `@Agent Phụ đề` |
| Bản đồ bài đã có (giữ, làm mới, gộp) và 3–5 đối thủ có nguồn, ghi vào bối cảnh để mọi Agent SEO dùng chung. | [Agent Rà site & đối thủ](https://aiva.vn/market/skills/seo-site-audit) | `@Agent Rà site & đối thủ` |
| Kho ý tưởng luôn có từ 10 ý 70 điểm trở lên, nhân từ câu khách hỏi và chuyện thật bằng 8 công thức viral, chấm 5 trục. | [Agent Săn ý tưởng](https://aiva.vn/market/skills/content-ideas) | `@Agent Săn ý tưởng` |
| Biến bài thành carousel, quote, infographic PNG đăng được ngay, chữ tiếng Việt đúng dấu, tự kiểm tràn chữ. | [Agent Thiết kế hình](https://aiva.vn/market/skills/content-designer) | `@Agent Thiết kế hình` |
| Xưởng video ngắn: chiến dịch → lịch video trong Lịch nội dung trên Aiva (dùng chung với Agent Content) → 8 khuôn kịch bản → phiếu quay một buổi cho cả tuần → cắt livestream → ảnh bìa → lệnh dựng… | [Agent Video](https://aiva.vn/market/skills/nhan-su-video-pro) | `@Agent Video` |
| Bài mạng xã hội đăng được ngay, đúng giọng chủ, có chi tiết thật, 3 hook để chọn, tự chấm 7 tiêu chí. | [Agent Viết bài](https://aiva.vn/market/skills/content-writer) | `@Agent Viết bài` |
| Bài blog trọn vẹn kèm ảnh minh hoạ do ChatGPT vẽ theo kế hoạch, mọi số có nguồn, tự chấm cổng chất lượng 100 điểm trước khi nộp. | [Agent Viết bài SEO](https://aiva.vn/market/skills/seo-writer) | `@Agent Viết bài SEO` |
| 10 ý video ngắn chấm 5 trục từ câu khách hỏi, chuyện thật và video đang thắng; ý từ 70 điểm lên Lịch nội dung. | [Agent Ý tưởng video](https://aiva.vn/market/skills/video-ideas) | `@Agent Ý tưởng video` |
| Từ bài viết hoặc ý bài, ra ba đề bài ảnh khác hướng nhau: câu lệnh vẽ chép dùng ngay, chữ trên ảnh, cỡ theo kênh, chỗ đặt logo; không tự thêm giá, ưu đãi, lời khen, chưa vẽ được thì nói rõ là chưa có… | [Ảnh và banner cho bài đăng](https://aiva.vn/market/skills/mkt-anh-banner-bai-dang) | `@Ảnh và banner cho bài đăng` |
| Soạn nháp bài kiến thức sức khoẻ dễ đọc từ tài liệu chuyên môn đã duyệt mà bạn đưa, kèm nguồn từng ý và các mục bị loại. Bài không chẩn đoán, không kê thuốc, không hứa khỏi bệnh. Agent không xác nhận… | [Bài kiến thức y tế đúng quy định quảng cáo](https://aiva.vn/market/skills/compliant-health-article) | `@Bài kiến thức y tế đúng quy định quảng cáo` |
| Soạn nháp bài giới thiệu dịch vụ làm đẹp từ phiếu dịch vụ và ảnh bạn được phép dùng. Agent kiểm căn cứ từng câu, loại ảnh trước–sau, câu so sánh và câu hứa hiệu quả, kèm lý do. Agent không xác nhận… | [Bài làm đẹp đúng luật quảng cáo](https://aiva.vn/market/skills/compliant-beauty-post) | `@Bài làm đẹp đúng luật quảng cáo` |
| Viết bài đăng đúng giọng thương hiệu với ba mở bài, lời mời hành động và gợi ý ảnh từ dữ kiện thật. | [Bài mạng xã hội theo giọng doanh nghiệp](https://aiva.vn/market/skills/social-post-in-brand-voice) | `@Bài mạng xã hội theo giọng doanh nghiệp` |
| Từ số chi quảng cáo, tin nhắn và khách chốt của từng kênh, ra chi phí mỗi tin, mỗi khách có phép chia, kênh nên tăng hoặc giảm theo ngưỡng và số hai nơi ghi lệch; thiếu số thì để trống, không ước. | [Báo cáo marketing theo kênh](https://aiva.vn/market/skills/mkt-bao-cao-marketing) | `@Báo cáo marketing theo kênh` |
| Từ bốn thông tin bán gì, cho ai, ngày nào, bao nhiêu tiền, ra kế hoạch hai trang: mục tiêu đo được, tiền từng kênh cộng đúng ngân sách, lịch từng tuần, ai làm, dấu hiệu dừng; không hứa doanh số. | [Kế hoạch chiến dịch hai trang](https://aiva.vn/market/skills/mkt-ke-hoach-chien-dich) | `@Kế hoạch chiến dịch hai trang` |
| Viết video ngắn theo thời lượng với ba mở đầu, bảng cảnh, lời thoại, chữ trên hình và tài nguyên cần duyệt; chưa nhận đã dựng. | [Kịch bản video ngắn có bảng cảnh](https://aiva.vn/market/skills/short-video-script) | `@Kịch bản video ngắn có bảng cảnh` |
| Tạo lịch bài mạng xã hội đúng ngày, mục tiêu và giọng doanh nghiệp, có góc nội dung, hình và lời mời hành động. | [Lịch nội dung tháng dễ triển khai](https://aiva.vn/market/skills/monthly-content-calendar) | `@Lịch nội dung tháng dễ triển khai` |
| Dán một bài hoặc một ý, ra bản riêng cho Facebook, Zalo OA, TikTok và email: đúng độ dài từng kênh, câu mở khác nhau, số liệu và điều kiện giữ nguyên. Facebook, Zalo OA, email là bản để bạn đọc lại… | [Một ý thành bài cho nhiều kênh](https://aiva.vn/market/skills/mkt-mot-y-nhieu-kenh) | `@Một ý thành bài cho nhiều kênh` |
| Một câu là có lịch 30 ngày và bài chờ duyệt mỗi sáng: giao đúng một trong 6 Agent Content, chạy lần đầu trọn chuỗi, nhịp sáng mỗi ngày và nhịp tuần Chủ nhật. | [Nhân sự Content (điều phối)](https://aiva.vn/market/skills/content-coordinator) | `@Nhân sự Content (điều phối)` |
| Mỗi ngày blog của doanh nghiệp có bài chất lượng cao đăng đúng kế hoạch riêng của khách, có biên nhận LIVE, đo được lead; chủ chỉ duyệt kế hoạch và bài. | [Nhân sự SEO & Tăng trưởng](https://aiva.vn/market/skills/seo-coordinator) | `@Nhân sự SEO & Tăng trưởng` |
| Một câu là có video dọc xem được, có tiếng, chờ duyệt: giao đúng một trong 9 Agent video, chạy ★ Làm trọn 1 video và nhịp tuần. | [Nhân sự Video (điều phối)](https://aiva.vn/market/skills/video-coordinator) | `@Nhân sự Video (điều phối)` |
| Nhóm phản hồi ẩn danh theo mã, đếm đúng phiếu và đề xuất giả thuyết cải tiến kèm thử nghiệm nhỏ. | [Phản hồi khách thành ý tưởng thử](https://aiva.vn/market/skills/feedback-to-ideas) | `@Phản hồi khách thành ý tưởng thử` |
| Soạn thư chăm khách hữu ích có nguồn, quyền nhận và cách ngừng nhận thật; dừng khi chưa được phép tiếp thị. | [Thư chăm khách đúng quyền liên hệ](https://aiva.vn/market/skills/customer-nurture-email) | `@Thư chăm khách đúng quyền liên hệ` |
| Đưa hai ba bài cũ, ra bài mới nghe như mình viết; lần đầu còn nhận một Thẻ giọng để dùng lại các lần sau. | [Viết đúng giọng của mình](https://aiva.vn/market/skills/write-in-your-voice) | `@Viết đúng giọng của mình` |
| Viết mô tả sản phẩm cho sàn TMĐT từ hồ sơ được duyệt của nghề ban-le-online. Dùng khi người phụ trách cần viết mô tả sản phẩm mới lên sàn và kiểm tra nguồn trước khi bàn giao. | [Viết mô tả sản phẩm cho sàn TMĐT](https://aiva.vn/market/skills/marketplace-product-description) | `@Viết mô tả sản phẩm cho sàn TMĐT` |

### Vận hành

| Giúp bạn việc gì | Agent | Gọi |
|---|---|---|
| Kể chuyện đang phân vân, Ban cố vấn hỏi lại câu quyết định, đặt lại câu hỏi cho sắc, cho 2–3 hướng nghĩ kèm điều kiện đổi ý, việc làm trong 24 giờ và gợi ý nên mời chuyên gia nào vào Phòng trà. | [Ban cố vấn](https://aiva.vn/market/skills/ban-co-van) | `@Ban cố vấn` |
| Từ chỉ tiêu và việc chậm có nguồn, tóm tắt kết quả, rủi ro, người/hạn và tối đa ba quyết định chờ duyệt; dừng khi nguồn mâu thuẫn. | [Báo cáo điều hành có quyết định](https://aiva.vn/market/skills/management-report) | `@Báo cáo điều hành có quyết định` |
| Báo cáo tiến độ công trình có ảnh từ hồ sơ được duyệt của nghề xay-dung-noi-that. Dùng khi người phụ trách cần báo cáo tiến độ công trình cho khách và kiểm tra nguồn trước khi bàn giao. | [Báo cáo tiến độ công trình có ảnh](https://aiva.vn/market/skills/construction-progress-report) | `@Báo cáo tiến độ công trình có ảnh` |
| Điền báo cáo tuần từ công việc, chỉ số và bằng chứng; đối chiếu mẫu và nêu quyết định cần duyệt. | [Báo cáo tuần theo mẫu](https://aiva.vn/market/skills/weekly-report-from-template) | `@Báo cáo tuần theo mẫu` |
| Đưa bảng số thô vào, ra báo cáo đúng giọng kỳ trước: con số tổng, nguyên nhân dẫn được về dòng trong bảng, tối đa ba việc cần quyết. | [Báo cáo tuần từ bảng số](https://aiva.vn/market/skills/weekly-report) | `@Báo cáo tuần từ bảng số` |
| Từ ghi chú họp tạo biên bản đúng mẫu, tách quyết định, việc cần làm và việc còn chờ chốt. | [Biên bản họp ra việc](https://aiva.vn/market/skills/meeting-minutes-to-tasks) | `@Biên bản họp ra việc` |
| Thả ghi âm hoặc bản chép lời, ra biên bản một trang, bảng việc có người và hạn, và danh sách câu còn treo — không đoán người nhận việc. | [Biên bản từ ghi âm họp](https://aiva.vn/market/skills/meeting-recording-notes) | `@Biên bản từ ghi âm họp` |
| Soạn kế hoạch chăm sóc khách hàng sau mua, hỏi trải nghiệm, hướng dẫn sử dụng và xử lý phản hồi theo chính sách. | [Chăm khách sau mua](https://aiva.vn/market/skills/after-sale-care) | `@Chăm khách sau mua` |
| Gõ tên một chuyên gia có tiếng hoặc một nghề, nhận lời khuyên theo đúng cách nghĩ của người đó cho tình huống của bạn: nhận định sắc, câu hỏi quyết định, khung tư duy, điều kiện đổi ý và việc làm… | [Chuyên gia theo tên](https://aiva.vn/market/skills/chuyen-gia-theo-ten) | `@Chuyên gia theo tên` |
| Từ tài liệu hoặc số liệu gốc, ra dàn ý, tiêu đề, chữ từng slide, gợi ý hình và lời nói đúng số phút trình bày; số nào trên slide cũng có nguồn, thiếu số thì ghi cần số, chưa có công cụ thì không tự… | [Dàn ý và chữ cho slide](https://aiva.vn/market/skills/ops-slide-trinh-bay) | `@Dàn ý và chữ cho slide` |
| Soạn tờ trình xin duyệt có căn cứ, so sánh phương án và dự toán đối chiếu được với nguồn, chưa thay người có quyền ra quyết định. | [Đề xuất và tờ trình theo mẫu](https://aiva.vn/market/skills/proposal-from-template) | `@Đề xuất và tờ trình theo mẫu` |
| Trước khi đăng bán một Agent lên Chợ: đọc hướng dẫn, tệp mẫu và kết quả mẫu của Agent, chỉ ra từng chỗ còn tên công ty, người, số điện thoại, email, kho, nhà cung cấp, số liệu riêng và đề xuất ô điền… | [Đưa Agent lên Chợ](https://aiva.vn/market/skills/dua-agent-len-cho) | `@Đưa Agent lên Chợ` |
| Từ các báo cáo đã nộp, ra một bản: ai chưa nộp, phần trăm so mục tiêu, số lệch nhau giữa hai bộ phận và ba việc cần quyết; không điền số thay người chưa nộp. | [Gom báo cáo các bộ phận](https://aiva.vn/market/skills/ops-gom-bao-cao-bo-phan) | `@Gom báo cáo các bộ phận` |
| Chuyển mục tiêu và việc còn tồn thành bảng ưu tiên có đầu ra, phụ trách, hạn, phụ thuộc và phần cần chốt. | [Kế hoạch tuần rõ việc và người](https://aiva.vn/market/skills/weekly-plan) | `@Kế hoạch tuần rõ việc và người` |
| So tồn trên sổ với số đếm thật, ra bảng lệch có tiền lệch, lô đã hết hạn và sắp hết hạn, mã sắp thiếu so với mức tối thiểu và ba việc cần chốt; mã chưa đếm không coi là 0, không tự sửa sổ. | [Kiểm tồn và hạn dùng](https://aiva.vn/market/skills/ops-kiem-ton-han-dung) | `@Kiểm tồn và hạn dùng` |
| Lập bảng báo giá sản phẩm hoặc dịch vụ từ đơn giá, số lượng và chính sách có sẵn, kèm tổng tiền và điều kiện cần duyệt. | [Lập báo giá đơn giản](https://aiva.vn/market/skills/simple-quotes) | `@Lập báo giá đơn giản` |
| Lập đơn đặt nguyên liệu theo tồn kho từ bảng tồn và nhu cầu cho người phụ trách. Dùng khi cần xử lý việc “Lập đơn đặt nguyên liệu theo tồn” và bàn giao bản nháp có căn cứ. | [Lập đơn đặt nguyên liệu theo tồn kho](https://aiva.vn/market/skills/stock-based-ingredient-order) | `@Lập đơn đặt nguyên liệu theo tồn kho` |
| Nghiệm thu kết quả: đưa vào một kết quả (bài viết, báo cáo, báo giá, bảng tính, lịch, kế hoạch, kết quả của Agent khác) cùng đề bài gốc, nhận phiếu nghiệm thu chấm từng tiêu chí có bằng chứng và phán… | [Nghiệm thu kết quả](https://aiva.vn/market/skills/agent-result-acceptance) | `@Nghiệm thu kết quả` |
| Chuẩn bị lịch nhắc họp, tin nhắc trước cuộc họp và checklist tham dự; chỉ xác nhận đã đặt nhắc khi có công cụ và kết quả thật. | [Nhắc lịch họp](https://aiva.vn/market/skills/meeting-reminders) | `@Nhắc lịch họp` |
| Lập lịch nhắc nộp báo cáo tuần, báo cáo tháng, danh sách người nộp và tin nhắc hạn; chưa có công cụ lịch thì bàn giao bản nháp, không hứa tự nhắc. | [Nhắc nộp báo cáo định kỳ](https://aiva.vn/market/skills/report-reminders) | `@Nhắc nộp báo cáo định kỳ` |
| Tạo bảng mốc nhắc và tin nhắc nộp báo cáo dựa trên hạn và trạng thái nộp được xác minh, không nhắc nhầm người đã nộp. | [Nhắc nộp báo cáo đúng hạn](https://aiva.vn/market/skills/report-reminder) | `@Nhắc nộp báo cáo đúng hạn` |
| Từ mô tả và số liệu, ra biên bản sự cố, giả thuyết gốc có bằng chứng hai chiều và việc chặn lặp lại có cách kiểm; chưa thử thì không kết luận. | [Phân tích lỗi, sự cố](https://aiva.vn/market/skills/ops-phan-tich-su-co) | `@Phân tích lỗi, sự cố` |
| Đưa thư mục tên lung tung, ra bảng đề xuất nhóm và tên mới theo nội dung từng file; mình duyệt xong mới đổi. | [Sắp xếp thư mục lộn xộn](https://aiva.vn/market/skills/folder-organizer) | `@Sắp xếp thư mục lộn xộn` |
| Từ các báo giá mỗi bên một kiểu, ra bảng quy về cùng đơn vị và cùng số lượng cần mua, tổng phải trả gồm phí thêm, điều kiện khác nhau và câu hỏi lại từng bên; không chọn thay người duyệt, chỗ thiếu… | [So sánh báo giá nhà cung cấp](https://aiva.vn/market/skills/ops-so-sanh-bao-gia-ncc) | `@So sánh báo giá nhà cung cấp` |
| Soạn email hoặc tin nhắn trả lời khách hỏi giá, hỏi sản phẩm và chính sách bằng thông tin đã được doanh nghiệp duyệt. | [Soạn thư trả lời khách hỏi giá](https://aiva.vn/market/skills/customer-replies) | `@Soạn thư trả lời khách hỏi giá` |
| Soạn thông báo rõ đối tượng, thay đổi, hiệu lực, trách nhiệm và cổng duyệt; dừng khi ngày áp dụng mâu thuẫn. | [Thông báo nội bộ theo căn cứ](https://aiva.vn/market/skills/internal-announcement) | `@Thông báo nội bộ theo căn cứ` |
| Từ tên hàng, số lượng, ngày cần và các nhà cung cấp, ra mỗi bên một tin Zalo riêng và một thư, mẫu giục lần một, lần hai, bảng theo dõi ai trả lời; không tự gửi, không chốt đơn thay. | [Thư hỏi giá, đặt hàng, giục giao](https://aiva.vn/market/skills/ops-thu-nha-cung-cap) | `@Thư hỏi giá, đặt hàng, giục giao` |
| Tóm tắt ghi chép hoặc transcript cuộc họp thành quyết định, việc cần làm, người phụ trách, thời hạn và điểm còn chờ chốt. | [Tóm tắt cuộc họp và biên bản](https://aiva.vn/market/skills/meeting-summary) | `@Tóm tắt cuộc họp và biên bản` |
| Tổng hợp việc tuần, tiến độ, kết quả, việc chậm, rủi ro và ưu tiên tuần sau từ danh sách công việc có bằng chứng. | [Tổng hợp việc và báo cáo tuần](https://aiva.vn/market/skills/weekly-work-summary) | `@Tổng hợp việc và báo cáo tuần` |
| Soạn tin trả lời khách theo đúng tài liệu hướng dẫn của công ty; lỗi tài liệu không có thì lập phiếu chuyển kỹ sư, không đoán cách sửa. | [Trả lời yêu cầu hỗ trợ kỹ thuật](https://aiva.vn/market/skills/ops-tra-loi-ho-tro-ky-thuat) | `@Trả lời yêu cầu hỗ trợ kỹ thuật` |
| Chuẩn bị hoặc tổng hợp buổi trao đổi riêng, tách việc đã thống nhất và đề xuất chờ chốt, bảo vệ thông tin cá nhân. | [Trao đổi riêng quản lý – nhân viên](https://aiva.vn/market/skills/one-on-one-meeting) | `@Trao đổi riêng quản lý – nhân viên` |
| Mỗi sáng 07:00 Aiva tự chạy trên máy chủ (không cần Claude/ChatGPT) đọc Gmail, chỉ giữ thư cần hành động, gom thành thẻ cho Trợ lý Linh ở Công việc (bấm một lần thành việc có hạn hoặc thành hẹn, có… | [Trợ lý email & việc](https://aiva.vn/market/skills/work-email-assistant) | `@Trợ lý email & việc` |
| Viết bài Facebook, LinkedIn hoặc mạng xã hội từ thông tin thật, đúng giọng thương hiệu, có mở bài thu hút và lời kêu gọi phù hợp. | [Viết bài mạng xã hội](https://aiva.vn/market/skills/social-posts) | `@Viết bài mạng xã hội` |
| Từ cách đang làm, kể miệng cũng được, ra quy trình một trang có người làm, dấu hiệu xong từng bước và bảng kiểm dán tại chỗ; bước nào suy ra thêm đều ghi «đề xuất». | [Viết quy trình và bảng kiểm](https://aiva.vn/market/skills/ops-quy-trinh-checklist) | `@Viết quy trình và bảng kiểm` |
| Xếp ca nhân viên theo tuần từ hồ sơ ca tuần cho người phụ trách. Dùng khi cần xử lý việc “Xếp ca nhân viên tuần” và bàn giao bản nháp có căn cứ. | [Xếp ca nhân viên theo tuần](https://aiva.vn/market/skills/weekly-shift-schedule) | `@Xếp ca nhân viên theo tuần` |

### Nhân sự

| Giúp bạn việc gì | Agent | Gọi |
|---|---|---|
| Tạo kịch bản phỏng vấn có tình huống, mốc thời gian, dấu hiệu đánh giá và phiếu ghi bằng chứng, không tự chấm ứng viên. | [Câu hỏi phỏng vấn theo vị trí](https://aiva.vn/market/skills/interview-questions) | `@Câu hỏi phỏng vấn theo vị trí` |
| Đối chiếu hồ sơ với tiêu chí tuyển dụng, chấm theo thang được duyệt, ghi rõ bằng chứng và điểm chưa xác minh. | [Chấm hồ sơ theo mô tả công việc](https://aiva.vn/market/skills/score-cv-against-jd) | `@Chấm hồ sơ theo mô tả công việc` |
| Tổng hợp kết quả thử việc với bảng mục tiêu, bằng chứng và ngưỡng doanh nghiệp đã duyệt, không tự quyết định nhân sự. | [Đánh giá thử việc theo bằng chứng](https://aiva.vn/market/skills/probation-review) | `@Đánh giá thử việc theo bằng chứng` |
| Tìm đúng thư ứng tuyển qua Gmail của bot, tách CV có nguồn, kiểm trùng theo email và JD, bàn giao CV mới cho bước chấm. | [Đọc CV ứng tuyển từ Gmail của bot](https://aiva.vn/market/skills/read-cvs-from-gmail) | `@Đọc CV ứng tuyển từ Gmail của bot` |
| Lập lịch 7 ngày đầu có người hướng dẫn, đầu ra kiểm được và cổng an toàn/quyền truy cập. | [Đón nhân viên mới trong 7 ngày](https://aiva.vn/market/skills/seven-day-onboarding) | `@Đón nhân viên mới trong 7 ngày` |
| Soạn thư mời, hẹn, từ chối hoặc yêu cầu bổ sung đúng trạng thái và kiểm đủ ô theo mẫu trước khi gửi. | [Trả lời ứng viên theo mẫu](https://aiva.vn/market/skills/candidate-reply-from-template) | `@Trả lời ứng viên theo mẫu` |
| Viết mô tả tuyển dụng rõ đầu ra và điều kiện; nếu dùng để chấm CV, đề xuất rubric có căn cứ, chỉ áp trọng số/ngưỡng sau HR duyệt. | [Viết mô tả công việc](https://aiva.vn/market/skills/write-job-description) | `@Viết mô tả công việc` |

### Tài chính

| Giúp bạn việc gì | Agent | Gọi |
|---|---|---|
| Từ danh sách hoá đơn chưa thu, chưa trả, ra bảng tuổi nợ 0–30, 31–60, 61–90, trên 90 ngày có phép cộng, thứ tự cần thu và khoản cần đối soát; ngày mốc lấy từ nguồn, không có thì chờ điền, không tự… | [Bảng tuổi nợ](https://aiva.vn/market/skills/fin-bang-tuoi-no) | `@Bảng tuổi nợ` |
| Từ phiếu thu chi và bán hàng trong ngày, ra thu, chi, tồn từng quỹ có phép cộng, hàng bán và khoản lệch cần kiểm; không có tồn đầu thì không tính tồn cuối. | [Báo cáo cuối ngày](https://aiva.vn/market/skills/fin-bao-cao-cuoi-ngay) | `@Báo cáo cuối ngày` |
| Từ danh sách hoá đơn và sao kê đã che số tài khoản, ra bảng khớp có phép cộng theo chiều tiền, khoản tiền chưa có hoá đơn, khoản không rõ kèm số lệch và hoá đơn chưa thấy tiền; hai cách khớp thì ghi… | [Đối chiếu hoá đơn với sao kê](https://aiva.vn/market/skills/fin-doi-chieu-sao-ke) | `@Đối chiếu hoá đơn với sao kê` |
| Lập bảng thu, chi, số dư đầu/cuối và chênh lệch từng quỹ có chứng từ; báo thiếu và dừng khi chưa khớp. | [Đối soát thu chi tuần theo quỹ](https://aiva.vn/market/skills/weekly-cash-reconciliation) | `@Đối soát thu chi tuần theo quỹ` |
| Lập bảng thu–chi và số dư tám tuần từ lịch tiền có nguồn, cảnh báo tuần âm và khoản chưa chắc chắn. | [Dự báo dòng tiền tám tuần](https://aiva.vn/market/skills/cash-flow-forecast-8-weeks) | `@Dự báo dòng tiền tám tuần` |
| Từ định mức và giá đầu vào, ra giá thành từng dòng có hao hụt, hai phương án giá ghi rõ cách tính lợi nhuận và bảng chuyển sang báo giá; chỗ chưa chắc thì đánh dấu để đo lại, không tự điền. | [Giá thành và dự toán theo định mức](https://aiva.vn/market/skills/fin-gia-thanh-du-toan) | `@Giá thành và dự toán theo định mức` |
| Từ hoá đơn mua vào, bán ra và sổ của tháng, ra bảng kê đã xếp có phép cộng, chứng từ còn thiếu, chỗ cần kiểm và câu hỏi gửi kế toán thuế; không tính thuế phải nộp, không tự thêm giấy tờ theo luật. | [Gom chứng từ thuế tháng](https://aiva.vn/market/skills/fin-ho-so-thue-thang) | `@Gom chứng từ thuế tháng` |
| Đưa bảng vào, ra danh sách dòng nghi kèm cột, giá trị nghi đúng và lý do; biết tổng lệch bao nhiêu thì chỉ ra các dòng cộng lại đúng bằng phần lệch. | [Rà soát bảng tính](https://aiva.vn/market/skills/spreadsheet-review) | `@Rà soát bảng tính` |
| Tính giá bán đề xuất từ chi phí, phí theo doanh thu và mục tiêu lãi có nguồn; chặn khi thiếu khoản hoặc nhầm cách tính lãi. | [Tính giá bán có kiểm chi phí và biên lợi nhuận](https://aiva.vn/market/skills/selling-price-assistant) | `@Tính giá bán có kiểm chi phí và biên lợi nhuận` |

### Tài liệu

| Giúp bạn việc gì | Agent | Gọi |
|---|---|---|
| Chụp màn hình hay chụp giấy, ra bảng dán thẳng vào Excel; ô nào đọc không chắc thì ghi KHÔNG RÕ thay vì đoán. | [Đọc ảnh bảng số](https://aiva.vn/market/skills/table-from-image) | `@Đọc ảnh bảng số` |
| Từ hồ sơ mời thầu hoặc yêu cầu kỹ thuật, ra bảng yêu cầu có số trang và mục nguồn, bên mình đáp ứng hay chưa kèm phép so, các mốc hạn, mỗi yêu cầu một việc phải làm và câu hỏi làm rõ gửi bên mời; chỗ… | [Đọc hồ sơ, yêu cầu ra danh sách việc](https://aiva.vn/market/skills/ops-doc-ho-so-yeu-cau) | `@Đọc hồ sơ, yêu cầu ra danh sách việc` |
| Thả hợp đồng vào, ra danh sách điều khoản đáng hỏi lại có trích nguyên văn, lý do và câu hỏi cụ thể — kèm những thứ đáng lẽ phải có mà không thấy. | [Đọc hợp đồng trước khi ký](https://aiva.vn/market/skills/contract-review) | `@Đọc hợp đồng trước khi ký` |
| Mỗi sáng 07:45 tối đa 5 tin thật đáng chú ý theo chủ đề, link nguồn hoặc yêu cầu của bạn: chuyện gì, vì sao cần biết, nên làm gì, kèm MỘT việc đáng chú ý nhất và gợi ý content; không lặp tin cũ. | [Đọc tin thị trường mỗi sáng](https://aiva.vn/market/skills/market-news-reader) | `@Đọc tin thị trường mỗi sáng` |
| Đưa cả chục file cùng mẫu vào, ra một bảng gộp ghi rõ từng dòng lấy từ file nào; tổng số dòng khớp từng file cộng lại. | [Gộp nhiều file cùng mẫu](https://aiva.vn/market/skills/merge-files) | `@Gộp nhiều file cùng mẫu` |

### Đào tạo

| Giúp bạn việc gì | Agent | Gọi |
|---|---|---|
| Từ đề, đáp án, bài làm và thang điểm, ra điểm đề xuất từng câu kèm lý do, lỗi hay gặp của lớp và nhận xét từng em; tên học sinh thay bằng mã, giáo viên duyệt điểm cuối; có tệp Word in được. | [Chấm bài và nhận xét học sinh](https://aiva.vn/market/skills/daotao-cham-bai-nhan-xet) | `@Chấm bài và nhận xét học sinh` |
| Từ ghi chú rời, ra biên bản họp tổ, kế hoạch của tổ, góp ý tiết dạy hoặc báo cáo chủ nhiệm, có chỗ kí, in nộp được; không thêm điều ghi chú không có. | [Hồ sơ tổ chuyên môn, chủ nhiệm](https://aiva.vn/market/skills/daotao-ho-so-to-chuyen-mon) | `@Hồ sơ tổ chuyên môn, chủ nhiệm` |
| Từ môn, lớp và tên bài, ra kế hoạch bài dạy đủ mục theo khung Công văn 5512 hoặc 2345, từng hoạt động có câu hỏi, đáp án và số phút; tệp Word in nộp tổ được. | [Kế hoạch bài dạy chuẩn khung Bộ](https://aiva.vn/market/skills/daotao-ke-hoach-bai-day) | `@Kế hoạch bài dạy chuẩn khung Bộ` |
| Từ một bài học, ra câu hỏi đủ ba mức, mỗi lựa chọn sai ứng với một lỗi hay mắc; tờ phát in được và bảng đáp án kèm cách chữa. | [Ngân hàng câu hỏi trắc nghiệm](https://aiva.vn/market/skills/daotao-cau-hoi-trac-nghiem) | `@Ngân hàng câu hỏi trắc nghiệm` |
| Từ ghi chép của giáo viên, ra bảng nhận xét cả lớp, mỗi em một câu riêng chép vào học bạ được, đánh dấu em còn thiếu căn cứ. | [Nhận xét học sinh cuối kì](https://aiva.vn/market/skills/daotao-nhan-xet-hoc-ba) | `@Nhận xét học sinh cuối kì` |
| Từ một bài học, ra ba phiếu cùng đích cho em cần luyện thêm, vừa sức và thử sức; có chỗ viết, ô tự đánh giá, đáp án để riêng; in phát được ngay. | [Phiếu học tập ba mức](https://aiva.vn/market/skills/daotao-phieu-hoc-tap) | `@Phiếu học tập ba mức` |
| Từ tên bài hoặc giáo án, ra bộ slide chữ to chiếu được, câu hỏi và đáp án tách hai trang, kèm lời dẫn từng slide có số phút. | [Slide bài giảng chiếu ngay](https://aiva.vn/market/skills/daotao-slide-bai-giang) | `@Slide bài giảng chiếu ngay` |
| Từ môn, lớp và phạm vi, ra đề nhiều mã in phát được ngay, kèm ma trận, bản đặc tả, đáp án có lời giải và hướng dẫn chấm; điểm cộng khớp ở mọi bảng. | [Soạn đề kiểm tra theo trình độ](https://aiva.vn/market/skills/leveled-test-builder) | `@Soạn đề kiểm tra theo trình độ` |
| Từ chủ đề, người học và số phút, ra giáo án có mục tiêu làm được, hoạt động theo phút cộng đúng thời lượng, cách kiểm tra ngay trong buổi. | [Soạn giáo án, kế hoạch bài giảng](https://aiva.vn/market/skills/lesson-plan) | `@Soạn giáo án, kế hoạch bài giảng` |
| Từ vài ý của giáo viên, ra giấy mời in được, tin ngắn dán vào nhóm lớp và kịch bản họp theo phút; không nêu tên hay điểm của em nào. | [Thư và tin gửi phụ huynh](https://aiva.vn/market/skills/daotao-thu-phu-huynh) | `@Thư và tin gửi phụ huynh` |
| Từ việc thầy cô đã làm thật, ra báo cáo sáng kiến có bìa, sáu phần, bảng trước và sau, danh sách chỗ cần bổ sung trước khi nộp; không bịa số liệu. | [Viết sáng kiến kinh nghiệm](https://aiva.vn/market/skills/daotao-sang-kien-kinh-nghiem) | `@Viết sáng kiến kinh nghiệm` |
| Từ sáu câu hỏi về khóa học của bạn, ra kịch bản webinar bán khóa khoảng 120 phút và 180–225 slide, có phần mời mua gắn với bằng chứng thật. Duyệt xong thì dựng đủ số slide đó thành một bộ Google… | [Webinar bán hàng cho Nhà đào tạo](https://aiva.vn/market/skills/daotao-webinar-ban-hang) | `@Webinar bán hàng cho Nhà đào tạo` |

### Kéo khách

| Giúp bạn việc gì | Agent | Gọi |
|---|---|---|
| Lập đặc tả trang đích có dàn trang, dữ kiện có nguồn, biểu mẫu tối thiểu, nơi nhận dữ liệu và cổng duyệt trước phát hành. | [Bản giao bot dựng trang thu khách](https://aiva.vn/market/skills/landing-page-brief) | `@Bản giao bot dựng trang thu khách` |

### Khác

| Giúp bạn việc gì | Agent | Gọi |
|---|---|---|
| Biến giáo án thành bộ Google Slides dạng ảnh sẵn sàng đứng lớp, một buổi hay cả khoá, hàng chục trang trở lên. Agent tự đọc giáo án, tách từng slide, tự mở từng cụm để vẽ, tự tải về và gộp thành một… | [Dựng slide từ giáo án](https://aiva.vn/market/skills/lesson-plan-to-slides) | `@Dựng slide từ giáo án` |
| Dựng một bộ Google Slides dạng ảnh, hàng chục tới hơn hai trăm trang, từ tài liệu có sẵn nội dung từng slide. Agent tự chia cụm 15 slide, tự mở từng cụm trên NotebookLM, tự tải về và tự gộp thành một… | [Slide NotebookLM theo cụm](https://aiva.vn/market/skills/notebooklm-slide-deck) | `@Slide NotebookLM theo cụm` |
<!-- cho-aiva:het -->

Một gói cài vào Claude hoặc ChatGPT để nối với Aiva (aiva.vn) và đưa cả thư mục Agent/skill của bạn lên Kho Aiva, tự đóng phong bì chuẩn Aiva.

> Repo này **sinh tự động** từ `petalia/aiva-fresh-foundation/plugins/aiva` bằng `scripts/plugin-aiva/build.py --publish`. Đừng sửa tay ở đây; sửa ở repo nguồn rồi đăng lại.

## Cài

| Nơi dùng | Cách cài |
|---|---|
| Claude Code · Cowork | `/plugin marketplace add aiva-vn/aiva-plugins` rồi `/plugin install aiva@aiva-plugins`. Bản mới tự kéo khi cập nhật marketplace |
| Claude (web, desktop) | Tải `aiva-plugin-1.4.0-skill-aiva-dong-bo.zip` ở https://aiva.vn/plugins/ rồi Settings › Capabilities › Skills › Upload skill. Nối connector Aiva theo hướng dẫn trong Aiva |
| ChatGPT | Tải `aiva-plugin-1.4.0-chatgpt.zip` ở https://aiva.vn/plugins/ rồi thêm vào mục Plugin |

## Dùng

- «Aiva ơi, đồng bộ thư mục ~/skills lên Kho» hoặc `/aiva-sync ~/skills`
- `/aiva-status`: bản plugin, bản Cầu, không gian đang nối

Luật và bảng phiên bản: ADR-025 trong repo nguồn. Lịch sử bản: `plugins/aiva/CHANGELOG.md`.

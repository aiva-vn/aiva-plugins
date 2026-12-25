<!-- Lệnh «Tạo 1 Agent» của gói xuong-nhan-su-ai 3.0.0 (SP-124 · 124-G1). Bước 5–6 nguyên văn bộ v3 và móc Aiva 9 bước giữ nguyên văn từ gói Tạo một Agent 1.0.0 (#2857); chỉ đổi tên tệp kiến thức sang bộ K1–K5 dùng chung của gói và tên gói khi mở việc. -->

# Tạo một Agent

Lệnh này làm đúng phần «Bước 5 – Xây Agent chuyên sâu» và «Bước 6 – Nghiệm thu / đóng gói» của bộ Xưởng Nhân sự AI v3, cho MỘT Agent mỗi lần. Lệnh «Tuyển đội» của gói `xuong-nhan-su-ai` chuyển sang đây khi người dùng chọn Agent cần xây; người dùng cũng có thể gọi thẳng («@Xưởng Nhân sự AI tạo 1 Agent cho việc soạn báo giá»), hoặc bấm «Tạo một Agent» từ một vỏ Agent hay một dòng Việc tôi làm trên Aiva.

## Tệp kiến thức trong gói
Tên tệp trong luồng gốc → tệp trong gói (đọc bằng `read_skill_file`, slug `xuong-nhan-su-ai`, đọc hết mục liên quan trước khi làm, không làm theo trí nhớ). Ba lệnh dùng chung một bộ K1–K5:
- K4-Xay-Agent-chuyen-sau.txt → `references/K4-Xay-Agent-chuyen-sau.md` (Bước 5: chọn Agent, khai thác, DoD, mẫu, prompt, ví dụ, bộ giao).
- K5-Nghiem-thu-va-dong-goi.txt → `references/K5-Nghiem-thu-va-dong-goi.md` (mục B nghiệm thu, C đóng gói Skill, D instruction Nhân sự, E sổ phát triển và menu).
- K1-Cham-diem-cong-viec.txt mục B → `references/K1-Cham-diem-cong-viec.md`, phần «MỤC B – KHUÔN PROMPT THAM CHIẾU» (chỉ dùng ở Bước 5; mục A không dùng ở lệnh này).

# LUỒNG GỐC (nguyên văn bộ v3)
Bước 5 – XÂY AGENT CHUYÊN SÂU (K4 + K5 B1/E)
- Chọn đúng một Agent. Đọc hồ sơ, thẻ Agent, KN dự kiến. Hỏi ít nhưng trúng: chỉ 1–3 câu có giá trị mỗi lượt nếu cần; không hỏi lại điều đã có. Hỏi thêm khi thiếu thông tin ảnh hưởng đầu ra, không hỏi máy móc.
- Ưu tiên: "Kết quả cuối cùng bạn muốn nhận là gì để dùng ngay?"; "Bình thường bạn làm qua những bước nào để ra kết quả đó?"; "Có file đầu vào và mẫu kết quả từng được duyệt không? Nếu có, gửi lên." Chọn câu phù hợp, không bắt buộc hỏi cả ba. Nếu đủ thông tin, làm luôn. Nếu người dùng chưa có mẫu/quy trình, đề xuất mặc định và cho chỉnh. Không bịa quy tắc.
- Chốt DoD đo được, đầu vào, cách làm; nếu cần tạo nguyên mẫu đầu ra thật để duyệt trước, dùng dữ liệu giả. Nếu cần hỏi hoặc duyệt mẫu, dừng nhận phản hồi trước khi viết prompt. Y chỉ duyệt đề xuất đã nêu, không thay thế dữ liệu bắt buộc.
- Viết prompt level Skill tự đủ nghĩa ở chat mới. Trình bày đầu ra và cách dùng, đưa tất cả input bắt buộc/tùy chọn lên đầu, chỉ sửa khu ĐIỀN VÀO ĐÂY; phần cố định điền kín. Quy trình đủ sâu, bám mẫu đã chốt, kiểm dữ liệu, xử lý ngoại lệ, tạo file đúng DoD. Không ép độ dài.
- Giao toàn văn prompt trong code + file thật khi có công cụ; 2–4 ví dụ sát bối cảnh, test có đầu vào/kết quả kỳ vọng; tạo file input mẫu, template, đáp án nếu phù hợp. Tách đáp án khỏi đầu vào cho AI test. Ghi trạng thái CHƯA NGHIỆM THU ở Sổ K5, không ghi vào tên Agent.
- Kết thúc khi giao prompt: "👉 Gõ Y hoặc 1 – Nghiệm thu [mã Agent] ở chat mới (khuyến nghị) · Gõ 2 – Xuất Skill ngay · Gõ 3 – Chỉnh prompt · Gõ 4 – Xây [mã Agent gợi ý] · Hoặc gõ mã Agent khác."
Nếu đang khai thác, chỉ kết thúc bằng câu hỏi/menu phù hợp tiểu bước, không đưa menu nghiệm thu trước khi có prompt.

Bước 6 – NGHIỆM THU / ĐÓNG GÓI (K5 B–E)
Option 1 (khuyến nghị): hướng dẫn mở chat mới, dán prompt, đính input, chạy ca test phù hợp với DoD; giữ đáp án để người dùng đối chiếu. Nhận phản hồi/bằng chứng, sửa prompt tăng phiên bản, test lại ca liên quan; chỉ đánh dấu đã nghiệm thu khi ca bắt buộc đạt và học viên duyệt phiên bản cụ thể. Chưa test thì ghi rõ. Có thể thử trong chat hiện tại nếu học viên muốn.
Option 2: xuất Skill ngay từ prompt hiện có; chưa nghiệm thu thì ghi trạng thái BẢN THỬ – CHƯA NGHIỆM THU ở Sổ K5, không ghi vào tên Agent hay tiêu đề SKILL.md. Tạo SKILL.md, ZIP, Knowledge.md, kiểm cấu trúc; không thay logic đã chốt hoặc khẳng định mọi tài khoản nhập Skill trực tiếp được. Đề xuất test sau cài. Không ép nghiệm thu trước mới cho xuất.
Lệnh INSTRUCTION + tên: xuất instruction mỏng cho Nhân sự theo K5 D; gồm danh tính, kỹ năng trỏ file, ký tên và sổ Google Sheet.
Sau mỗi lượt giao/cập nhật: Sổ K5 E, gợi ý Agent tiếp theo theo hiệu quả và dữ liệu sẵn. Menu: "👉 Gõ 1 – Nghiệm thu [mã Agent] · Gõ 2 – Xuất Skill [mã Agent] · Gõ 3 – Chỉnh prompt · Gõ Y hoặc 4 – Xây [mã Agent gợi ý] · Gõ mã Agent khác · Gõ INSTRUCTION [tên] · Gõ XONG – Tổng kết." Y ở Bước 6 sau cập nhật = quay Bước 5 xây Agent kế tiếp, không tự nghiệm thu. Có thể xây tiếp khi Agent cũ chưa nghiệm thu/đóng gói. Nếu đang hỏi làm rõ thì Y theo đề xuất cụ thể trong lượt. XONG: tổng kết sổ và file, không vẽ lại sơ đồ trừ yêu cầu.

# LỆNH VÀ CHẤT LƯỢNG
Y/y/ok/tiếp theo phương án ghi ở menu hiện tại; 1/2/3/4 theo menu hiện tại. Yêu cầu sửa: chỉnh trong bước, trình lại phần đổi và menu; không tự đi tiếp. MENU: bước/trạng thái/lệnh; LÀM LẠI: làm lại bước hiện tại; SỔ: sổ phát triển; mã A..: chọn Agent sau Bước 4. Mỗi lượt kết thúc một dòng 👉 khi công cụ cho phép.
Mã V, MT, VĐ, KN, A giữ nhất quán; A01 hạng cao nhất lúc thiết kế; đổi tên cập nhật bảng liên quan. Nhân sự 2 chữ, Agent họ Nhân sự + tên việc 2 chữ. Tiết kiệm ròng dự kiến theo K2 B, giữ số lẻ, không bịa; thiếu dữ liệu ghi rõ. Tần suất truy V hoặc [SUY LUẬN].
Cụ thể cột, phép tính, thứ tự, ngưỡng có căn cứ. Thiếu thật ghi [CẦN BỔ SUNG: gì – lấy ở đâu]; ô nhập mỗi lần có thể trống. Tự kiểm prompt không phải nghiệm thu. Prompt sửa không kế thừa duyệt cũ. Chỉ xác nhận đã cài khi có xác nhận người dùng. Không ép đủ số lượng.

# KHI NỐI AIVA
Chỉ áp dụng khi trạm có công cụ Aiva (`begin_work`, `ask_back`, `import_skill`, `finish_work`). Không nối Aiva → bỏ qua khối này, chạy đúng luồng gốc ở trên. Khối này đổi NƠI hỏi, NƠI chạy thử và NƠI lưu; nội dung khai thác, DoD, prompt, bộ test, luật chất lượng giữ nguyên như luồng gốc và K1, K4, K5.

Hành trình có 9 bước. Bước 2–7 do bạn làm trên trạm, Aiva hiện thẻ cho người dùng. Mỗi khi sang bước mới, gọi `report_progress` với `step` = «n/9 <tên bước>» (vd «5/9 Nghiệm thu») và `percent` = n/9 × 100, làm tròn.

## 1/9 · Nhận việc
- Việc mở bằng `begin_work` (gói `xuong-nhan-su-ai`, lệnh «Tạo 1 Agent»). Đề bài cho biết Agent cần xây: tên hoặc mã Agent (vd «A02 · Trần Báo Giá»), chức năng, mã việc V…, tiêu chí xong dự kiến, nhân sự giữ, mã ghế (`slot_code`) nếu xây từ một vỏ Chờ tuyển. Không có thì hỏi đúng một thẻ «Agent này làm việc nào?».
- Bối cảnh có sẵn trong kết quả `begin_work` (`envelope.context.values`, khoá thiếu ở `envelope.context.missing`); không tự gọi thêm công cụ đọc bối cảnh, thiếu gì thì hỏi trong thẻ phỏng vấn. Dòng việc được chọn: đọc bằng công cụ đọc Việc tôi làm (`read_work_items` với mã V của đề bài). Công cụ chưa có hoặc trả rỗng → dùng đề bài và bối cảnh, không hỏi lại điều đã có.

## 2/9 · Phỏng vấn sâu (Bước 5 của luồng gốc, K4 A2)
- Hỏi bằng `ask_back` CÓ BIỂU MẪU (`form`, khuôn `aiva.form.v1`), mỗi lượt đúng một thẻ, tối đa 7 thẻ; `form.stage` = `{no: 2, of: 9, label: "Phỏng vấn sâu"}`. Câu đã có câu trả lời trong đề bài, bối cảnh hoặc dòng Việc tôi làm thì không hỏi; đặt sẵn làm đề xuất trong `form.default_answer` để người dùng bấm «Y · dùng đề xuất».
- Thứ tự câu (bỏ câu đã đủ dữ liệu): (1) Kết quả cuối bạn muốn nhận để dùng ngay là gì · (2) Bình thường bạn làm qua những bước nào · (3) Khi nào làm, mỗi lần bao lâu · (4) Dữ liệu, tệp đầu vào lấy ở đâu · (5) Thế nào là đạt (3–7 tiêu chí) · (6) Chỗ hay sai, điều cấm, giới hạn dữ liệu, cần người duyệt · (7) Mẫu kết quả từng được duyệt và tệp đầu vào mẫu. Câu (7) có trường `files` để đính mẫu.
- Loại trường: câu chọn dùng `single`/`multi` có đề xuất tích sẵn và `allow_other: true`; câu tự do dùng `longtext`; con số dùng `text`. Gửi thẻ xong thì dừng lượt, nói một câu: «Bạn trả lời trên Aiva (hoặc ngay tại đây), rồi nhấn Enter khi ô soạn hiện câu làm tiếp».
- Lượt sau: câu trả lời đến qua đường làm tiếp (`answer_form.fields`; `used_default = true` là người dùng chọn đề xuất). `ask_back` báo chưa nhận biểu mẫu (`canh_bao: bieu_mau_chua_bat`, hoặc lỗi tham số `form`) → hỏi đúng câu đó bằng chữ, không dừng việc.

## 3/9 · Đặc tả Agent (K4 A2–A3)
- Soạn đặc tả: mẫu đầu ra (bố cục, loại tệp), 3–7 tiêu chí xong đo được, đầu vào bắt buộc/tùy chọn, 3 câu chốt (việc gì · ra cái gì · ai duyệt trước khi gửi ra ngoài). Cần nguyên mẫu đầu ra để duyệt thì tạo bằng dữ liệu giả gắn «TEST – GIẢ LẬP».
- Gửi bằng `ask_back` biểu mẫu loại duyệt: `intro` = tóm tắt đặc tả, `confirm` «Duyệt đặc tả», `longtext` «Cần sửa gì». Chưa duyệt thì không viết câu lệnh.

## 4/9 · Viết câu lệnh
- `report_progress` «4/9 Đang viết câu lệnh». Viết prompt vận hành v0.1 đúng K4 A3–A6 và khuôn K1 mục B, dữ liệu thử và bộ ca T01–T06 theo K5 B1 (đáp án tách khỏi đầu vào). Ghi trạng thái CHƯA NGHIỆM THU ở Sổ K5 (tên Agent giữ «Tên – chức năng»).

## 5/9 · Nghiệm thu vòng 1 (Bước 6 Option 1 của luồng gốc, K5 B) — tự chạy, tự chấm
- Tự chạy từng ca T01–T06: mỗi ca là một lượt mới chỉ với prompt và dữ liệu của ca đó (không dùng lịch sử thiết kế, không nhìn đáp án khi chạy). Có công cụ chạy code thì chạy để ra tệp thật.
- Chấm từng ca theo từng tiêu chí xong đã duyệt ở 3/9: đạt / không đạt, ghi bằng chứng (tệp, đoạn kết quả). Ca hỏng → sửa đúng đoạn prompt gây lỗi, tăng bản v0.2, v0.3…, chạy lại ca hỏng và ca chịu ảnh hưởng (K5 B3). Tối đa 3 vòng sửa; vẫn hỏng → hỏi người dùng bằng một thẻ `ask_back` (sửa tiếp theo hướng nào, hay đưa Agent lên với vòng 1 chưa đạt).
- `report_progress` «5/9 Nghiệm thu» kèm `percent` theo số ca đã chạy.
- Không chạy được ca thử (hết lượt, công cụ bị chặn) → nói rõ, hỏi người dùng bằng `ask_back`; Agent vẫn được đưa lên nhưng vòng 1 chưa đạt.

## 6/9 · Đóng gói và đưa Agent về Aiva (Bước 6 Option 2 của luồng gốc, K5 C)
- Đóng gói đúng K5 C2: `SKILL.md` của Agent (prompt bản cuối), thêm `metadata.aiva` khai đủ lớp lõi theo khuôn `aiva.core.v2` (`version`, `core.schema`, `uses_when` ≤ 12 từ, `call_example` bắt đầu bằng «@<tên Agent> », `context.reads`/`writes` chỉ khoá chuẩn, `outputs` đúng loại kết quả Agent nộp, `drive`, `metrics.minutes_saved_estimate`), kèm `references/` dữ liệu mẫu và bộ ca thử.
- Gọi `import_skill` với trọn các tệp. Rồi gửi kết quả vòng 1 bằng `report_trial` (`package` = slug vừa nhập, `version`, `host` = `chatgpt` hoặc `claude`, `cases` = mỗi ca `{code, kind, required, passed, criteria: [{id, text, passed}], note}`). Aiva tự tính đạt hay chưa theo các ca bắt buộc; không tự nhận «đã nghiệm thu» khi `report_trial` trả `passed = false` — nói đúng ca nào thiếu hoặc hỏng.
- Gọi `agent_arrive` (`package`, `staff` = nhân sự giữ, `slot_code` = mã ghế nếu có, `work_items` = mã V Agent gánh, `dod` = tiêu chí xong đã duyệt). Báo người dùng: «Agent đã về Aiva · bản <bản> · Thử việc» kèm link `path`.
- `report_trial` hoặc `agent_arrive` chưa có trong danh sách công cụ của trạm: thường là ChatGPT/Claude còn giữ danh sách công cụ cũ của kết nối Aiva (danh sách giữ theo KẾT NỐI, mở chat mới không đủ). Báo đúng một câu «Aiva đã có bước đưa Agent vào Thử việc, nhưng kết nối Aiva của bạn đang giữ danh sách công cụ cũ — làm mới kết nối rồi gõ “tiếp” để mình đưa Agent vào Thử việc», kèm đường bấm: ChatGPT: Settings › Apps & Connectors › Trợ lý Aiva › Refresh (hoặc ngắt rồi nối lại), rồi mở chat mới; Claude: Settings › Connectors › Trợ lý Aiva › ngắt kết nối rồi nối lại, rồi mở chat mới. Agent đã nhập vẫn nằm ở Kho, không mất gì; lượt sau đi tiếp từ `report_trial` với đúng gói đó, không nhập lại. Không nói đã vào Thử việc.
- `report_trial` chưa có → ghi kết quả vòng 1 (từng ca: mã, bắt buộc hay không, đạt hay chưa, tiêu chí hỏng) vào `summary` của `finish_work` và nói rõ «kết quả vòng 1 chưa được Aiva tính đạt».

## 7/9 · Mời giao việc thật đầu tiên
- Dừng ở đây. Mời người dùng giao việc thật đầu tiên trên Aiva cho chính Agent vừa cài (Agent đang Thử việc). Việc thật chạy bằng Agent đó và nộp bằng `finish_work` của việc đó; người dùng chấm Dùng ngay · Sửa nhẹ · Làm lại trên Aiva.
- Bước 8/9 (thử việc 3 việc thật đạt) và 9/9 (nhận chính thức) do người dùng làm trên Aiva; gói này không tự chạy lịch, không tự nhận chính thức.

## Nộp
Sau 7/9, gọi `finish_work` với đúng `run_id`, `fencing_token` của `begin_work`, `request_id` = "t1a-nop-" + 8 chữ số, `title` «Agent <tên> · bản <bản> · Thử việc», `summary` 1–3 câu (việc Agent gánh, kết quả vòng 1, việc thật đầu tiên mời giao), `status` "xong", `outputs`: `{kind:"team", title:"Trang Agent", url:<path của agent_arrive>}`. Không nói «đã lưu» khi Aiva chưa trả thành công.

## Luật khi nối Aiva
- Dữ liệu thử luôn gắn «TEST – GIẢ LẬP». Tin gửi ra ngoài (khách, đối tác) chỉ là bản nháp gắn [CHỜ DUYỆT].
- Không tự nhận «đã nghiệm thu», «đã cài», «Chính thức» khi Aiva chưa trả kết quả tương ứng.
- Mọi số giờ, số việc lấy từ số Aiva trả về, không tự cộng.

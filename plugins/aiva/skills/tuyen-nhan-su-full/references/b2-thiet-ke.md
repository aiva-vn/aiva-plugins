# B2 · Thiết kế MỘT Nhân sự (một lượt, một lần duyệt)

## 1 · Chấm việc (K1 A, rút gọn)
Chấm từng V theo 6 tiêu chí 1–5: (1) ra một tệp/khối gọi được tên (≥ 3 mới chọn) · (2) tần suất · (3) phút/lần · (4) khuôn ổn định · (5) đầu vào sẵn · (6) rủi ro sai thấp. Bảng `| Mã | Việc | 1 | 2 | 3 | 4 | 5 | 6 | Tổng/30 | Gắn MT/VĐ | Chọn |`.
**Bắt buộc loại hoặc gộp ít nhất 1 việc, mỗi việc một dòng lý do** (vd «V07 · đăng bài là thao tác tay của chủ → không làm Agent, Quy trình chỉ chuẩn bị sẵn»). Chọn hết = lỗi; `diem_hieu_qua.py` sẽ báo.

## 2 · Gom Agent
- 3–8 **Agent sắc**: mỗi Agent MỘT đầu ra gọi được tên (tệp, dòng bảng, trang). Hai Agent không trùng đầu ra.
- Rút **1–3 Quy trình** (Flow, gói `kind: flow`) khi các Agent nối thành chuỗi. Quy trình nối đầu ra Agent này vào đầu vào Agent kia theo hợp đồng, **không viết lại cách làm** của chúng; nó chỉ có: các bước, cách chuyển trường, cổng duyệt (người chọn/gửi số), cách kích hoạt (tay · lịch · đổi trạng thái), gói giao cuối. Mỗi Quy trình đặt mã F1…F3, slug `<tiền tố>-<việc>`.
- Cách rút: (a) chuỗi làm trọn 1 đầu ra từ 1 câu (luôn có nếu có chuỗi) · (b) nhịp lặp theo lịch có chỗ người chọn (vd tuần) · (c) vòng phản hồi sau khi đăng/giao (đo, học). Không có (b)/(c) thật thì 1 Quy trình là đủ. Không đặt Quy trình cho việc 1 Agent làm được.
- Mỗi Agent qua đủ 5 điều kiện K2 A3 (đầu ra cụ thể · đầu vào lấy được · chạy ≥ hằng tháng hoặc có kích hoạt rõ · tiết kiệm ≥ 30 phút/tháng hoặc gỡ 1 VĐ · trả lời được «không có thì mỗi tháng mất gì»).
- Vượt 8 Agent sắc → gộp, không xin ngoại lệ.
- **Agent lẻ gọi Agent lẻ:** được, nhưng chỉ khi hợp đồng ghi rõ ở cột «Gọi kèm» (vd V2 gọi V3 bản mini khi giao ≥ 2 video). Agent gọi kèm **mở SKILL.md của Agent kia và làm theo**, không chép quy trình. Chuỗi dài hơn 2 Agent → thành Quy trình.

## 3 · Hợp đồng vào/ra (bắt buộc, ghi bằng trường dữ liệu)
| Agent | Nhận (trường) | Trả (trường) | Ghi vào đâu | Agent kế | Gọi kèm |
|---|---|---|---|---|---|
Ví dụ: `V1 Ý tưởng` trả `{y_tuong, hook[3], diem_hook}` → dòng Lịch nội dung «Ý tưởng»; `V2 Kịch bản` nhận đúng `{y_tuong, hook}` đó.
Tên trường giống hệt giữa hai đầu. Hợp đồng ghi vào `references/hop-dong.md` của gói Nhân sự.

## 4 · Nguồn dùng chung (references/ của gói Nhân sự, không chép vào từng Agent)
- `ho-so-giong.md` — câu hay nói, chuyện thật, giọng, kênh (đọc từ bối cảnh `brand.voice`, `profile.business`; thiếu thì [CẦN BỔ SUNG]).
- `khuon-dau-ra.md` — khuôn đã duyệt ở B3.
- `danh-sach-cam.md` — câu sáo AI, bịa số/lời khen/case, quy ra tiền, tự vẽ logo/mặt người thật.
- `hop-dong.md` — bảng mục 3.
- `kho-tri-thuc.md` (khi vai cần nghiên cứu) — «nghiên cứu một lần, khai thác nhiều lần»: nguồn đã xác minh, trạng thái nguồn (đã xác minh · hãng công bố · sơ bộ · chưa đủ bằng chứng · trùng · mâu thuẫn · giả lập).
Agent trỏ tới bằng `references/chung/<tệp>` (dong_goi.py chép vào khi đóng gói).

## 5 · Điểm (K2 B) bằng mã
Định nghĩa (phút mỗi lần, trừ N):
- **M** phút người dùng làm tay hiện nay · **P** phút chuẩn bị dữ liệu cho AI · **A** phút giao việc + chờ AI chiếm thời gian người dùng · **Q** phút kiểm, sửa, hoàn tất (kể cả phần tay còn lại sau khi có Agent, vd vẫn phải ghép CapCut) · **N** lần/tháng (ngày = 22, tuần = 4, tháng = 1).
- Giờ ròng/tháng = (M − P − A − Q) × N ÷ 60, giữ cả số âm. P/A/Q tự ước lượng → [SUY LUẬN].
- **G** tác động MT/VĐ (1 không gắn · 3 phục vụ một · 5 gỡ VĐ lớn nhất) · **D** dễ triển khai (1 gom nhiều nơi · 3 cần chuẩn hoá · 5 sẵn) · **R** an toàn (1 sai lộ ra ngoài · 3 sai thấy khi duyệt · 5 sai vô hại).
- Một việc của người dùng chia cho 2 Agent → ghi cùng mã V ở cả hai kèm `ty_le` (vd 0.5/0.5); script tự chia, không chia phút bằng tay.
Ghi `thiet-ke/agent.json` (M-P-A-Q-N từng việc, G-D-R từng Agent, `viec_loai`) → `python3 scripts/diem_hieu_qua.py thiet-ke/agent.json thiet-ke` → **một** `thiet-ke/bang-so.json`. Mọi số giờ ở mọi lượt sau đọc từ tệp này. Giờ ghi «dự kiến». **Không có cột tiền.** Bảng chấm 6 tiêu chí ở mục 1 là nhận định, gắn [SUY LUẬN]; chỉ giờ và điểm hiệu quả lấy từ script.
Tệp thiết kế (`viec.json`, `agent.json`, `bang-so.json`, bản trình bày) để ở `<gói>/thiet-ke/` — không đóng vào gói cài.

## 6 · Thẻ Nhân sự (K2 D1) và tên Agent (K2 D2)
- Nhân sự: **họ tên đúng 2 chữ** (1 họ + 1 tên, vd «Phan Giá»), tên mang nghĩa gợi vai; chức danh; câu tính cách ≤ 10 chữ; màu; phòng (≤ 60 ký tự). Ảnh: nối Aiva → **để Aiva chọn** (không gửi avatar_key); không nối → chữ viết tắt.
- Agent: **họ của Nhân sự + tên việc 2 chữ** (vd họ Phan → «Phan Kịch Bản»). Phép thử 3 giây. Không tiếng Anh, không viết tắt. Dạng hiển thị: `V2 · Phan Kịch Bản – viết kịch bản quay được`.
- slug Agent: chữ thường ASCII, gạch nối, ≤ 64 ký tự, duy nhất (vd `video-kich-ban`).

## 7 · Trình bày một lượt
1. Bảng chấm + việc loại/gộp. 2. Bảng Agent (từ diem_hieu_qua) + hợp đồng. 3. Thẻ Nhân sự. 4. Nhịp vận hành (Hằng ngày → Thứ … → Khi phát sinh; ≤ 3 Agent cùng khung). 5. Bảng «việc gì → gọi Agent nào» kèm câu giao mẫu. 6. Sơ đồ ASCII trong khung code:
```
Sếp <họ tên> – <vị trí>
`-- <Nhân sự> – <chức danh>
    |-- F1 · <Quy trình> – <Agent → Agent → …>
    |-- V1 · <Agent> – <chức năng>
    `-- V8 · <Agent> – <chức năng>
```
Ghi `nhan-su.json` và bản nháp `SKILL.md` gốc (instruction Nhân sự) — cả hai theo `khuon-nhan-su.md`; cập nhật trạng thái Agent trong bảng của instruction ở cuối B4 và B5.
«👉 Gõ Y – Chạy quick win với F1 · Hoặc sửa tên/Agent/Quy trình/hợp đồng.»

## Cấm
Poster nhiều vòng (ảnh tuỳ chọn, tối đa 1 lần, sau B7). Tự vẽ mặt Sếp hay logo: có ảnh thật thì ghép nguyên ảnh bằng mã, không thì chữ viết tắt. Số giờ tính nhẩm.

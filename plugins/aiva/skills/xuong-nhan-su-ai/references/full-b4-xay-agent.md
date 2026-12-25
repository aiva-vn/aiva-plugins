# B4 · Xây sâu TẤT CẢ Agent (lô 2–3 Agent mỗi lượt)

Chuẩn độ sâu: A01 Đỗ Bản Tin (phiên MTKK) — DoD đo được, kiến trúc khâu rõ, khuôn đầu ra, bảng trạng thái nguồn khi có nguồn, tệp test thật, đáp án tách riêng. **Mọi Agent** đạt chuẩn này, không chỉ A01.

Thứ tự lô: Agent lẻ theo chiều chuỗi (đầu chuỗi trước), ★ ở lô cuối (khi hợp đồng các Agent lẻ đã chốt).
Hỏi người dùng chỉ khi thiếu thông tin làm đổi kết quả: 1–3 câu, có mặc định, gõ Y là dùng mặc định.

## Mỗi Agent ra đủ 6 thứ
1. **DoD 3–7 tiêu chí đo được** (kế thừa DoD gốc B3 phần liên quan). Không dùng «đẹp», «chuyên nghiệp».
2. **Prompt level Skill** = `agents/<slug>/SKILL.md` theo khuôn dưới; khu ĐIỀN VÀO ĐÂY ≤ 5 dòng; phần cố định điền kín bằng dữ liệu thật; chạy độc lập trong chat mới.
3. **Thiếu đầu vào và ngoại lệ**: dừng nêu đúng mục thiếu · dữ liệu lỗi báo đúng chỗ không sửa âm thầm · mơ hồ hỏi 1 câu có lựa chọn.
4. **Tệp đầu ra thật** đúng khuôn (assets/ nếu cần mẫu).
5. **2–4 câu giao việc mẫu** đúng nghề, đúng tên.
6. **Bộ test**: `python3 scripts/tao_test.py <gói> <mã>` rồi điền T01–T04, T06 (T05 sau cài). Đầu vào giả lập thật (ghi «TEST – GIẢ LẬP»), đáp án ở `tests/_dap-an/<mã>/T0x.json` với phép kiểm máy được (`co`, `khong_co`, `regex`, `dem`, `trich_tu` — xem `scripts/doi_chieu.py`). Không ghi chữ «đáp án» hay kết quả kỳ vọng trong tệp gửi tester.

Chia lô: n Agent sắc → lô 3 Agent theo chiều chuỗi; lô cuối luôn chứa ★ (vd 8 + ★ = 3 · 3 · 3). Ghi giờ bắt đầu/kết thúc từng lô vào sổ phiên.
Mỗi lượt xong lô: `python3 scripts/kiem_goi.py <gói> --ma V1,V2,V3` (lỗi của Agent trong lô = 0 mới sang lô kế); lô cuối chạy không `--ma` để kiểm cả gói. Hiện sổ phát triển (bảng ở `b7-chay-that.md`: Agent · Prompt · Nghiệm thu · Cài).

## Luật viết để máy kiểm không bắt nhầm
- Câu cấm viết dạng «không/cấm + hành động» trên cùng một dòng (vd «Không đổi số giờ sang doanh thu»); máy chặn bỏ qua câu có chữ phủ định đứng trước trong cùng dòng.
- Dấu «» chỉ dùng cho **lời trích nguyên văn** từ nguồn (bản ghi chữ, bình luận thật) — đáp án `trich_tu` đối chiếu mọi chuỗi trong «» với nguồn. Caption, hook tự viết thì không đặt trong «».
- Mục DoD mở đầu bằng tiêu đề `# TIÊU CHUẨN NGHIỆM THU (DoD)`; không lặp cụm này ở chỗ khác.

## Ghi vào Bảng có sẵn (Lịch nội dung, Phiếu quay…)
Trước khi ghi: tìm Bảng (`app.bang` khoá trước, rồi `search_pages`, chỉ nhận `kind: database`), `query_database` 1 dòng để biết **cột thật**. Chỉ ghi cột Bảng có; trường không có cột thì đưa vào thân dòng. Không thấy Bảng → **không tự dựng Bảng**, ghi nội dung vào trang kết quả và nói rõ «chưa thấy Bảng <tên>» trong phần giả định.

## Ảnh có chữ (bìa, carousel)
Chữ đặt bằng mã (Pillow) lên ảnh chụp thật hoặc nền; script tự tìm font có dấu tiếng Việt (Be Vietnam Pro, Noto Sans, DejaVu Sans theo thứ tự), thiếu cả ba thì dừng và báo. Không tự vẽ logo hay mặt người thật.

## Khuôn `agents/<slug>/SKILL.md`
**Tên Agent** (tiêu đề `#` và đầu `description`) chỉ là «Tên – chức năng». Không ghi số bản, «thuộc <Nhân sự>», trạng thái nghiệm thu hay BẢN THỬ vào tên: số bản ở `metadata.aiva.version`, nhân sự là quan hệ trong Aiva, trạng thái báo bằng `report_trial` sau khi chạy thử và Aiva hiện thành chip (L60-NT1).
```markdown
---
name: <slug>
description: "<Tên Agent> – <làm gì> từ <đầu vào>, ra <đầu ra>. Dùng khi <câu kích hoạt>."
metadata:
  aiva:
    version: "0.1.0"
    core:
      schema: aiva.core.v2
      uses_when: "<1 câu>"
      call_example: "@<Tên Agent> <câu giao mẫu>"
      context:
        reads: [<khoá đọc, vd profile.business, brand.voice>]
        writes: [<khoá ghi, có thể rỗng>]
      outputs: [<doc|sheet|…  — khai đủ theo công cụ Cầu gọi, ADR-038>]
    output:
      kind: page
      files: [<đuôi tệp gửi qua request_upload, vd srt, png>]
---

# <Tên Agent> – <chức năng>

## Kết quả và cách dùng
<đầu ra, ai dùng, ở đâu, khi nào — 3 dòng>

========== ĐIỀN VÀO ĐÂY (chỉ sửa phần này) ==========
📎 <tệp> – BẮT BUỘC/tùy chọn – <định dạng, trường tối thiểu>
✏️ <thông tin>: ______ (vd: …; mặc định: …)
===== KHÔNG CẦN SỬA GÌ TỪ ĐÂY TRỞ XUỐNG =====

# VAI TRÒ
# BỐI CẢNH            (điền kín: doanh nghiệp, người nhận, kênh, nguồn chung references/chung/…)
# MỤC TIÊU
# ĐẦU VÀO VÀ HỢP ĐỒNG (nhận trường gì từ Agent nào; trả trường gì cho Agent nào — đúng references/chung/hop-dong.md)
# QUY TRÌNH           (đánh số; bước 1 kiểm thiếu → dừng nêu đúng tên mục; bước 2 kiểm lỗi/trùng → báo, không sửa âm thầm; các bước nghiệp vụ cụ thể: đếm, ngưỡng, thứ tự)
# GHI VỀ AIVA         (khi nối Aiva: begin_work → công cụ ghi → finish_work khuôn …; không nối: xuất tệp + khối chép)
# ĐẦU RA              (loại tệp, tên tệp, cấu trúc, độ dài, 3–5 dòng chat)
# QUY TẮC             (không bịa; [CHỜ DUYỆT] với nội dung gửi khách; đọc references/chung/danh-sach-cam.md)
# TIÊU CHUẨN NGHIỆM THU (DoD)
- [ ] <tiêu chí đo được 1>
- [ ] …  (3–7 dòng)
Tự kiểm trước khi giao, báo mục đạt/chưa đạt; tự kiểm không thay người dùng duyệt.

## Câu giao việc mẫu
1. …
```

## Khuôn Agent ★ «Làm trọn …»
Chỉ có: (1) khi nào dùng; (2) bảng chuỗi `bước · Agent · nhận trường · trả trường · bỏ qua khi`; (3) **mở và làm theo SKILL.md của từng Agent lẻ** (`read_skill_file` khi nối Aiva; tệp Knowledge khi không nối) — không chép lại quy trình; (4) hỏi lại tối đa 1 câu cho cả chuỗi; (5) gói giao cuối + ghi về Aiva; (6) DoD của cả chuỗi. Dài quá 12.000 byte là dấu hiệu đang chép.

## Trạng thái (không trộn)
Đã tạo (v0.x có prompt + test) · Đã nghiệm thu (T01–T03 đạt qua tester độc lập + người dùng duyệt đúng bản) · Đã cài (công cụ Aiva trả thành công hoặc người dùng xác nhận). Prompt sửa → lên bản, mất trạng thái nghiệm thu cũ.

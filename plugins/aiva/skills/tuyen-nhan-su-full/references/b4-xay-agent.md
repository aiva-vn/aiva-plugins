# B4 · Xây sâu TẤT CẢ Agent (lô 2–3 Agent mỗi lượt)

Chuẩn độ sâu: A01 Đỗ Bản Tin (phiên MTKK) — DoD đo được, kiến trúc khâu rõ, khuôn đầu ra, bảng trạng thái nguồn khi có nguồn, tệp test thật, đáp án tách riêng. **Mọi Agent** đạt chuẩn này, không chỉ A01.

Thứ tự lô: Agent lẻ theo chiều chuỗi (đầu chuỗi trước), Quy trình ở lô cuối (khi hợp đồng các Agent lẻ đã chốt).
Hỏi người dùng chỉ khi thiếu thông tin làm đổi kết quả: 1–3 câu, có mặc định, gõ Y là dùng mặc định.

## Mỗi Agent ra đủ 6 thứ
1. **DoD 3–7 tiêu chí đo được** (kế thừa DoD gốc B3 phần liên quan). Không dùng «đẹp», «chuyên nghiệp».
2. **Prompt level Skill** = `agents/<slug>/SKILL.md` theo khuôn dưới; khu ĐIỀN VÀO ĐÂY ≤ 5 dòng; phần cố định điền kín bằng dữ liệu thật; chạy độc lập trong chat mới.
3. **Thiếu đầu vào và ngoại lệ**: dừng nêu đúng mục thiếu · dữ liệu lỗi báo đúng chỗ không sửa âm thầm · mơ hồ hỏi 1 câu có lựa chọn. Agent nào đọc chung một bảng dữ liệu thì kiểm **cùng một bộ luật cột** (ghi bộ luật một lần ở `references/hop-dong.md`, Agent trỏ tới), để lỗi một cột không lọt qua Agent này mà bị Agent kia bắt.
4b. **Mỗi loại kết quả một mục riêng + một trường json**: Agent chia người/việc thành nhiều nhóm thì mỗi nhóm có tiêu đề `##` riêng và nằm đúng một khoá json; không để một nhóm «ở nhờ» mục của nhóm khác.
4. **Tệp đầu ra thật** đúng khuôn (assets/ nếu cần mẫu).
5. **2–4 câu giao việc mẫu** đúng nghề, đúng tên.
6. **Bộ test**: `python3 scripts/tao_test.py <gói> <mã>` rồi điền T01–T04, T06 và viết sẵn `giao-viec.md` của T05 (việc thật của doanh nghiệp, chạy sau cài; máy kiểm đòi có tệp này). Đầu vào giả lập thật (ghi «TEST – GIẢ LẬP»), đáp án ở `tests/_dap-an/<mã>/T0x.json` với phép kiểm máy được (`co`, `khong_co`, `regex`, `dem`, `trich_tu` — xem `scripts/doi_chieu.py`). Không ghi chữ «đáp án» hay kết quả kỳ vọng trong tệp gửi tester.

Chia lô: n Agent sắc → lô 3 Agent theo chiều chuỗi; lô cuối chứa các Quy trình (vd 8 Agent + 3 Quy trình = 3 · 3 · 2 + F1–F3). Ghi giờ bắt đầu/kết thúc từng lô vào sổ phiên.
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

## Hợp đồng trong frontmatter Agent (bắt buộc khi gói có Quy trình)
`metadata.aiva.kind: skill` và `metadata.aiva.hop_dong: {nhan: [...], tra: [...], gui_ngoai: false}` — tên trường đúng `references/hop-dong.md`, mảng ghi `"ten[]"` (có ngoặc kép). `kiem_flow.py` đối chiếu Quy trình với khối này.

## Khuôn Quy trình (Flow) · `flows/<slug>/`
Hai tệp. **`flow.json`** (máy đọc, đúng lõi chung `aiva.flow.v1` — ADR-049, schema chép ở `scripts/aiva-flow-v1.schema.json`; trường ngoài schema là trượt):
- `slug`, `ten`, `che_do[]` (`lien_mach` · `bang_chuyen`), `kich_hoat[]`: `tay` · `lich` {cron, tz} · `trang_thai` {bang, cot, gia_tri} · `ket_qua` · `tep`.
- `dau_vao[]` = {`khoa`, `kieu`, `bat_buoc` | `mac_dinh_tu`, `mo_ta`}. Giá trị mặc định viết trong `mo_ta` («mặc định 5»), không có trường `mac_dinh`.
- `buoc[]` Agent = {`ma`, `agent`, `ten`, `sau[]`, `cho`, `lap_theo`, `nhan` {trường: `$flow.x` | `$<ma>.y` | `$<ma>.y[]` | `$item` | hằng}, `tra[]`, `ban_giao` {noi, bang, trang_thai}, `gui_ra_ngoai`, `cho_truoc` {phut}, `khi_loi`}. Khoá sẵn: `$flow.ngay`, `$flow.dong`, `$flow.ket_qua`, `$flow.tep`.
- `buoc[]` duyệt = {`ma`, `loai: duyet`, `ten`, `sau[]`, `hoi`, `chon_tu`, `toi_da`, `het_han`, `khi_het_han` (`chon_diem_cao_nhat` | `dung`)}; trả `chon[]` (hoặc `dong_y`).
- `dau_ra` {tieu_de, gom[]}; `gioi_han` {buoc_toi_da, lap_toi_da, phut_toi_da}; `phu_thuoc[]`.
**Rẽ nhánh:** lõi `aiva.flow.v1` chưa có bước điều kiện. Không tự thêm trường. Cách làm: Agent đứng trước trả rõ trường quyết định (vd `can_dat_lich: true/false`); Agent đứng sau ghi trong SKILL.md «trường đó false → trả «Bỏ qua: <lý do>» và dừng», để chạy theo từng bước và chạy liền mạch ra cùng kết quả. Ghi KẸT lõi Flow trong sổ phát triển.
Khuôn trung tính: `references/vi-du.flow.json` (đã qua máy kiểm lõi); viết mới cho đúng việc của Nhân sự đang tuyển, không chép Quy trình của Nhân sự có sẵn. Chạy `python3 scripts/kiem_flow.py <gói>` — lỗi = 0 mới qua.
**`SKILL.md`** (orchestrator, `metadata.aiva.kind: flow`, `flow: flow.json`, ≤ 12.000 byte) chỉ có: (1) khi nào dùng; (2) bảng bước `bước · ai · nhận · trả · ghi chú`; (3) **mở và làm theo SKILL.md của từng Agent lẻ** (`read_skill_file` khi nối Aiva — slug trong Kho có thể mang tiền tố không gian `ws-…-<slug>`, tìm bằng `search_skills` trước khi đọc; tệp Knowledge khi không nối) — không chép lại quy trình; (4) cổng duyệt: lựa chọn có sẵn trong câu giao việc → dùng, không hỏi; «tùy em» → theo `khi_het_han`, ghi Giả định; hỏi tối đa 1 câu cho cả Quy trình; (5) GHI VỀ AIVA hai chế độ — **băng chuyền** (Aiva giao từng bước, đọc «Đầu vào từ bước trước» trong phong bì) và **liền mạch** (gọi tay: một `begin_work` → một `finish_work` gom) + nhánh không nối; (6) DoD của cả Quy trình. Dài quá 12.000 byte là dấu hiệu đang chép. Test: `tests/F<n>/T01–T03` (+ T05 sau cài; thêm T04 khi có cổng duyệt để thử «tùy em»).

## Trạng thái (không trộn)
Đã tạo (v0.x có prompt + test) · Đã nghiệm thu (T01–T03 đạt qua tester độc lập + người dùng duyệt đúng bản) · Đã cài (công cụ Aiva trả thành công hoặc người dùng xác nhận). Prompt sửa → lên bản, mất trạng thái nghiệm thu cũ.

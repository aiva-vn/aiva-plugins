# B6 · Đóng gói và cài

## 1 · Máy kiểm rồi đóng gói
```
python3 scripts/kiem_goi.py <gói>          # phải "dat": true
python3 scripts/xuat_staff.py <gói>        # <key>.staff.json, chuẩn aiva.staff.v1 — phải "dat": true
python3 scripts/dong_goi.py <gói> <ra>     # ZIP, Instruction-*.txt, knowledge/, import/, create_team.json, bao-cao-dong-goi.md
```
Cấu trúc gói Nhân sự:
```
<slug-nhan-su>/
  SKILL.md            instruction mỏng (khuon-nhan-su.md), 1.200–2.500 ký tự
  <key>.staff.json    bản khai trọn Nhân sự (aiva.staff.v1) cho 5 mục trên aiva.vn
  nhan-su.json        tên, chức danh, phòng, tính cách, màu, agents[{ma, slug, ten, loai}], flows[{ma, slug, ten, buoc, kich_hoat}], viec_dau
  agents/<slug>/      SKILL.md + references/ + assets/ + scripts/ riêng của Agent
  flows/<slug>/       SKILL.md điều phối + flow.json của từng Quy trình
  references/         nguồn chung (ho-so-giong, khuon-dau-ra, danh-sach-cam, hop-dong, kho-tri-thuc)
  tests/<mã>/T0x/     đầu vào test (gửi tester)
  tests/_dap-an/      đáp án (KHÔNG gửi tester, KHÔNG vào ZIP)
```

## 2 · Cài vào Aiva (khi có công cụ Cầu)
1. **Nhập từng Agent và Quy trình**: với mỗi tệp `import/<slug>.json` gọi `import_skill` (cách 1, trọn tệp; Quy trình mang theo `flow.json`). Mỗi Agent là một kỹ năng riêng trong Kho (tệp agents/ lồng trong một gói không thành kỹ năng riêng). Ghi lại `slug` + phiên bản Aiva trả. Slug Kho thường mang tiền tố không gian (vd `ws-9d2e2c15-<slug>`): chạy lại `python3 scripts/dong_goi.py <gói> <ra> --tien-to ws-9d2e2c15-` để `create_team.json` dùng đúng slug Kho.
2. **Tuyển người**: `create_team` với `create_team.json`: staff đúng 1 người, `agents[].package` = slug vừa nhập, `first_task` = việc đầu tiên. Không gửi `avatar_key`.
   - `source`: `tuyen-nhan-su-full` (nguồn đã đăng ký của lệnh Tuyển 1 Nhân sự full, SP-124 · 124-K1; mặc định của `dong_goi.py`). Aiva từ chối nguồn → ghi KẸT, không tự vá lõi.
   - `skipped_agents` có dòng → báo từng Agent và lý do; gắn bù bằng `install_package` (slug, staff_id) khi người dùng đồng ý.
   - `agents[]` = Agent sắc rồi Quy trình (tổng ≤ 12, trần lõi). Máy chủ giới hạn ít hơn → tạo với Agent của việc đầu + F1, gắn phần còn lại bằng `install_package`.
   - Lõi chưa có `kind: flow` (FLOW-0212): Quy trình cài như gói thường và chạy liền mạch; băng chuyền, lịch và cổng duyệt tự động bật khi lõi lên — ghi KẸT, không tự vá.
   - Dự phòng khi `import_skill` lỗi: `agents[].skill_md` = trọn SKILL.md (≤ 58.000 byte), báo Agent đó thiếu tệp kèm.
3. Báo: tên · số Agent · link `path` · `org_chart_path`. Không nói «đã cài» khi công cụ chưa trả thành công.

## 3 · Không nối Aiva
Giao: ZIP · `knowledge/*-Knowledge.md` từng Agent · `Instruction-*.txt` · hướng dẫn:
- **Custom GPT**: Tạo → Cấu hình. Tên «<Họ tên> – <Chức danh>». Instructions: dán Instruction-*.txt. Knowledge: mọi tệp Knowledge.md. Bật Code Interpreter. Conversation starters: 1 câu giao mẫu mỗi Agent.
- **Project ChatGPT / Claude**: tạo Project cùng tên, dán instruction, tải các Knowledge.md (Claude: nhập ZIP nếu hỗ trợ Skills).
- Sau cài chạy lại T01 từng Agent; kiểm dòng ký tên; kiểm nhật ký.
Cài xong và chạy đúng là hai trạng thái riêng; chỉ ghi «đã cài» khi người dùng xác nhận.

## 4 · Bản ChatGPT của chính plugin này
Instructions = thân SKILL.md của plugin (≤ 8.000 ký tự). Knowledge = `references/*.md` + `scripts/*.py`. Không cần Image Generation, không cần Aiva: B1–B4 chạy bằng Code Interpreter (scripts), B5 theo nhánh «chat mới».

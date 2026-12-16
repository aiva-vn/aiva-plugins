# B6 · Đóng gói và cài

## 1 · Máy kiểm rồi đóng gói
```
python3 scripts/kiem_goi.py <gói>          # phải "dat": true
python3 scripts/dong_goi.py <gói> <ra> --source tuyen-nhan-su-full     # ZIP, Instruction-*.txt, knowledge/, import/, create_team.json, bao-cao-dong-goi.md
```
Cấu trúc gói Nhân sự:
```
<slug-nhan-su>/
  SKILL.md            instruction mỏng (khuon-nhan-su.md), 1.200–2.500 ký tự
  nhan-su.json        tên, chức danh, phòng, tính cách, màu, agents[{ma, slug, ten, loai}], viec_dau
  agents/<slug>/      SKILL.md + references/ + assets/ + scripts/ riêng của Agent
  references/         nguồn chung (ho-so-giong, khuon-dau-ra, danh-sach-cam, hop-dong, kho-tri-thuc)
  tests/<mã>/T0x/     đầu vào test (gửi tester)
  tests/_dap-an/      đáp án (KHÔNG gửi tester, KHÔNG vào ZIP)
```

## 2 · Cài vào Aiva (khi có công cụ Cầu)
1. **Nhập từng Agent**: với mỗi tệp `import/<slug>.json` gọi `import_skill` (cách 1, trọn tệp). Mỗi Agent là một kỹ năng riêng trong Kho (tệp agents/ lồng trong một gói không thành kỹ năng riêng). Ghi lại `slug` + phiên bản Aiva trả.
2. **Tuyển người**: `create_team` với `create_team.json`: staff đúng 1 người, `agents[].package` = slug vừa nhập, `first_task` = việc đầu tiên. Không gửi `avatar_key`.
   - `source`: `tuyen-nhan-su-full` (nguồn đã đăng ký của lệnh Tuyển 1 Nhân sự full; chạy `dong_goi.py` với `--source tuyen-nhan-su-full`, mặc định của script là nguồn Tuyển đội). Không tự vá lõi; Aiva từ chối nguồn thì ghi KẸT.
   - Nhân sự làm nội dung hoặc video (chức danh, phòng hoặc Agent lo viết bài, lịch đăng, kịch bản, dựng video) → đóng gói thêm `--shared-board mau-bang-content-planner` để `create_team.json` có `plan.shared_boards` = `["mau-bang-content-planner"]` (Bảng «Lịch nội dung» chung của không gian). Nhân sự khác → không thêm.
   - `skipped_agents` có dòng → báo từng Agent và lý do; gắn bù bằng `install_package` (slug, staff_id) khi người dùng đồng ý.
   - Máy chủ giới hạn số Agent → tạo với ★ + Agent đầu, gắn phần còn lại bằng `install_package`.
   - Dự phòng khi `import_skill` lỗi: `agents[].skill_md` = trọn SKILL.md (≤ 58.000 byte), báo Agent đó thiếu tệp kèm.
3. Báo: tên · số Agent · link `path` · `org_chart_path` · có `shared_boards` thì thêm dòng «Lịch nội dung: <link>» (link = `shared_boards[].path` ghép địa chỉ Aiva). Không nói «đã cài» khi công cụ chưa trả thành công.

## 3 · Không nối Aiva
Giao: ZIP · `knowledge/*-Knowledge.md` từng Agent · `Instruction-*.txt` · hướng dẫn:
- **Custom GPT**: Tạo → Cấu hình. Tên «<Họ tên> – <Chức danh>». Instructions: dán Instruction-*.txt. Knowledge: mọi tệp Knowledge.md. Bật Code Interpreter. Conversation starters: 1 câu giao mẫu mỗi Agent.
- **Project ChatGPT / Claude**: tạo Project cùng tên, dán instruction, tải các Knowledge.md (Claude: nhập ZIP nếu hỗ trợ Skills).
- Sau cài chạy lại T01 từng Agent; kiểm dòng ký tên; kiểm nhật ký.
Cài xong và chạy đúng là hai trạng thái riêng; chỉ ghi «đã cài» khi người dùng xác nhận.

## 4 · Bản ChatGPT của chính plugin này
Instructions = thân SKILL.md của plugin (≤ 8.000 ký tự). Knowledge = `references/*.md` + `scripts/*.py`. Không cần Image Generation, không cần Aiva: B1–B4 chạy bằng Code Interpreter (scripts), B5 theo nhánh «chat mới».

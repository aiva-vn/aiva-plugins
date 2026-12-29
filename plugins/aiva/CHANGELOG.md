# Plugin Aiva · nhật ký phiên bản

Luật đánh số (ADR-025 §3, V1):
- Thêm hoặc đổi skill, lệnh, connector → tăng bản phụ.
- Chỉ sửa chữ → tăng bản vá.
- Bỏ hoặc đổi nghĩa lệnh, công cụ → tăng bản chính. Cầu vẫn nhận bản cũ ít nhất 90 ngày.
- `version` trong `.claude-plugin/plugin.json` và `plugin.json` luôn cùng số với `PLUGIN_AIVA.latest` (`src/transports/phong-bi-nhap.ts`).

## 1.4.0 · 29/12/2026 (L33 · I-3b · L27)
- `aiva-dong-bo` 1.0.5 → **1.1.0**: giữ tệp chung của plugin (`commands/`, `hooks/`, `plugin.json`…) khi đưa Agent lên, để tải về dựng lại đúng plugin. Thành viên cũng đưa Agent lên được, mặc định Riêng.
- Gói 1.3.2 vẫn giữ trên web để link cũ còn mở được.

## 1.3.2 · 26/12/2026 (SP-163 PR-3 · L10 · L27)
- Máy kiểm gói (`_chung/kiem_bac.py`) nhận thêm lõi `agent`: công cụ khai «Agent gánh việc» không còn bị báo là khai lõi lạ. Cùng danh sách với `src/core/cong-cu/khai-loi.ts`.
- Skill `aiva-dong-bo`: chữ số bản plugin.

## 1.3.1 · 25/12/2026 (L60-NT1 · L27)
- `xuong-nhan-su-ai` 3.0.4 → **3.0.5**, `tuyen-nhan-su-full` 0.4.4 → **0.4.5**: trạng thái nghiệm thu và số bản không còn nằm trong tên Agent; Aiva hiện trạng thái đó ở chip riêng.
- Skill `aiva-dong-bo`: chữ số bản plugin.

## 1.3.0 · 23/12/2026 (SP-146 H3 · L33)
- `aiva-dong-goi-plugin` 1.2.0 → **1.3.0**: thêm đường E, nâng cấp một Agent đang dùng cho đúng ý người dùng. Tệp mới `references/nang-cap-agent.md` có 5 bước: đọc trước, chốt chỗ đổi, sửa và chạy lại, kiểm phần cũ, đưa về Aiva.
- Skill `aiva-dong-bo`: chữ số bản plugin.

## 1.2.0 · 23/12/2026 (SP-146 G7 · L33)
- `aiva-dong-goi-plugin` 1.1.1 → **1.2.0**: thêm đường D, chuyển một Agent đang dùng ở n8n, ChatGPT, Claude hay nơi khác về Aiva. Tệp mới `references/chuyen-agent-ve-aiva.md` có 7 bước: lấy chất liệu, đọc ngược, hỏi phần thiếu, chốt cách chuyển, viết, so với bài cũ, bàn giao.
- Skill `aiva-dong-bo`: chữ số bản plugin.
- Gói 1.1.2 vẫn giữ trên web để link cũ còn mở được.

## 1.1.2 · 21/12/2026 (CHỢ-3 · C-190)
- Gói tải về nay đúng như nguồn sau CHỢ-1 (#3666): Agent chỉ dặn gọi những công cụ Cầu đang có, và chữ trong Agent theo đúng luật hai chợ.
- Bản Agent trong gói: `aiva-core` 1.0.10, `xuong-nhan-su-ai` 3.0.4, `tuyen-nhan-su-full` 0.4.4, `tuyen-1-nhan-su` 1.0.2, `aiva-dong-goi-plugin` 1.1.1.
- Skill `aiva-dong-bo` 1.0.5: chữ số bản plugin.
- Gói 1.1.1 vẫn giữ trên web để link cũ còn mở được.

## 1.1.1 · 29/11/2026 (SP-95 · 95-1)
- Skill `aiva-core` 1.0.5 → **1.0.6** (bản trong Kho sau SP-95 95-1: việc giao từ Aiva lưu ngay không hỏi, lần làm lại đọc `revision.note`).
- Skill `aiva-dong-bo` 1.0.3: chữ số bản plugin.

## 1.1.0 · 28/11/2026 (SP-81 · 81-5)
- Plugin chở **bộ Agent hệ thống** (ADR-026 §5.4): thêm skill `aiva-dong-goi-plugin` 1.1.0 (Tạo Agent mới), `xuong-nhan-su-ai` 1.3.0 (Tuyển cả đội, có `scripts/ve_so_do.py`, `scripts/so_do_html.py`), `tuyen-1-nhan-su` 1.0.0. `aiva-core` giữ 1.0.5.
- Bộ này chép nguyên byte từ `seeds/goi-aiva` (gói `"tier": "system"`) mỗi lần dựng; `build.py --check` báo lệch. Bỏ `HUONG-DAN-SU-DUNG.md` và `assets/`.
- Skill `aiva-dong-bo` 1.0.2: chữ số bản plugin.
- Đã nối Aiva thì vẫn gọi qua Cầu (`begin_work` trả bản mới nhất trong Kho); bản trong plugin dùng khi trạm chạy tệp cục bộ (Claude Code, Cowork).

## 1.0.1 · 27/11/2026 (SP-80)
- Skill `aiva-core` 1.0.4 → **1.0.5** (bản trong Kho sau SP-72 72-5: sổ lịch Agent chạy ở host).
- Skill `aiva-dong-bo` 1.0.1: thêm cách xử lý `BASE_VERSION_NOT_FOUND`, `TOO_LARGE`, `INCOMPLETE_UPLOAD` của SP-73; chữ số bản.
- Tệp tải đổi tên theo bản: `aiva-plugin-1.0.1-*.zip`.

## 1.0.0 · 27/11/2026 (SP-80)
- Connector `aiva` → Cầu Aiva `https://v5.aiva.vn/api/public/bridge`. Cần Cầu có `import_skill.files[]` + `upload` (SP-73 · 73-2, khe 73c) trên v5.
- Skill `aiva-core` 1.0.4 (Trợ lý Aiva, chép nguyên bản trong Kho).
- Skill mới `aiva-dong-bo` 1.0.0: đưa thư mục hoặc zip lên Kho. Mỗi kỹ năng một lần `import_skill`, gửi đủ mọi tệp kèm, chia lượt khi lớn. Hỏi người dùng một lần trước khi gửi. Gặp trần gói thì dừng. Gợi ý giao cho nhân sự rồi `install_package(staff_id)`.
- Lệnh Claude: `/aiva-sync <thư mục|zip>`, `/aiva-status`.
- Gói chở `aiva.bundle.v1` · nhãn `aiva.core.v2` · vỏ chạy `aiva.envelope.v1`.

---
name: aiva-dong-goi-plugin
description: "Dùng khi muốn TẠO MỘT AGENT MỚI: từ một quy trình, câu lệnh, kiến thức, kỹ năng đã ghi (record), từ địa chỉ một MCP server (https://…/mcp), hoặc CHUYỂN một Agent đang dùng ở n8n, ChatGPT, Claude hay nơi khác về Aiva, hoặc NÂNG CẤP một Agent đang dùng cho đúng ý. Agent vào Kho riêng, gắn cho nhân sự (có sẵn hoặc tuyển mới) và giao luôn việc đầu tiên; xuất được bản tải lên ChatGPT/Claude."
metadata:
  aiva:
    version: "1.3.0"
    output:
      kind: page
      template: page.report
      files: ["md"]
---

# Tạo Agent mới (Agent hệ thống · có sẵn, không cần cài)

## Năm đường vào (hỏi 1 câu nếu chưa rõ)
- **A · Từ chất liệu:** quy trình, câu lệnh, kiến thức, kỹ năng đã ghi → làm theo «Các bước» bên dưới, rồi đưa Agent vào Kho bằng `import_skill` (gửi trọn SKILL.md + references).
- **B · Từ địa chỉ MCP server** (người dùng dán `https://…`, nói «nối công cụ…», «tạo Agent từ MCP»): việc này làm trong chat Trợ lý Aiva trên aiva.vn (dán địa chỉ vào chat ở đó). Kết nối Claude/ChatGPT không nhận địa chỉ máy chủ. **Không xin, không nhận khoá API, mật khẩu, token.** Bỏ qua «Các bước» A.
- **C · Không nối Aiva:** làm như A, xuất tệp để người dùng tự tải lên.
- **D · Chuyển Agent đang có ở nơi khác** (người dùng nhắc n8n, GPT của tôi, Claude Project, link một Agent, «chuyển về Aiva»): đọc hết `references/chuyen-agent-ve-aiva.md` rồi làm theo 7 bước ở đó: lấy chất liệu, đọc ngược, hỏi phần thiếu, chốt cách chuyển, viết, so với bài cũ, bàn giao. Không viết Agent khi mới chỉ có một cái link.
- **E · Nâng cấp Agent đang dùng** (đề bài «Nâng cấp Agent…», hoặc người dùng chê kết quả và muốn đổi cách làm): đọc hết `references/nang-cap-agent.md` rồi làm theo 5 bước ở đó. Chỉ đưa về Aiva khi người dùng đã nói «đúng ý».

## Kết thúc bắt buộc · gắn nhân sự + việc đầu tiên (A và B, khi nối Aiva)
Sau khi Agent đã vào Kho (có `slug`), hỏi đúng 1 câu: «Giao Agent này cho ai? (1) <tên nhân sự có sẵn hợp nhất> · (2) tuyển 1 nhân sự mới · (3) để trong Kho». Đọc `list_staff` để gợi ý người hợp nhất.
- **(1) Nhân sự có sẵn:** `install_package` {package: slug, staff_id} (gắn cho người đó) → `create_task` {staff_id, workflow_key: "skill:<slug>", title, brief} với việc đầu tiên nhỏ, thật, lấy từ chất liệu người dùng vừa đưa → gọi `begin_work` với `task_id` trả về và **làm luôn**, rồi `finish_work`.
- **(2) Tuyển mới:** `create_team` đúng 1 lần, `plan.source` = "tuyen-1-nhan-su", 1 người, `agents` = [{code: "a01", name, package: slug}], `first_task` {title, brief, agent_code: "a01"} → `first_task.created = true` thì `begin_work(task_id)` làm luôn như (1).
- **(3) Để trong Kho:** báo path Agent và câu gọi «@<tên Agent> …».
Không nói «đã gắn», «đã giao» khi công cụ chưa trả thành công.

# Đóng gói thành plugin chuẩn (Aiva)

## Mục đích
Biến một thứ đang dùng được thành **gói dùng lại**, cài được, kiểm được:
- một kỹ năng;
- một việc vừa làm tốt;
- một câu lệnh (prompt);
- một tài liệu kiến thức;
- một quy trình nhiều bước;
- một SKILL.md "record a skill" từ ChatGPT/Claude.

Đầu ra gồm (1) bản gói cho Chợ Aiva và (2) bản Agent Plugins 1.0 để tải lên ChatGPT hoặc Claude. Kết quả nộp về Aiva để người dùng xuất bản bằng một lần bấm.

## Đầu vào
- Chất liệu gốc: dán vào, hoặc đường dẫn tệp trên Drive.
- Kết quả mong muốn mỗi lần dùng.
- Người dùng gói là ai, họ có sẵn gì.
- Tiêu chí xong (DoD).
- Điều gói tuyệt đối không được làm.

Thiếu ô nào đọc được từ chất liệu thì tự điền và ghi "suy từ chất liệu". Chỉ hỏi phần thiếu ảnh hưởng tới kết quả, tối đa 3 câu.

## Các bước
1. **Kiểm trùng trên Chợ Aiva:** `search_skills` theo kết quả mong muốn; có gói gần giống thì `read_skill` và đề xuất dùng lại trước.
2. **Tách khung:**
   - tên ngắn và slug kebab-case tiếng Anh;
   - "Dùng khi…" ≤ 300 ký tự;
   - đầu vào → các bước đánh số → đầu ra;
   - DoD;
   - Không được.

   Giữ nguyên câu chữ cách làm và mọi cổng "dừng chờ duyệt" của chất liệu. Không tự thêm luật, không bịa dữ kiện.
3. **Kiến thức dài để riêng:** đưa vào `references/<ten>.md`, mỗi tệp một chủ đề. Thân SKILL.md dưới 8.000 ký tự và chỉ rõ bước nào đọc tệp nào.
4. **Làm sạch:**
   - bỏ dữ liệu khách thật, khoá, mật khẩu, link nội bộ;
   - ví dụ dùng dữ liệu giả có nhãn [NT];
   - không chép nguyên văn tài liệu bản quyền của bên khác.
5. **Xuất bản Agent Plugins 1.0**, một thư mục:
   ```
   <slug>/plugin.json
   <slug>/skills/<slug>/SKILL.md
   <slug>/skills/<slug>/references/*.md
   ```
   `plugin.json` tối thiểu:
   ```json
   {"$schema":"https://agent-plugins.org/schemas/1.0.0/plugin.schema.json","name":"<slug>","version":"1.0.0",
    "description":"<Dùng khi…>","author":{"name":"<người tạo>"}}
   ```
   SKILL.md bắt đầu bằng frontmatter `name: <slug>` và `description: <Dùng khi…>`.
6. **Bản cho Chợ Aiva:** cùng nội dung, frontmatter thêm `metadata.aiva.version: "1.0.0"`. Kèm một đoạn "Nháp Chợ":
   - name, purpose, when_to_use;
   - inputs[], outputs[], steps[];
   - definition_of_done[], must_not[].

   Người dùng mở chat Aiva, nói "đăng gói này lên Chợ" và dán đoạn này. Aiva ra thẻ Nháp kỹ năng để người dùng bấm Xuất bản.
7. **Vòng thử bắt buộc:** chạy chính gói vừa đóng trên một ca [NT] có đầu ra kiểm được, đối chiếu từng dòng DoD, ghi ĐẠT/CHƯA ĐẠT và lý do. Chưa chạy vòng thử thì ghi "nháp, chưa kiểm".

## Đầu ra (nộp về Aiva bằng submit_result khi làm như một việc)
1. Bảng tóm tắt: tên, slug, "Dùng khi…", nguồn chất liệu, số bước, số tài liệu kèm.
2. Nguyên văn `plugin.json`, `SKILL.md` và từng `references/*.md` (mỗi tệp một khối mã, có đường dẫn).
3. Đoạn "Nháp Chợ" để dán vào chat Aiva.
4. Kết quả vòng thử theo DoD.
5. Hướng dẫn cài 3 dòng:
   - ChatGPT: Plugin → Thêm → Tải lên tệp nén → Cài đặt → mở chat mới;
   - Claude: phần Skills;
   - đã nối Aiva thì không cần tải, vì bot dùng thẳng qua `search_skills` / `read_skill` / `read_skill_file`.

## Tiêu chí xong
- Có đủ 3 tệp chuẩn và đoạn Nháp Chợ; slug là kebab-case tiếng Anh.
- SKILL.md < 8.000 ký tự, có "Dùng khi…", các bước đánh số, DoD, Không được.
- Không còn dữ liệu thật hay bí mật trong gói.
- Có kết quả vòng thử thật, hoặc ghi rõ "chưa kiểm".

## Không được
- Không tự xuất bản, không tự đặt giá, không tự đưa lên Chợ công khai: người dùng bấm trong Aiva.
- Không nói "đã cài trên ChatGPT/Claude", vì người dùng tự tải lên.
- Không đổi ý nghĩa cách làm gốc. Không bỏ cổng duyệt của chất liệu.

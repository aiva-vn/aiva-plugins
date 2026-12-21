# Plugin Aiva 1.1.2

Một gói cài vào Claude hoặc ChatGPT. Plugin nối trợ lý với không gian Aiva. Khi người dùng nói «đưa thư mục này lên Aiva», plugin đưa cả bộ skill/Agent vào Kho riêng: đủ tài liệu kèm, đóng phong bì chuẩn Aiva, có gợi ý giao cho nhân sự AI.

## Cài
| Trạm | Cách cài |
|---|---|
| Claude Code · Cowork | `/plugin marketplace add aiva-vn/aiva-plugins`, rồi `/plugin install aiva@aiva-plugins`. Bản mới tự cập nhật qua marketplace. Chưa có marketplace thì giải nén `aiva-plugin-1.1.2-claude.zip` rồi `/plugin install` từ thư mục `aiva/` |
| Claude (web/desktop) | Settings › Connectors › Add custom connector › URL `https://aiva.vn/api/public/bridge`. Sau đó Settings › Capabilities › Skills › tải `aiva-plugin-1.1.2-skill-aiva-dong-bo.zip` |
| ChatGPT | Nối connector Aiva theo hướng dẫn ở aiva.vn › Cài đặt › Kết nối. Sau đó Plugin › Thêm › tải `aiva-plugin-1.1.2-chatgpt.zip` |

Kiểm sau khi cài:
- Claude: gõ `/aiva-status`;
- ChatGPT: nói «Aiva ơi, kiểm plugin».

## Dùng
- Claude: `/aiva-sync ~/skills`, hoặc «Aiva ơi, đồng bộ thư mục ~/skills lên Kho».
- ChatGPT: kéo `skills.zip` vào chat rồi nói «đưa lên Aiva».

## Bên trong
- Bộ **Agent hệ thống** (ADR-026), chép nguyên từ `seeds/goi-aiva` bằng `build.py`, không sửa tay ở đây:
  - `skills/aiva-core`: Trợ lý Aiva. Định tuyến `@Agent`, Chợ, lưu kết quả.
  - `skills/aiva-dong-goi-plugin`: Tạo Agent mới (từ chất liệu hoặc địa chỉ MCP server), gắn nhân sự + việc đầu tiên.
  - `skills/xuong-nhan-su-ai`: Tuyển cả đội nhân sự AI, kèm `scripts/ve_so_do.py` vẽ sơ đồ tổ chức.
  - `skills/tuyen-1-nhan-su`: Tuyển 1 nhân sự AI và giao luôn việc đầu tiên.
- `skills/aiva-dong-bo`: đồng bộ thư mục/zip. Bảng nhận dạng ở `references/nhan-dien.md`, nhãn phong bì ở `references/dong-nhan.md`.
- `commands/`: `/aiva-sync`, `/aiva-status`. Chỉ dùng trên Claude.
- `.mcp.json`: connector `aiva`.

Nguồn ở repo `aiva-vn/aiva-fresh-foundation`, thư mục `plugins/aiva/`. Bản dựng tạo bằng `python3 -I scripts/plugin-aiva/build.py`. Thiết kế: ADR-025.

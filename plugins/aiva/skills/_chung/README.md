# `_chung` · công cụ dùng chung cho plugin hệ thống Aiva

## `kiem_bac.py` · máy kiểm bậc đóng gói G0–G4 (ADR-056 §2 · L33 S0-4)

Một bản Python cho mọi plugin hệ thống chạy trên host (Claude, ChatGPT, Codex, máy CEO):
`aiva-dong-bo`, `aiva-dong-goi-plugin`, `xuong-nhan-su-ai`, `tuyen-nhan-su-full`, `tuyen-1-nhan-su`.
Chỉ dùng thư viện chuẩn Python 3.8+. Không gọi mạng, không đọc tệp nhị phân, không chạy mã trong gói.

```bash
python3 -I kiem_bac.py <thu_muc|tep.zip|ca.json> [--dich G0..G4] [--json] [--manifest tep.json]
```

| Mã thoát | Nghĩa |
|---|---|
| 0 | Đạt: mọi mã có bậc ≤ `--dich` mà bản này kiểm được đều qua |
| 1 | Còn thiếu: xem `thieu` (`sua: "nguoi"` là việc của người viết gói) |
| 2 | Đầu vào hỏng: không có `SKILL.md` ở gốc, không mở được zip, quá 25 MB hoặc quá 200 tệp |

`--json` in đúng khuôn ADR-056 §2.2, giống hệt bản TS:
`{ bac, dich, thieu: [{ma, bac, tep?, dong?, sua, goi_y}], tu_sua: [{ma, tep}], can_may_chu? }`.

### Ba bản, một luật, một bộ ca

| Bản | Tệp | Dùng ở |
|---|---|---|
| TS | `src/features/goi/bac.ts` (S0-2) | xem trước ở màn «Thêm Agent», Cầu |
| SQL | `aiva_private.goi_bac` (S0-3) | nguồn quyết định khi nộp Chợ; G3–G4 cần dữ liệu L27 |
| Python | `plugins/aiva/skills/_chung/kiem_bac.py` (tệp này) | plugin trên host, trước khi đưa gói lên |

- Bộ ca chung: `docs/ke-hoach/luong/L33/ca-bac/*.json`. Bài kiểm `scripts/test_kiem_bac.py` chạy cả thư mục, ca K-1 trên `skill-goc/`, và so các hằng chép sang đây với mã TS. Sửa luật ở TS mà quên tệp này thì bài kiểm đỏ.
- Bản Python và bản TS dừng ở G2. Đích G3/G4 trả `can_may_chu: true`: phần kết quả mẫu, phép thử, giá, Publisher chỉ máy chủ kiểm được.
- Cách đọc gói:
  - Thư mục hoặc zip có `SKILL.md` ở gốc. Zip có đúng một thư mục gốc thì máy tự bỏ tiền tố đó.
  - Tệp có đuôi chữ (`.md .txt .json .yaml .yml .csv .py .sh .js .ts .html .css .xml .svg`) được đọc dạng UTF-8; tệp khác coi là nhị phân.
  - Thư mục rác (`__pycache__`, `.git`, `node_modules`) ghi **một** dòng `<đường>/` trong `tu_sua`, không đi vào trong. Đường nhập ở máy chủ đưa từng tệp vào TS/SQL, nên `tu_sua` của cùng một gói ở host và ở máy chủ khác hình dạng; bậc và tập mã vẫn trùng.
  - Zip hỏng (sai CRC, mục mã hoá, kiểu nén lạ) là đầu vào hỏng: mã 2.
  - `--manifest` khai `metadata.aiva` dạng JSON, ví dụ `core.uses` là mảng đối tượng. Khối khai trong manifest thắng khối khai trong frontmatter.

### Chưa làm ở bản này (S7)
Hai bản cũ `xuong-nhan-su-ai/scripts/kiem_goi.py` và `tuyen-nhan-su-full/scripts/kiem_goi.py` vẫn giữ nguyên. S7 sẽ cho các plugin trỏ về tệp này rồi bỏ hai bản cũ.

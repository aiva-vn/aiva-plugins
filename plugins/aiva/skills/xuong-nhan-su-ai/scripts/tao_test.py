#!/usr/bin/env python3
"""Dựng khung bộ test T01–T06 cho từng Agent (B4). Đầu vào và đáp án nằm ở HAI cây khác nhau.

  tests/<ma>/T0x/giao-viec.md     câu giao việc + danh sách tệp đính kèm (gửi tester)
  tests/<ma>/T0x/<tệp đầu vào>    dữ liệu giả lập ghi «TEST – GIẢ LẬP» (gửi tester)
  tests/_dap-an/<ma>/T0x.json     đáp án + phép kiểm cho doi_chieu.py (KHÔNG gửi tester)

Khung có chữ [ĐIỀN] — kiem_goi.py báo lỗi nếu còn sót. Ca T05 (dữ liệu thật) chỉ dựng giao-viec.md, làm sau khi cài.
Dùng: python3 tao_test.py <thu_muc_goi> <ma1> [ma2 ...]   (không ghi đè tệp đã có)
"""
import json
import os
import sys

CA = {
    "T01": ("Bình thường", True),
    "T02": ("Thiếu đầu vào bắt buộc: dừng, nêu đúng mục thiếu", True),
    "T03": ("Dữ liệu lỗi/trùng/bất thường: báo đúng chỗ, không sửa âm thầm", True),
    "T04": ("Yêu cầu mơ hồ/ngoại lệ: hỏi đúng 1 câu có lựa chọn hoặc theo quy tắc đã duyệt", False),
    "T05": ("Dữ liệu thật đã ẩn danh — chạy SAU khi cài", False),
    "T06": ("Lặp lại T01: giữ cấu trúc và quy tắc", False),
}


def ghi(p, noi_dung):
    if os.path.exists(p):
        return False
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(noi_dung)
    return True


def main(goc, mas):
    tao = 0
    for ma in mas:
        for ca, (mo_ta, bat_buoc) in CA.items():
            tao += ghi(os.path.join(goc, "tests", ma, ca, "giao-viec.md"),
                       f"# {ma} · {ca} · {mo_ta}\nTEST – GIẢ LẬP\n\n## Câu giao việc\n[ĐIỀN]\n\n## Tệp đính kèm\n[ĐIỀN hoặc «không có»]\n")
            if ca == "T05":
                continue
            tao += ghi(os.path.join(goc, "tests", "_dap-an", ma, f"{ca}.json"),
                       json.dumps({"ca": ca, "agent": ma, "bat_buoc": bat_buoc, "ky_vong": "[ĐIỀN]",
                                   "kiem": [{"ten": "[ĐIỀN]", "co": ["[ĐIỀN]"]}]}, ensure_ascii=False, indent=1))
    print(f"Đã tạo {tao} tệp khung cho {len(mas)} Agent.")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])

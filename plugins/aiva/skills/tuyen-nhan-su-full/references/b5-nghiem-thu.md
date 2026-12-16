# B5 · Nghiệm thu bằng tester độc lập

Tester **không thấy lịch sử thiết kế**, không thấy đáp án. Chỉ nhận: SKILL.md của Agent (+ references/chung nếu Agent trỏ tới) và thư mục `tests/<mã>/T0x/`.

## Chọn tester theo nơi chạy
| Nơi chạy | Tester |
|---|---|
| Claude có tác nhân phụ (Agent/Task) | mỗi Agent một tác nhân phụ, chạy song song; prompt tester dưới đây |
| Claude/ChatGPT không có tác nhân phụ | hướng dẫn người dùng mở **chat mới** cho từng ca (K5 B2), dán prompt tester, đính tệp; quay lại dán kết quả |
| Nối Aiva | sau cài: giao chính Agent đó việc T01 trên Aiva (`begin_work` với `package`) để có bằng chứng trên Aiva |

## Prompt tester (dán nguyên, thay <…>)
```
Bạn là tester độc lập. Bạn KHÔNG phải người viết Agent này.
Dưới đây là SKILL.md của Agent <tên> và các tệp nguồn chung nó trỏ tới. Hãy đóng vai đúng Agent đó và thực hiện từng ca test như một người dùng thật giao việc: đọc giao-viec.md của ca, dùng đúng tệp đính kèm của ca (không dùng tệp của ca khác), làm theo SKILL.md, ra đầu ra đầy đủ.
Không tự sửa SKILL.md. Không đoán đáp án. Không nối công cụ ngoài (coi như KHÔNG nối Aiva: dùng nhánh «không nối» của SKILL.md).
Với mỗi ca, ghi đầu ra vào tệp ket-qua/<mã>/<ca>.md (nguyên văn như gửi người dùng, kể cả câu hỏi lại nếu Agent dừng).
Cuối cùng ghi ket-qua/<mã>/nhan-xet.md: mỗi ca 1–3 dòng — chỗ SKILL.md mơ hồ, chỗ phải tự đoán.
```

## Đối chiếu (người thiết kế làm, không phải tester)
`python3 scripts/doi_chieu_tat_ca.py <gói> <ket_qua>` → bảng Agent × ca (từng ca: `doi_chieu.py tests/_dap-an/<mã>/<ca>.json ket-qua/<mã>/<ca>.md --goc <gói>`). Tester ghi tệp tạo ra thành `<ca>-<tên tệp>`, không dán lại vào `<ca>.md` (đếm trùng). Đọc thêm đầu ra để chấm phần máy không đo (giọng, độ dùng được) và ghi rõ là đánh giá của người thiết kế.

## Báo cáo K5 B2 (mỗi Agent một khối)
```
Agent: <mã · tên>   Phiên bản prompt: v0.x   Môi trường test: <tác nhân phụ Claude / chat mới ChatGPT / Aiva>
T01: Đạt/Không đạt – bằng chứng: <tệp ket-qua + kết quả doi_chieu>
T02: … T03: … T04: … T05: Chưa chạy (sau cài) · T06: …
Lỗi cần sửa: …
Kết luận người dùng: DUYỆT / CHƯA DUYỆT
```
Mỗi **Quy trình** có tester riêng chạy T01–T03 ở chế độ liền mạch (tester nhận SKILL.md + flow.json của Quy trình và SKILL.md các Agent nó gọi); báo cáo ghi từng Agent lẻ được gọi đúng thứ tự, trường truyền đúng hợp đồng, cổng duyệt hỏi ≤ 1 câu.

## Lỗi
Ca trượt → đọc đầu ra trước khi sửa: phân rõ **lỗi Agent** (sửa SKILL.md) hay **lỗi đáp án** (phép kiểm bắt nhầm, vd chữ cấm trùng tiêu đề hợp lệ, đếm trùng khi tệp bị dán lại) — lỗi đáp án thì sửa đáp án, chấm lại, ghi rõ «lỗi đáp án» trong báo cáo; không sửa Agent để chiều đáp án sai.
Sửa **đúng đoạn** gây lỗi, tăng v0.2, chạy lại ca lỗi + ca bị ảnh hưởng (tester mới). Agent dùng chung một tệp nguồn chung vừa sửa → chạy lại ca có liên quan của các Agent đó. Quy trình gọi Agent lẻ vừa lên bản → chạy lại Quy trình đó. Giữ lỗi cũ trong sổ, không xoá.
Ghi **ĐÃ NGHIỆM THU vX** chỉ khi: T01–T03 đạt (bằng chứng doi_chieu) + người dùng duyệt đúng bản. T05 (dữ liệu thật) chạy sau cài, ghi riêng.

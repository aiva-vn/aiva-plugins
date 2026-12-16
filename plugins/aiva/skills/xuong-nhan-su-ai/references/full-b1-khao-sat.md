# B1 · Khảo sát MỘT vai (tối đa 5 câu, mỗi lượt đúng 1 câu)

Mục tiêu: đủ dữ liệu để thiết kế một Nhân sự. Không hỏi lại điều bối cảnh đã có (B0): hiện «Câu x/5 · Mình đã có: <1 dòng> — gõ OK hoặc sửa».

## Khuôn mỗi câu
```
Câu x/5 · <tên câu>
<1 dòng vì sao hỏi>
Chọn nhanh: [chip] [chip] [chip] … (gõ số chip, hoặc gõ câu của bạn)
Mặc định nếu gõ Y: <giá trị mặc định>
```
Chip lấy theo nghề ở bảng dưới; nghề chưa có thì tự sinh 6–12 chip điển hình, ghi [SUY LUẬN]. Y = nhận mặc định. «bỏ qua» = suy luận theo vai, gắn [SUY LUẬN].

## 5 câu
1. **Bạn · vai cần tuyển · ai nhận kết quả.** Mặc định: chủ doanh nghiệp tự nhận.
2. **Việc của vai · tần suất · phút/lần.** Mỗi việc một dòng `tên · ngày|tuần|tháng|phát sinh · phút`. Mặc định: 5–8 việc chip của nghề với phút điển hình [SUY LUẬN].
   → Ngay sau câu 2: ghi `viec.json` và chạy `scripts/kiem_gio.py viec.json`. In bảng giờ/tháng.
   - Có cờ `VUOT_SUC` (tổng > 176 giờ/tháng) hoặc `NGHI_VAN`: hỏi **đúng 1 câu** trước khi đi tiếp: «Tổng <x> giờ/tháng, bằng <y>% sức một người. <Vxx> <phút> phút mỗi ngày có đúng không? Gõ số phút đúng, hoặc Y để giữ.» Sửa xong chạy lại script. Không chấm điểm trên số chưa xác nhận.
3. **Đầu ra muốn có sẵn mỗi ngày/tuần · mẫu đã từng duyệt.** Mời đính kèm 1 mẫu. Không có → B3 tạo nguyên mẫu.
4. **Điểm nghẽn · công cụ** (kể cả công cụ ngoài: Google Flow, CapCut, Canva, Excel, Zalo…). Mặc định: chip nghẽn của nghề.
5. **Ràng buộc:** giọng, kênh, dữ liệu được dùng, điều cấm, bảo mật. Mặc định: giọng gần gũi, không bịa số, nội dung gửi khách chờ duyệt.

Sau câu 5: hồ sơ gọn — bảng V01… (từ kiem_gio), MT1…, VĐ1…, ràng buộc. «👉 Gõ Y – Thiết kế Nhân sự · Hoặc sửa dòng cần sửa.»

## Chip theo nghề (mặc định, chỉnh theo người dùng)
| Nghề | Việc (câu 2) | Đầu ra (câu 3) | Nghẽn/công cụ (câu 4) |
|---|---|---|---|
| Video ngắn | lên ý tưởng · viết kịch bản · lên phiếu quay · dựng · phụ đề · ảnh bìa · cắt livestream · xem số | kịch bản quay được · phụ đề .srt · bìa · lịch tuần | trống ý tưởng · gõ phụ đề tay · quay thiếu cảnh · CapCut · Google Flow · điện thoại |
| Content | kế hoạch 30 ngày · săn ý tưởng · viết bài · biên tập · làm ảnh/carousel · đo và tái chế | bài đăng được ngay · lịch 30 ngày · carousel | sáng không biết viết gì · AI viết nhạt · Canva · Facebook |
| Bán hàng | báo giá · theo dõi khách · nhắc chốt · báo cáo doanh số | báo giá · danh sách gọi lại · báo cáo tuần | quên follow-up · Excel · Zalo · CRM |
| Kế toán | nhập chứng từ · đối chiếu công nợ · bảng lương · báo cáo thuế | bảng đối chiếu · phiếu lương | số lệch · Excel · phần mềm kế toán |
| Chăm sóc khách | trả lời tin · tổng hợp phản hồi · cảm ơn sau mua · xử lý khiếu nại | mẫu trả lời · báo cáo phản hồi | trả lời chậm · Zalo OA · Messenger |
| Kiểm nghiệm / chất lượng | soạn SOP · hồ sơ audit · báo cáo kết quả · đào tạo nội bộ | SOP · checklist audit · báo cáo | hồ sơ dồn cuối kỳ · Word · Excel · LIMS |
| Đào tạo / nghiên cứu | nghiên cứu nguồn · soạn giáo trình · làm slide · viết bài · tư vấn | bản tin nghiên cứu · giáo trình · slide | nguồn rời rạc · Google Drive · NotebookLM |

## Luật
- Mỗi lượt 1 câu. Trả lời quá chung → hỏi thêm đúng 1 câu có gợi ý.
- Số giờ chỉ đến từ `kiem_gio.py`. Không tự cộng nhẩm, không đổi số giữa các lượt.
- Không hỏi lương, giá giờ công, doanh thu để quy ra tiền.

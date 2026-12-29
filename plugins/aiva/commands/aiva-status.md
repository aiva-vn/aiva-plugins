---
description: Xem bản Plugin Aiva, bản Cầu, không gian và đội đang nối
---

Gọi công cụ `start` của Aiva, rồi in đúng 3 dòng:

```
Plugin Aiva <bản> · <«mới nhất» nếu start.plugin.latest = <bản>, không thì «có bản <latest>: <download.claude>»>
Cầu Aiva <start.versions.bridge> · phong bì <start.versions.core> / <start.versions.envelope>
Không gian: <tên> (<vai của người dùng nếu có>) · <số nhân sự> nhân sự · <số việc chờ> việc chờ
```

- <bản> là số ở câu «Plugin Aiva **x.y.z**» đầu skill `aiva-dong-bo`.
- Không có công cụ Aiva → in «Chưa nối Aiva: thêm connector Aiva (https://aiva.vn/api/public/bridge) rồi mở chat mới».
- `start.plugin.min` lớn hơn 1.0.0 → thêm dòng «Bản này đã cũ, cần cập nhật».
- `start` chưa có `plugin` hay `versions` (Cầu trước SP-80) → in «chưa báo» ở chỗ thiếu, không đoán.

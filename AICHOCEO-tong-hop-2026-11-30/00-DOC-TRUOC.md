# AI cho CEO · Gói tổng hợp 30/11/2026

Gói gồm ba phần: design system, bộ mascot đã chốt (AD duyệt 15 dáng ngày 30/11) và gói test cho Học Viện đã cập nhật mascot.
Tài sản nội bộ của Bluebolt: chỉ dùng nội bộ để test, không chia sẻ ra ngoài.

| Thư mục | Là gì |
|---|---|
| `01-design-system/` | Bản sao design system "AI for CEO" (https://claude.ai/artifact/34T9ZxUf3dyARfMqakJZhL), lấy ngày 30/11: `README.md`, `bo-cuc.md`, `chuyen-dong.md`, `am-thanh.md`, `tokens.json`, `design-system.json`, 22 thành phần (`components/<Tên>/README.md` và `preview.html`, mở bằng trình duyệt), bộ icon (`assets/Icons/icon-sets.json`), 6 ảnh minh họa, mascot chuẩn. |
| `02-mascot/` | Mọi thứ về mascot: bản chuẩn, character sheet v1 (đính kèm cho AI) và v2 (bản xem đầy đủ), spec và prompt tiếng Anh, guideline PDF, 15 sơ đồ dáng, 15 dáng đã duyệt (nền trong suốt), xoay 4 hướng, 5 biểu cảm, tờ duyệt, ảnh gốc từ ChatGPT, script tách nền và chuẩn hóa. Đọc `02-mascot/DOC-TRUOC.md`. |
| `03-goi-hoc-vien/` | Gói test Học Viện bản mới nhất: hệ thống (skill, luật, gu, mascot), kit 0.7.2+mac2 có sẵn 15 dáng mascot, bộ test Mac. Đọc `03-goi-hoc-vien/00-DOC-TRUOC.md`. |

## Mascot: tình trạng 30/11

- AD duyệt tờ duyệt `02-mascot/mascot-duyet-pose-2026-11-30.png`: 15 dáng P02–P16, xoay 4 hướng (T1), 5 biểu cảm (T2).
- P07 "khoan đã": AD giữ bản hiện tại. Tay giơ cao nên đọc như gọi chú ý hơn là bảo dừng; dùng cho lời "khoan đã", "chú ý này".
- Trong kit gọi bằng `mascot('ms', 'pose-05-hoi', 'pose-02-chi-phai', w=…)`; bảng dáng và lúc dùng ở `03-goi-hoc-vien/02-kit/aichoceo-kit/assets/characters/README.md`.
- Tạo dáng mới: theo `02-mascot/DOC-TRUOC.md` (ChatGPT, Image 1 = master, Image 2 = sheet v1, Image 3 = sơ đồ dáng, prompt trong `mascot-spec-for-ai.txt`), gửi ảnh để chấm, tách nền, rồi AD duyệt.
- Guideline bản sống (có thể sửa): https://claude.ai/artifact/QLpe7jdYQFexbf1jGvdnpu. File PDF trong gói là bản xuất ngày 30/11.

## Không có trong gói

- 6 chân dung (`portrait-ceo.svg`, `developer`, `fashion`, `fnb`, `marketer`, `operator`): vẫn nằm trong design system, mã asset ở `03-goi-hoc-vien/02-kit/aichoceo-kit/assets/ds-assets.json`, lấy từng file khi cần.
- Các tư thế mascot cũ của Bài 2 (F01, F05, F37, F52, F54): lệch bản chuẩn, không dùng nữa.

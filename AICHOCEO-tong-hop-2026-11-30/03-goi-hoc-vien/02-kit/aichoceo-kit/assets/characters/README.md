# Nhân vật và ảnh minh họa

**Mascot (chốt 30/11/2026):** `mascot-hero-t.png` là bản chuẩn (cùng ảnh với `01-he-thong/mascot/mascot-master.png`).
15 dáng AD duyệt 30/11 nằm sẵn ở đây, gọi bằng `mascot(id, 'pose-NN-<tên>')`, đổi dáng giữa câu bằng tham số thứ ba và `swap`:

| Tên gọi | Dùng khi lời nói |
|---|---|
| `pose-02-chi-phai` / `pose-03-chi-trai` | chỉ sang thứ ở bên phải / bên trái mascot |
| `pose-04-moi-xem` | mời xem một màn, một kết quả |
| `pose-05-hoi` | đặt câu hỏi, gãi đầu |
| `pose-06-suy-ngam` | cân nhắc, nghĩ |
| `pose-07-khoan-da` | gọi chú ý, "khoan đã" (AD giữ bản hiện tại, tay giơ cao nên đọc như vẫy gọi) |
| `pose-08-y-tuong` | nảy ra ý tưởng |
| `pose-09-dua-checklist` / `pose-10-tich-checklist` | đưa danh sách / tích từng mục |
| `pose-11-giao-nhiem-vu` | giao việc |
| `pose-12-an-mung` | xong việc, kết quả tốt |
| `pose-13-dong-y` | đồng ý, xác nhận |
| `pose-14-lo-ngai` | rủi ro, lỗi có thể có |
| `pose-15-bay-len` | vào khung, chuyển chặng |
| `pose-16-lang-nghe` | lắng nghe CEO, nhận yêu cầu |

Khung 2048 vuông, cùng `w` thì dáng mới to hơn `hero-t` khoảng 7%. Không lật ngang (chữ S ngược). Dáng mới tạo theo
`01-he-thong/mascot/` (spec cho AI tạo hình), AD duyệt rồi mới chép vào đây và thêm dòng `BULBS` trong `parts.py`.
Các tư thế cũ của Bài 2 (F01, F05, F37, F52, F54) lệch bản chuẩn ở bóng đèn, số tia và ống tay: không dùng.

Chân dung và ảnh minh họa vẫn nằm trong design system AI for CEO
(https://claude.ai/artifact/34T9ZxUf3dyARfMqakJZhL), mã asset ở `assets/ds-assets.json`.

Cần file nào thì lấy đúng file đó (mỗi file một lần gọi, file mascot khoảng 1,5 MB):

1. Artifact `read`, `url` = design system, `path` = mã asset (vd `b30d34adc132f51f58c58c7a0e91506b` cho `portrait-ceo.svg`).
2. Kết quả báo đã lưu file `<mã>.svg` hoặc `<mã>.png`: chép sang `$K/assets/characters/<tên trong ds-assets.json>`
   (ảnh minh họa: chép vào thư mục bài rồi dùng `img_card(đường dẫn, …)`).

Tên `parts.py` dùng:
- `mascot(id, 'pose-05-hoi', 'pose-02-chi-phai')` → `mascot-pose-05-hoi.png`, `mascot-pose-02-chi-phai.png` (`hero-t` là tư thế đứng chung).
- `ceo(u, 'ceo')` → `portrait-ceo.svg`; thẻ chân dung khác: `developer`, `fashion`, `fnb`, `marketer`, `operator`.
  Từ 0.5.0 chân dung diễn bằng rig lưới, ảnh nhúng thẳng vào trang nên không cần preload. Diễn: `act(u, t, beats)` (README của kit).

Luật: mascot không hiện mờ dần (chui lên từ mép dưới), lơ lửng ngang tầm thứ nó nói tới, không đặt trên nền xanh dương;
CEO đứng trên đường đất 940 px, lúc đứng yên chỉ thở và chớp mắt thưa, mỗi cảnh tối đa một hai nhịp diễn gắn với chữ.
Còn thiếu: CEO toàn thân, CEO nữ (design system, mục Chưa chốt).

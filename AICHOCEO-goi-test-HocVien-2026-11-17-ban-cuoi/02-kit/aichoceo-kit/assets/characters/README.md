# Nhân vật và ảnh minh họa

Kit không chép mascot, chân dung, ảnh minh họa: bản chính nằm trong design system AI for CEO
(https://claude.ai/artifact/34T9ZxUf3dyARfMqakJZhL), mã asset ở `assets/ds-assets.json`.

Cần file nào thì lấy đúng file đó (mỗi file một lần gọi, file mascot khoảng 1,5 MB):

1. Artifact `read`, `url` = design system, `path` = mã asset (vd `b30d34adc132f51f58c58c7a0e91506b` cho `portrait-ceo.svg`).
2. Kết quả báo đã lưu file `<mã>.svg` hoặc `<mã>.png`: chép sang `$K/assets/characters/<tên trong ds-assets.json>`
   (ảnh minh họa: chép vào thư mục bài rồi dùng `img_card(đường dẫn, …)`).

Tên `parts.py` dùng:
- `mascot(id, 'F01a', 'F01b')` → `mascot-F01a.png`, `mascot-F01b.png` (tư thế của Bài 2; `hero-t` là tư thế đứng chung).
- `ceo(u, 'ceo')` → `portrait-ceo.svg`; thẻ chân dung khác: `developer`, `fashion`, `fnb`, `marketer`, `operator`.
  Từ 0.5.0 chân dung diễn bằng rig lưới, ảnh nhúng thẳng vào trang nên không cần preload. Diễn: `act(u, t, beats)` (README của kit).

Luật: mascot không hiện mờ dần (chui lên từ mép dưới), lơ lửng ngang tầm thứ nó nói tới, không đặt trên nền xanh dương;
CEO đứng trên đường đất 940 px, lúc đứng yên chỉ thở và chớp mắt thưa, mỗi cảnh tối đa một hai nhịp diễn gắn với chữ.
Còn thiếu: CEO toàn thân, CEO nữ (design system, mục Chưa chốt).

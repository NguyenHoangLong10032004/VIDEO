# DanhDauLoi

Đánh dấu chỗ AI có thể sai: vòng mực đậm tự vẽ quanh đúng con số hay cụm chữ có thể sai, icon cảnh báo `warning` nảy bên cạnh, rồi một dòng lý do. Không dùng màu riêng cho lỗi, vì màu nhấn không gắn nghĩa cố định (AD chốt 04/11, duyệt trên prototype cùng ngày).

**Phần cấu thành:**
- **Vòng:** nét 4 px `ink`, đầu tròn, vẽ tay hơi lệch (đầu và cuối nét không khép kín), ôm sát chỗ cần đánh dấu.
- **Icon cảnh báo** `warning` 48 px (`icon-min`): tam giác bo góc tông sáng, chấm than tông đậm. Bộ xanh khi lỗi nằm trong sản phẩm của AI; bộ màu nhấn khi lỗi nằm trong tài liệu của doanh nghiệp.
- **Dòng lý do:** 32 px 500 `ink-70`, ngay dưới dòng có lỗi, bắt đầu bằng "Có thể sai:".

**Chuyển động:** vòng tự vẽ 0,45 giây; icon nảy sau 0,35 giây (lò xo nảy); dòng lý do vào kiểu A sau 0,45 giây.

**Tiếng:** `loi` (gõ trầm, nghẹt) đúng lúc vòng bắt đầu vẽ.

**Kit 0.7.1:** `danh_dau_loi(pid, gia_tri, ly_do)`; JS `danhDauLoi(pid, t, lúc)`.

**Người dùng cung cấp:** con số hay cụm chữ có thể sai, lý do ngắn.

**Không:** gạch đỏ, nền đỏ, rung lắc cả thẻ; đánh dấu quá một chỗ mỗi thẻ.

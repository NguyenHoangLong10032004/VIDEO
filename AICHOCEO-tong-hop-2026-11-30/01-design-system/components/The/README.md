# The

Thẻ là khối chứa mọi nội dung trên khung: nền `card` trắng tự nổi khỏi `ground`, không đổ bóng, góc `radius-card`.

**Bốn trạng thái:**
- **Thẻ chính:** viền `stroke-main` (6 px) màu `accent`. Mỗi khung chỉ một thẻ chính, là thứ lời đọc đang nói tới.
- **Thẻ phụ:** viền `stroke-secondary` (3 px) màu `line`.
- **Chưa tới:** viền 3 px nét đứt `line`; số và chữ `ink-45`.
- **Mờ lùi:** viền giữ `line`; chỉ chữ và icon mờ xuống `opacity-dim` (45%).

**Người dùng cung cấp:** nội dung (tiêu đề 28–34 px, icon từ bộ Icons, dòng chữ hoặc thanh mực 14% thay chữ), bề rộng theo lưới.

**Không:** đổ bóng; gradient; viền màu cho thẻ phụ; nhiều thẻ chính cùng lúc. Ảnh trong thẻ tràn hết phần thẻ dành cho nó, bo theo thẻ.

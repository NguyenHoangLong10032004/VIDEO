# LuongViec

Luồng việc kể một quy trình AI tự làm: thẻ mục tiêu → chấm AI → các bước tỏa ra rồi gộp lại → kết quả, khung "Phạm vi được cho phép" bao ngoài khi lời đọc nhắc tới.

**Phần cấu thành:**
- **Thẻ mục tiêu:** thứ của doanh nghiệp, viền 6 px `accent`, góc `radius-goal` (32 px), icon `flag` màu nhấn, nhãn "Mục tiêu" `ink-45`.
- **Dây:** 3 px `ink-45`, góc bo 32 px; chấm dữ liệu `primary` 18 px chạy trước, dây vẽ theo sau nó, camera theo sau chấm.
- **Thẻ bước:** 500 × 112 px, góc `radius-step` (28 px), icon bộ xanh 56 px, chữ `card-text` (32 px, 600). Đang làm: viền `accent` và chấm AI nhỏ bên phải. Xong: chữ đổi thì ("Soạn 12 email" → "Đã soạn 12 email") và dấu tích thay cho chấm.
- **Kết quả:** nút tròn có chấm AI → dấu tích → nở thành viên thuốc ("Đã gửi 12 email").
- **Khung Phạm vi:** 6 px `accent`, góc `radius-scope` (48 px), tự vẽ từ góc trên trái; nhãn tô `accent` treo trên cạnh trên.

**Chuyển động:** mỗi lúc một chặng; camera đứng yên khi thẻ đang vào hay đổi trạng thái, chỉ đi giữa hai chặng (luật 11, 16); thẻ quét vào từ trái, mép trước mờ rồi nét trong 10 khung (luật 18); kết thúc bằng khoảnh khắc "xong" rồi dừng ít nhất 1 giây (luật 17). Lùi camera ở cuối mà chữ vẫn từ 32 px (`body-min`; trước 04/11: 28 px).

**Tách và gộp (04/11, AD chọn shader):** chấm AI nảy ra các bước, các bước gom lại rồi nở thành viên thuốc kết quả, bằng gộp mềm: các hình chảy liền thành một khối thay vì chồng lên nhau, và bản viền giữ một nét 3 px chạy liền quanh cả khối, không có nét cắt nhau (luật 20). Kit 0.7.0: `goo_gl`.

**Dùng cho:** 2–3 khung quy trình mỗi bài (Bài 2: F33, F34); khung khác chỉ dùng chuyển động nhỏ.

**Người dùng cung cấp:** mục tiêu, 2–4 bước (icon, chữ hiện tại, chữ thì quá khứ), kết quả, có khung Phạm vi hay không.

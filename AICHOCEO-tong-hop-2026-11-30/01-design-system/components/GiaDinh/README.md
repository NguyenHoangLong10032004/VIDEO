# GiaDinh

Ô giả định đánh dấu một dòng trong kết quả của AI là giả định chứ không phải sự thật đã kiểm (nhịp 4, minh chứng). AD duyệt 04/11 trên prototype.

**Phần cấu thành:** dòng chữ giữ nguyên cỡ của thẻ (32 px 600 `ink`); quanh dòng là ô viền nét đứt 3 px `ink-45`, góc 20 px, lề 16 px trên dưới, 20 px hai bên; nhãn "Giả định" 32 px 600 `ink-70` đặt trên cạnh trên bên trái, nền `card` để cắt nét viền.

**Chuyển động:** viền quét vào từ trái (0,45 giây), rồi nhãn nảy lên (lò xo nảy) sau 0,25 giây. Không làm nổi chữ của dòng.

**Tiếng:** im lặng.

**Kit 0.7.1:** `gia_dinh(pid, html)`; JS `giaDinh(pid, t, lúc)`.

**Người dùng cung cấp:** câu giả định (ngắn, một dòng).

**Không:** dùng màu riêng cho giả định; gộp giả định với lỗi có thể có trên cùng một dòng.

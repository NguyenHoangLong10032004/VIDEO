# KiemChung

Nhịp CEO kiểm chứng (nhịp 4): kết quả của AI chưa đi tiếp cho tới khi người kiểm xong. AD duyệt 04/11 trên prototype.

**Trình tự:**
1. Kết quả của AI đứng yên trước CEO, chưa có dây đi tiếp.
2. CEO nhìn sang thẻ (nhịp `nhin`), dải đọc chậm quét trên thẻ (hiệu ứng đọc, khoảng 1,6 giây: người đọc chậm, khác AI quét nửa giây).
3. CEO gật (nhịp `gat`).
4. Dấu tích 76 px tô `accent` đóng lên góc trên phải của thẻ, 0,25 giây sau cú gật (lò xo nảy).
5. Dây mới (3 px `ink-45`) vẽ sang bước sau, chấm dữ liệu chạy trước, 0,8 giây sau cú gật; tên bước sau hiện ở cuối dây.

**Tiếng:** `dau_tich` khi dấu tích đóng (người kiểm chứng: gõ gỗ ấm, khác chuông của AI); `chuyen_chang` khi dữ liệu đi tiếp.

**Kit 0.7.1:** `dau_dong(pid, size=76)` đặt ở góc thẻ; JS `kiemChung(t, {nguoi, nhin, gat, doc, dai, dau, cham, day})`.

**Người dùng cung cấp:** thẻ kết quả, CEO (thẻ chân dung hay CEO đứng), bước sau.

**Không:** cho kết quả đi tiếp trước khi có dấu tích; dùng chuông của AI cho dấu tích này.

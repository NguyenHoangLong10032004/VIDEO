# CuaCuon

Cổng cửa cuốn là hình của nhịp phán đoán (nhịp 5): mỗi mục cần soát (giá trị, giới hạn, điều kiện…) là một khung cửa cuốn trên con đường của phương án. AD chọn 04/11 trong bốn kiểu cổng, thay thẻ phán đoán ba cột.

**Phần cấu thành:**
- **Khung cửa:** rộng 170 px, cao 200 px. Hộp cuốn trên cùng cao 40 px, góc 12 px, tô `ink-45`. Hai ray 10 px `ink-45` hai bên. Tấm cửa giữa hai ray tô `card`, nan ngang 3 px `line` cách nhau 20 px, thanh đáy 10 px `ink-45`.
- **Tên mục:** trên hộp cuốn, 34 px 700, `ink-45`; sang `ink` đúng lúc giọng đọc tới mục đó. Mục đầu qua được có dấu tích 44 px cạnh tên.
- **Chữ của mục:** dưới chân cửa, 32 px 600 `ink-70`, rộng tối đa 280 px, từ khóa chứ không chép lời đọc.
- **Phương án:** thẻ chính (viền 6 px `accent`) ở đầu đường; một đồng xu viền 6 px `accent` (icon `coin`) đi trên đường 3 px `ink-45` tới từng cửa.
- **Cửa chưa qua được:** tấm cửa chuyển sang nét đứt 3 px `ink-45` (nét đứt trong bộ nghĩa là "chưa chắc"), kèm pill nét đứt nói lý do ("Thiếu dữ liệu").

**Chuyển động:** đồng xu tới trước cửa thì dừng; qua được thì cửa cuốn lên vào hộp trong 0,45 giây (`ease` io), rồi đồng xu đi qua. Chưa qua được thì cửa đứng yên, chuyển nét đứt trong 0,3 giây, đồng xu dừng trước cửa và lắc nhẹ hai nhịp (7 px), cửa rung theo (3 px), pill lý do hiện kiểu A.

**Tiếng (từ điển âm thanh):** cửa cuốn lên `cua_cuon_mo`; cửa kẹt `cua_cuon_ket`; tên mục, chữ và pill vào im lặng.

**Kit 0.7.1:** `cua_cuon(pid, ket=False)`, `cong_ten(pid, ten, tich=False)`, `cong_chu(pid, html, ly_do=None)`; JS `cuaCuonMo(pid, t, lúc)`, `cuaCuonKet(pid, t, lúc)`. Cảnh mẫu: `examples/hinh-moi`.

**Người dùng cung cấp:** phương án, 2–4 mục (tên, chữ dưới chân cửa), mục nào chưa qua và lý do.

**Không:** dùng cổng cho việc so hai phương án (đó là bảng so sánh); thêm màu riêng cho cửa kẹt.

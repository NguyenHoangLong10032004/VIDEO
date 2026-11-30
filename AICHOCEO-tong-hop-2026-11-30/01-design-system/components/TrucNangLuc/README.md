# TrucNangLuc

Trục "Từ hiểu đến hành động" dưới bản đồ năng lực (nhịp 3): một trục chạy trái sang phải chia ba đoạn Hiểu, Tạo ra, Tự làm, mỗi đoạn ứng với một cụm nút năng lực. AD duyệt 04/11 trên prototype.

**Phần cấu thành:**
- **Trục:** nét 8 px `line`, đầu tròn, mũi tên ở cuối; ba đoạn tách nhau 40 px.
- **Đoạn đang nói tới:** vẽ lại bằng nét 8 px `accent`; nhãn đoạn 36 px 700 dưới trục, `ink-45`, sang `ink` khi giọng đọc tới.
- **Cụm của đoạn đó:** các nút năng lực có vòng 6 px `accent`; hai cụm còn lại mờ lùi (icon, số, chữ xuống `opacity-dim`, viền giữ nguyên).

**Chuyển động:** chấm dữ liệu `primary` chạy trước trên trục, nét vẽ theo sau (1 giây), mũi tên vẽ cuối cùng. Rồi từng đoạn tô màu nhấn theo giọng đọc (0,45 giây), vòng và mờ lùi đổi trong 0,25 giây. Mũi tên sang `accent` khi tới đoạn cuối.

**Tiếng:** `chuyen_chang` khi chấm dữ liệu chạy trên trục; đoạn đổi màu, nhãn và vòng im lặng.

**Kit 0.7.1:** `nut(pid, icon, ten, so)` (nút năng lực có vòng và phần mờ đổi được), `truc(pid, doan, y, nhan)`; JS `trucAt(pid, t, {chay, doan, nhom, het})`.

**Người dùng cung cấp:** cụm nút của từng đoạn, tên ba đoạn, lúc giọng đọc tới từng đoạn.

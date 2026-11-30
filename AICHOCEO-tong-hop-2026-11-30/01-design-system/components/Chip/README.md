# Chip

Chip là viên thuốc trắng viền 3 px `line`, góc `radius-pill`, chứa một icon và một nhãn; nhãn cảnh ("Ví dụ · Nhóm 6") dùng cùng hình.

**Biến thể:**
- **Chip có icon:** icon `icon-min` (48 px) trong ô 64 px không viền, nhãn `label` (32 px, 600). Đổi 04/11, trước icon 44 px. Không thu chip nhỏ hơn cỡ chuẩn: icon và chữ sẽ dưới ngưỡng.
- **Chip mờ lùi:** viền giữ `line`, icon và chữ `opacity-dim`.
- **Chip chữ:** chỉ chữ, 40 px, dùng cho đám chip "quá nhiều công cụ" (được phép tràn hẳn ra ngoài khung).
- **Nhãn cảnh:** chữ 32 px ở vùng đầu, góc trên trái (x 140, y 110). Khung ví dụ của một nhóm ghi nhóm ngay trong nhãn: "Ví dụ · Nhóm 6"; khung không thuộc nhóm nào ghi "Ví dụ minh họa".

**Người dùng cung cấp:** tên icon trong bộ, nhãn ngắn.

**Không:** ô icon có viền; đặt nhãn cảnh trôi theo camera (vùng đầu đứng yên, luật bố cục 3).

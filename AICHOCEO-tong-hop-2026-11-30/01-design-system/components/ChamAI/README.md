# ChamAI

Chấm AI là hình đại diện duy nhất cho AI trong cả khóa: hình tròn `primary`, mép sắc, không viền, bên trong có ba vệt sáng `primary-light` trôi vòng quanh tâm.

**Dùng khi:** cần cho thấy AI đang có mặt, đang nhận việc hoặc đang làm. Không vẽ robot, não phát sáng hay biểu tượng AI nào khác (slop checklist).

**Cỡ ở 1080p:** 300 px giữa trang chương; 160 px trên dải thời gian hoặc trên bảng; 48 px cạnh tên, ở góc thẻ, đầu dòng. Cỡ nhỏ vẫn giữ ba vệt sáng.

**Chuyển động:**
- Đứng yên thì thở: 1,00 → 1,03 → 1,00, chu kỳ `t-breathe` (3 giây), cùng nhịp với CEO và bóng đèn mascot.
- Ba vệt sáng quay 8, 10 và 12 giây một vòng, chiều khác nhau; quay đều, không easing.
- Nhận việc thì phồng 10–12% (luật 22). Bay theo vòng cung, lấy đà trước cú đi xa (luật 19, 21).
- Biến hình thành đúng icon trong bộ (bộ xanh chính) trong 0,4 giây, đường cong `ease-a`; rời mốc nào để lại icon nhỏ ở mốc đó.
- Khi làm việc, hạt bay ra từ chấm theo vòng xoáy nhẹ: trong chấm là vệt sáng mềm, nhòe; ra khỏi mép thì thành chấm đặc `primary`, mép sắc. Xong việc thì không phát hạt mới, hạt đang bay chậm dần rồi tan trong 0,7 giây.
- Chấm dữ liệu chạy trên dây là chấm đặc `primary` (LuongViec).

**Dựng (04/11, AD chọn shader):** chấm vẽ bằng shader ở mọi cỡ. Ba vệt sáng giữ đúng chỗ, cỡ và nhịp quay như trên, thêm một dòng chảy rất chậm cho mềm như chất lỏng; mép vẫn sắc. Kit 0.7.0: `dot`, `breathe`, `dotWork` (hạt).

**Dây nối:** 3 px `ink-45`, chạm liền mép chấm và mép icon ở cả hai đầu.

**Không:** đổi màu chấm theo màu nhấn của bài; thêm viền; để chấm nhấp nháy như báo động.

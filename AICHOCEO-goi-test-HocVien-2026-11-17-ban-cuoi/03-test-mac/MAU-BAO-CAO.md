# Báo cáo test · Mac render AI cho CEO

Người test:
Ngày:
Máy (model, chip, RAM, macOS): xem `ket-qua/t1_moi_truong.md`

## 1. Kết quả từng bài (ghi Đạt / Không đạt / Chưa chạy, kèm một dòng)

| Bài | Kết quả | Ghi chú |
|---|---|---|
| T1 Môi trường | | |
| T2 Chromium dùng GPU | | Chế độ nào ra "Apple M…"? |
| T3 Tốc độ | | Chế độ nhanh nhất, nhanh hơn A bao nhiêu lần? Blur nhanh hơn bao nhiêu? |
| T4 Mã hóa | | Mức `-q:v` thấp nhất mà chữ không vỡ: |
| T5 So khung | | Có khung nào lệch thấy bằng mắt không? |
| T6 Song song | | K lớn nhất chạy ổn: |
| T7 Chạy nền | | LaunchAgent còn GPU và Media Engine không? Lúc khóa màn hình? |
| T8 Trọn một bài | | Hai lần check cùng kết luận? Final đủ ba file? |

## 2. Xem bằng mắt

- [ ] Mở `ket-qua/t4_so_sanh_chu.png` ở 100%: chữ và viền thẻ của bản VideoToolbox có nhòe hay vỡ hơn x264 không?
- [ ] Mở các ảnh `ket-qua/t5_*.png`: phần sáng ở ô thứ ba nằm ở đâu (chữ, viền, chấm AI)? Nhìn hai ô đầu có thấy khác không?
- [ ] Xem `ket-qua/final_*-mb60.mp4` trên màn hình lớn và `final_*-mb60-720.mp4` trên điện thoại (xoay ngang và để dọc).

## 3. Lỗi và vướng mắc

| # | Ở bài nào | Hiện tượng | Log hay ảnh | Đã thử gì |
|---|---|---|---|---|
| 1 | | | | |

## 4. Đề xuất cấu hình

- Chế độ mặc định nên dùng (A–E):
- `AICHOCEO_VTQ`:
- Số tiến trình song song (khe GPU):
- Máy nên mua hay dùng (nếu khác máy test):

## 5. Thử skill Viết KB phân cảnh (bản demo, đội nội dung điền)

| Câu hỏi | Trả lời |
|---|---|
| Đoạn đã thử (bài, nhịp, độ dài) | |
| KB có câu chuyện bằng hình, bản đồ thế giới, cột Nhịp hình, số tự đo không? | |
| Khoảng đứng dài nhất khi có lời (theo KB) | |
| Phép thử slide: có cảnh nào thông tin "hiện lên" giữa khung đứng không? | |
| Bước soát lời bắt được lỗi gì trong lời đọc? | |
| Chỗ skill hiểu sai hay làm thừa | |
| So với cách đội đang làm, KB này dễ dựng hơn hay khó hơn, vì sao? | |

Gửi lại Bluebolt: file này (mục 5 do đội nội dung điền), cả thư mục `ket-qua/` (bỏ các file .mp4 nếu quá nặng), và log `_nhap/t7_*.log` nếu T7 lỗi.

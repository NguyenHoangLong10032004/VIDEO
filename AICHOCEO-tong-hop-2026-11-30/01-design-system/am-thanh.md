# Âm thanh

Chốt 04/11 trên trang nghe thử (https://claude.ai/artifact/VzcBG86w4CcM2ekBuCKgfp). Như hình, mỗi sự kiện lặp lại có đúng một tiếng cho cả 40 bài, và không tiếng nào dùng cho hai việc. Tiếng tổng hợp bằng code; kit 0.7.1 có sẵn cả chín tiếng.

## Từ điển âm thanh

| Sự kiện | Vai | Tiếng | Tên trong kit |
|---|---|---|---|
| Chấm AI đang làm | AI | Hạt sáng lấp lánh (nốt ngũ cung cao) trên một lớp hơi rất nhẹ; chạy suốt lúc hạt bay, tắt dần khi xong | `ai_lam_viec` |
| AI xong, kết quả ra | AI · chữ ký | Hai nốt chuông đi lên Sol–Rê; lặp lại mỗi lần AI làm xong | `ai_xong` |
| Dấu tích kiểm chứng | Người | Gõ gỗ ngắn kèm một nốt ấm, thấp hơn tiếng AI | `dau_tich` |
| Lỗi có thể có | Cảnh báo | Gõ trầm, nghẹt, kèm hai nốt sát nhau rất nhỏ; báo chú ý, không phải còi | `loi` |
| Thẻ chính vào khung | Chung | Tiếng bật mềm, rất ngắn; thẻ phụ vào im lặng | `vao_khung` |
| Dữ liệu sang chặng sau | Chung | Một hơi thở nhẹ đi lên, theo chấm dữ liệu trên dây hoặc camera | `chuyen_chang` |
| Cửa cuốn lên | Phán đoán | Nan cuốn nhanh dần, một hơi đi lên, chạm hộp cuốn | `cua_cuon_mo` |
| Cửa cuốn kẹt | Phán đoán | Hai tiếng gõ nghẹt, rung nhẹ | `cua_cuon_ket` |
| Sang nhịp mới, khung chuyển mục | Chung | Hợp âm quãng năm mở dần trong khoảng một giây | `chuyen_nhip` |

Tiếng của AI cao và sáng (chuông). Tiếng của người và doanh nghiệp thấp và ấm (gỗ). Ẩn dụ máy móc có tiếng cơ khí nhẹ. Mọi tiếng chung một hồi âm phòng nhỏ.

## Luật

- Không dùng một tiếng cho hai việc khác nhau. Tiếng khớp một–một với sự kiện thì không hại việc học (Moreno & Mayer 2000).
- Chữ, nhãn, giả định, câu chốt và dấu tích tổng kết vào im lặng.
- Mỗi chặng tối đa hai tiếng; hai tiếng cách nhau ít nhất 0,25 giây.
- Không tiếng gõ phím, không còi báo, không tiếng "bang".
- Sự kiện mới cần tiếng: thêm một dòng "Chờ nghe thử"; AD duyệt trên bản trộn có giọng đọc.

## Mức

- Giọng đọc −16 LUFS. Đỉnh mỗi tiếng thấp hơn đỉnh giọng khoảng 12–20 dB (AD: "Vừa").
- Tổng mỗi phim −16 LUFS, đỉnh không quá −1 dBTP.

## Nhạc

AD chọn bản C (04/11): nhạc ở mở bài, khung chuyển mục và kết bài, cộng một lớp nền rất nhỏ chạy dưới cảnh giảng. Nhạc tự hạ khi có giọng. Mức trong bản thử: không có giọng thì thấp hơn giọng 7,5 dB; dưới giọng thấp hơn 16,5 dB; lớp nền dưới cảnh giảng thấp hơn 20,6 dB. Bản nhạc sẽ compose lại ở bước sau, cùng lúc chốt motif bốn nốt và độ to của nhạc. Đề xuất cho bản mới: lớp nền dưới cảnh giảng không có giai điệu, chỉ pad và hòa âm đổi chậm.

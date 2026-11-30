# Chuyển động

Hai mươi hai luật.
- Luật 1–10 rút từ góp ý của AD trên các bản dựng.
- Luật 11–18 học từ tham chiếu "Ui Animation" (Andrei Inozemtsev). Đang thử trên Bài 2, đoạn 4:31–5:31.
- Luật 19–22 là đề xuất, chưa thử trên phim.

Camera chỉ 2D (scale và position); chuyển động phụ chạy "on twos". Motion blur 60° chỉ thêm ở lần xuất final.

## Luật

1. **Chuyển động này kéo chuyển động kia.** Lớp sau bắt đầu khi lớp trước còn chạy, cùng hướng, cùng đường cong, trễ 0,1–0,2 giây.
2. **Camera đi cùng chủ thể.** Cú đẩy hay lùi camera chạy cùng lúc, cùng thời lượng với thay đổi của đúng một phần tử chính.
3. **Đổi kiểu chuyển cảnh.** Xen zoom-through với trượt ngang. Trượt ngang nhanh dần vào điểm cắt (`ease-b`), cảnh sau chậm dần (`ease-c`).
4. **Mascot không hiện mờ.** Mascot chui lên từ mép dưới (nhanh rồi chậm, hơi kéo dãn), hoặc hiện ra dạng pixel.
5. **Mascot nhường sân khấu.** Lúc chào, mascot đứng giữa, camera gần; rồi dời sang bên theo vòng cung để chữ vào.
6. **Bóng đèn là giọng nói của mascot.**
   - Sáng lên khi mascot nói, mỗi lần `t-bulb`; lúc nghỉ thở chu kỳ `t-breathe`.
   - Ánh sáng phát ra từ chính bóng đèn.
7. **Chuyển cảnh màu.**
   - Dải `accent` giãn ra từ chỗ chữ được làm nổi (`ease-a`, khoảng 0,4 giây), rồi phủ kín khung (`ease-b`, 7–10 khung).
   - Rời khung màu thì camera trượt ngang.
8. **CEO diễn theo nhịp ý.**
   - Đứng yên chỉ thở (1%, `t-breathe`) và chớp mắt thưa, 3,4–4,6 giây một lần (thêm 04/11); không chớp lúc đang diễn nhịp khác.
   - Mỗi cảnh tối đa một hai nhịp diễn (phản ứng, hành động, nhìn), mỗi nhịp gắn với một chữ.
   - Lấy đà khoảng 0,15 giây, làm, dừng hơi quá đà; tổng 0,4–0,8 giây.
9. **Chữ không gõ từng ký tự.** Chữ vào theo ba cách A, B, C (thành phần ChuHien), mỗi dòng bắt đầu khi giọng đọc bắt đầu đọc dòng đó.
10. **Ghép hai cụm chữ.**
    - Chuyển động kể quan hệ giữa hai cụm.
    - Mỗi chữ hoặc cụm một mask; vào thì trồi lên từ mép dưới, ra thì đi lên khỏi mép trên.
    - Có bảy cách: giữ chữ chung đổi chữ khác, đẩy thay, dấu bằng bị bẻ, chung đầu xếp đuôi, cộng dồn, giãn rồi khép, camera đi dọc câu.
11. **Mỗi lúc một điểm nhìn chuyển động.**
    - Camera đứng yên khi thẻ đang vào, đang đổi trạng thái hoặc đang được đọc.
    - Camera chỉ đi giữa hai chặng, theo sau một vật dẫn đường.
12. **Một thang nhịp.** Thời điểm theo giọng đọc; độ dài lấy từ `t-stagger`, `t-morph`, `t-swap`, `t-enter`, `t-camera`, `t-hold-min` … `t-hold-end`.
13. **Biến hình thay cho xuất hiện mới.**
    - Chấm AI thành dấu tích; nút nở thành viên thuốc kết quả.
    - Đổi bố cục (xếp lại, gom thành lưới, chồng lại, mở rộng) thì chính các khối đang có dời sang chỗ mới, lệch nhau `t-stagger`, theo `spring-gon` (04/11).
    - Chỉ cho mờ đi khi vật thật sự rời câu chuyện.
14. **Kể bằng trạng thái.**
    - Đang làm: viền `accent`.
    - Xong: chữ đổi thì và dấu tích thay chấm AI.
15. **Ít loại phần tử, lặp lại nhiều.** Cái mới đến từ cách xếp, không từ hình mới. Cùng ý thì cùng hình.
16. **Mỗi lúc một chặng.** Không bày cả sơ đồ từ đầu. Cần toàn cảnh thì lùi camera ở cuối, chữ vẫn từ `body-min`.
17. **Kết bằng khoảnh khắc "xong".** Kết quả nở ra, dấu tích tự vẽ, rồi dừng ít nhất `t-hold-end`.
18. **Mờ là tốc độ.** Mờ chỉ ở mép đang lướt vào (thẻ quét từ trái, mép trước mờ khoảng 5 px rồi nét dần trong 10 khung) và ở motion blur lúc xuất final.
19. **Lấy đà cho mọi vật** (đề xuất). Trước một cú đi xa, vật lùi ngược 8–12 px trong 3 khung, co 3–4%.
20. **Co giãn có mức chuẩn, giữ diện tích** (đề xuất).
    - Chỉ vật tròn hoặc mềm được co giãn. Dãn tối đa 8% theo hướng bay; chạm đích dẹt 6% rồi về tròn.
    - Thẻ, chữ, icon, ảnh không bao giờ méo.
21. **Vật bay theo vòng cung** (đề xuất).
    - Điểm giữa lệch khỏi đường thẳng 5–10% quãng đường.
    - Chạy theo dây, camera và chữ trong mask thì đi thẳng.
22. **Phóng đại theo vai** (đề xuất).
    - CEO giữ biên độ nhỏ.
    - Chấm AI phồng 10–12% khi nhận việc; icon công cụ phồng 20%; kết quả nảy 4%.
    - Mỗi lúc chỉ một chỗ phóng đại lớn.

## Lò xo (04/11)

Độ quá đà không viết tay từng chỗ mà lấy từ ba lò xo chuẩn: `spring-nhe` (không quá đà), `spring-gon` (4%), `spring-nay` (10%, mức tối đa của luật 20). Camera không dùng lò xo. Trong After Effects: expression lò xo trên Position và Scale với cùng chu kỳ và mức quá đà.

## 12 nguyên tắc hoạt hình nằm ở luật nào

| Nguyên tắc | Luật |
|---|---|
| Co giãn | 20, 4 |
| Lấy đà | 19, 8 |
| Dàn cảnh | 11, 16; bố cục 2, 4, 10 |
| Theo tư thế chính | keyframe ở tư thế chính, nội suy theo `ease-a` … `ease-d` |
| Chuyển động trễ và gối nhau | 1, 8, 12 |
| Chậm vào, chậm ra | `ease-a` … `ease-d`; chỉ thứ quay đều mới chạy tuyến tính |
| Vòng cung | 21, 5 |
| Chuyển động phụ | thở của chấm AI và CEO, bóng đèn (6); luôn nhỏ hơn chuyển động chính |
| Nhịp thời gian | 9, 12 |
| Phóng đại | 22, 8 |
| Khối vững | 20 |
| Sức hút | bộ brand, 15 |

## Trong After Effects

- **Camera:** một null 2D làm cha mọi layer, keyframe scale và position theo `ease-a` … `ease-d`.
- **Chữ:**
  - Kiểu C: track matte là hình chữ nhật đứng yên.
  - Kiểu A: keyframe opacity và position.
  - Kiểu B: Text Animator theo từng chữ, khớp marker lời đọc.
- **Luồng việc:**
  - Thẻ quét vào bằng Linear Wipe cộng Fast Box Blur 5 → 0 trong 10 khung.
  - Dây vẽ bằng Trim Paths; chấm dữ liệu gắn vào đầu Trim Paths.
- **CEO và mascot:** mỗi tư thế là một hình, cử động nhỏ bằng Puppet tool.
- **Motion blur:** Shutter Angle 60°, Shutter Phase −30°.
- **Lò xo:** expression dao động tắt dần trên Position và Scale, chu kỳ và mức quá đà theo token `spring-*`.

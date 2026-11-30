# Bố cục

Mười luật, đo ở khung 1920 × 1080, không tính lúc camera đang đẩy vào một chi tiết. Rà 53 khung của Bài 2 theo các luật này thì phải sửa 36 khung.

1. **Lưới và lề.**
   - Lưới `grid-columns` cột, lề `frame-margin`, rãnh `grid-gutter`. Mọi thứ nằm trong lề.
   - Thứ cố ý tràn (như đám chip "quá nhiều công cụ") thì tràn hẳn ra ngoài khung, không dừng sát mép.
2. **Ba vùng cố định.**
   - Vùng đầu (`zone-head-top` → `zone-head-bottom`): nhãn cảnh hoặc tiêu đề nhóm ở bên trái. Không có thanh vị trí.
   - Vùng sân khấu (`zone-stage-top` → `zone-stage-bottom`): một cụm chính.
   - Vùng chốt (`zone-closing-top` → `zone-closing-bottom`): câu chốt.
3. **Vùng đầu đứng yên.**
   - Nhãn cảnh và tiêu đề nhóm gắn với màn hình, không co hay trôi theo camera.
   - Khi camera đẩy hay lia, cụm chính không được trượt lên dưới vùng đầu.
   - Lúc chuyển cảnh trượt ngang, vùng đầu trượt đi cùng cảnh của nó.
4. **Cụm chính cân.**
   - Tâm thị giác của cụm lệch khỏi tâm khung không quá `balance-tolerance`.
   - Khung so sánh hai vế thì hai vế đối xứng, cùng cỡ, cùng đường ngang.
5. **Cụm chính đủ lớn.** Rộng ít nhất 8 trong 12 cột, hoặc cao ít nhất 4 trong 6 hàng.
6. **Chữ bám vật.**
   - Chú thích nằm ngay dưới hoặc cạnh thứ nó nói tới, cách từ `caption-gap-min` đến `caption-gap-max`.
   - Tiêu đề một cụm cách cụm từ `title-gap-min` đến `title-gap-max`.
7. **Một kiểu câu chốt.**
   - Luôn là thành phần CauChot, đặt ở vùng chốt.
   - Mặc định canh giữa; được dời sang bên khi phía dưới cụm có chữ khác.
8. **Cỡ chữ tối thiểu (đổi 04/11, theo mục Xem trên điện thoại).**
   - Chữ chính (câu chốt, câu ghi nhớ, tiêu đề nhóm, câu hỏi trong bong bóng, tên phần) từ `key-min`, để đọc được khi xem dọc.
   - Mọi chữ cần đọc khác từ `body-min`, kể cả nhãn dưới icon (`caption-icon` bằng `body-min`), sau khi nhân hệ số camera.
   - Cần thu nhỏ một khối thì dựng lại ở đúng cỡ, không thu bằng scale.
   - Thứ để mờ cho có không khí thì không mang thông tin.
   - Icon cùng hai tầng: mọi icon mang thông tin từ `icon-min`, icon chính từ `icon-key-min` (thêm 04/11).
9. **CEO trên đất, mascot bay.**
   - CEO đứng trên `ground-line`, hoặc trên đường đáy của hàng đồ vật CEO đứng cạnh.
   - CEO chỉ được cắt ở mép dưới.
   - Mascot lơ lửng ngang tầm thứ nó nói tới.
10. **Điểm nhìn theo tỉ lệ vàng.**
    - Thứ mắt cần nhìn trước đặt trên giao của `phi-x-left` hoặc `phi-x-right` với `phi-y-top` hoặc `phi-y-bottom`.
    - Khi điểm nhìn đổi, camera đưa điểm mới về một điểm mạnh.
    - Khung một vật đối xứng thì đặt điểm nhìn ở tâm.

Trong After Effects:
- Bật lưới 12 cột và hai đường tỉ lệ vàng bằng guide layer.
- Vùng đầu để ngoài null camera.

Bộ nhận diện cho video bài giảng của khóa AI cho CEO: phim 1920 × 1080, 24 hình/giây, nền sáng, dựng bằng code hoặc After Effects. Người xem là CEO bận, không rành kỹ thuật, thường xem trên điện thoại (mục Xem trên điện thoại). Mỗi khung có một phần tử chính, một màu nhấn đặt trong khối chứa, phần còn lại trung tính.

## Lời và chữ

- Video khóa học là **executive learning**: mỗi bài xoay quanh một quyết định của CEO. Đi từ tình huống doanh nghiệp → khung để ra quyết định → câu hỏi CEO tự áp vào công ty mình. Không dừng ở việc giải thích "X là gì".
- Mỗi bài có một câu hỏi xuyên bài; mỗi phần một câu hỏi con; tối đa ba điều cần giữ.
- Viết cho tai nghe: một câu một ý, tối đa khoảng 20 âm tiết; danh sách đọc thành lời tối đa ba mục; giữa hai phần lớn có câu nối đọc thành lời.
- Một khái niệm một tên cho cả khóa. Xưng hô cố định: lời đọc gọi người xem là "anh chị". Số trong lời đọc khớp số trên hình.
- Chữ trên màn hình là từ khóa, không chép nguyên văn lời đọc, trừ câu trích và câu hỏi cần nhớ.
- Mỗi câu lời đọc có một vật cụ thể để vẽ. Màn hình sản phẩm, code, hội thoại hiện đúng nội dung của ví dụ đang kể, không dùng khung xám với thanh xám.
- Tiếng Việt có dấu đầy đủ; tên biến trong code viết tiếng Việt không dấu.

## Màu

- Đặt mọi khung trên `ground`. Tô thẻ, chip, ô, nhãn, bong bóng bằng `card`; chúng tự nổi lên, không đổ bóng, không gradient, không texture.
- Chữ cần đọc luôn là `ink`, kể cả trên ô tô `accent`. `ink-45` chỉ cho nét nối, mốc đã qua và chữ mờ lùi từ 32 px trở lên.
- `primary` là màu của AI: chấm AI, thứ AI làm ra, chấm dữ liệu, chữ được làm nổi.
- `accent` là màu nhấn của bài. Bài mẫu (Bài 2) dùng xanh vì xanh là màu thương hiệu của khách hàng; các bài sau xoay `green` → `pink` → `yellow` → `orange`. Cả bài dùng một màu nhấn. Màu nhấn không mang nghĩa cố định.
- Hộp lớn giữ nền `card` và nhấn bằng viền `accent`. Ô nhỏ (nhãn, ô số, ô dấu tích, bước đang làm) thì tô kín `accent`, chữ `ink`.
- Chia màu theo vai: thứ thuộc về AI dùng bộ xanh chính; thứ thuộc về doanh nghiệp (tài liệu đưa vào, hệ thống công ty, cờ mục tiêu) dùng màu nhấn của bài. Ở bài mẫu, cả hai cùng tông xanh.
- Khung chuyển mục đổi cả nền sang `accent`; hình khối trên đó trắng, chữ `ink`. Khung tổng kết giữ `ground`, dấu tích tô `accent`, dòng "Bài sau" màu `primary`.

## Chữ

- **Một font cho cả video (đổi 9/11, AD trên trang góp ý dc6): Wix Madefor Display** cho mọi chữ, kể cả tiêu đề, câu lớn, câu hỏi, câu chốt, câu ghi nhớ, con số. Độ đậm: tiêu đề (`section-title`, `group-title`, số phần) 700; câu lớn, câu hỏi, câu chốt (`thought`, `memo`, `closing`) 600; nhãn và chip 600; chữ thường 500. Trước 9/11 nhóm chữ chính dùng chữ có chân Fraunces 400.
- Thẻ chứa chữ co theo chữ, không đặt bề rộng cố định rồi để chữ tràn (AD 9/11). Kit dựng phim từ 0.7.2 báo CHU_TRAN_THE khi chữ tràn ra ngoài thẻ.
- Code dùng JetBrains Mono 500 (`code`), tắt ký tự ghép.
- Hai tầng chữ (đổi 04/11): chữ chính (câu chốt, câu ghi nhớ, tiêu đề nhóm, câu hỏi trong bong bóng, tên phần) tối thiểu `key-min` (54 px); mọi chữ cần đọc khác tối thiểu `body-min` (32 px), kể cả nhãn dưới icon và sau khi camera lùi ra. Trước 04/11: 28 px, nhãn dưới icon 24 px.
- Làm nổi chữ bằng cách đổi chữ từ `ink` sang `primary` trong `t-highlight`, đúng lúc giọng đọc tới chữ đó. Không có ô màu sau chữ, không gạch chân. Riêng một chỗ của Bài 2 (F44) dùng marker xanh nhạt quẹt sau chữ.
- Chữ không bao giờ gõ từng ký tự. Chữ vào theo ba cách A, B, C (thành phần ChuHien).
- Hai họ chữ, đều lấy từ Google Fonts: Wix Madefor Display, JetBrains Mono (chỉ cho cửa sổ code).

## Viền, góc, bóng

- Thẻ chính có viền `stroke-main` (6 px) màu `accent`. Mọi viền phụ là `stroke-secondary` (3 px) màu `line`. Đường nối là `stroke-wire` (3 px) màu `ink-45`.
- Thẻ mờ lùi giữ viền `line`; chỉ chữ và icon mờ xuống `opacity-dim`. Ô icon trong chip không có viền.
- Nhãn đặt trên nền màu nhấn có viền 3 px bằng bước đậm của chính màu đó (`accent-strong`, `green-strong`…).
- Góc theo vai: `radius-card`, `radius-memo`, `radius-thought`, `radius-speech`, `radius-scope`, `radius-goal`, `radius-step`, `radius-pill`.
- Không đổ bóng ở đâu cả. Chỉ ảnh minh họa kiểu A có bóng cùng tông bên trong ảnh.

## Bố cục

Lưới 12 cột, lề `frame-margin`, rãnh `grid-gutter`. Có ba vùng cố định:

- Vùng đầu, từ `zone-head-top` tới `zone-head-bottom`.
- Vùng sân khấu, từ `zone-stage-top` tới `zone-stage-bottom`.
- Vùng chốt, từ `zone-closing-top` tới `zone-closing-bottom`.

Điểm nhìn đặt trên giao các đường `phi-x-left`, `phi-x-right`, `phi-y-top`, `phi-y-bottom`. Mười luật đầy đủ ở mục Bố cục.

## Xem trên điện thoại

Chốt 04/11: học viên xem cả xoay ngang lẫn để dọc, nên chữ chia hai tầng. Quy đổi theo mức tối thiểu 11 pt của Apple cho iOS: cỡ trên máy = cỡ ở 1080p × bề rộng video trên máy ÷ 1920.

| Cách xem | Video rộng trên máy | Ngưỡng ở 1080p |
|---|---|---|
| Xoay ngang toàn màn hình, máy nhỏ (iPhone SE, Android 360 dp) | khoảng 640–700 pt | chữ phụ từ `body-min` 32 px (≈ 11 pt) |
| Để dọc, video nằm trong khung rộng 360–390 pt | khoảng 360–390 pt | chữ chính từ `key-min` 54 px (≈ 10–11 pt) |

Icon cũng chia hai tầng (chốt 04/11): mọi icon mang thông tin từ `icon-min` 48 px (≈ 17 pt khi xoay ngang); icon chính từ `icon-key-min` 88 px (≈ 17 pt khi để dọc). 17 pt là cỡ icon mặc định của iOS đứng cạnh chữ thường.

- Khi xem dọc, người xem chỉ cần đọc được chữ chính; chữ phụ được phép nhỏ, nên chữ phụ không mang điều cần nhớ.
- Máy dài (19,5:9) phóng video kín màn hình thì cắt khoảng 97 px trên và dưới: giữ mọi thứ cần đọc trong 100–940 px theo chiều dọc như ba vùng đã có.
- Nét giữ `stroke-secondary` 3 px: đã thử nén và thu về 360p, vẫn thấy.
- Luồng 360p trên mạng di động làm nhòe dấu tiếng Việt ở chữ nhỏ: xem ảnh thử 360p trước khi chốt khung nhiều chữ.
- Phụ đề (chốt 04/11): bật tắt được (CC), một dòng, tối đa 42 ký tự, khoảng 17 ký tự mỗi giây. Hộp phụ đề nằm trong 950–1040 px, dưới vùng chốt, nên bố cục giữ nguyên. Không đặt chữ cần đọc trong 950–1040 px. Chữ trên hình chỉ là từ khóa, không chép lời đọc.

## Hình ảnh do AI tạo

- Chỉ dùng trong khung ví dụ, kiểu A: minh họa phẳng, không viền, khối hình học đơn giản, đổ bóng cùng tông, chỉ dùng bảng màu brand. Mẫu ở nhóm asset Illustrations.
- Ảnh luôn nằm trong thẻ: viền `line` 3 px, bo theo thẻ, ảnh tràn hết phần thẻ dành cho nó. Ảnh không làm nền cả khung.
- Trong ảnh không có chữ, logo hay mặt người. Chữ tiếng Việt đặt bằng chữ vector lên trên hoặc cạnh ảnh, tối thiểu 32 px.
- Ảnh không tự chuyển động; ảnh vào khung cùng thẻ chứa nó.
- Ghi mọi ảnh, giọng, đoạn do AI tạo vào AI usage log.
- Ngoại lệ duy nhất: ảnh "Hình đẹp hơn" ở đầu Bài 2 F22 giữ kiểu bóng bẩy, vì nó là hình bị gạch đi.

## Nhân vật

- **Chấm AI** là hình duy nhất của AI (thành phần ChamAI). Không vẽ robot, não phát sáng, bóng đèn hay bắt tay làm ẩn dụ cho AI.
- **Mascot** là robot bay có bóng đèn. Đây là nhân vật thương hiệu, không phải ẩn dụ. Ngoại lệ này với slop checklist đang chờ chốt.
  - Mascot không bao giờ hiện mờ dần: chui lên từ mép dưới, hoặc hiện ra dạng pixel kỹ thuật số.
  - Bóng đèn sáng lên chậm và dịu khi mascot nói (`t-bulb`).
  - Mascot lơ lửng ngang tầm thứ nó nói tới.
  - Không đặt mascot trên nền xanh dương.
  - Các tư thế ở nhóm asset Characters.
- **CEO và thẻ chân dung (style B)**:
  - Đầu chiếm khoảng 63% phần người thấy được; mắt chấm tròn; miệng mở bán nguyệt `mouth`.
  - Tóc `ink`, áo theo thang mực; da theo bộ màu `skin-light`, `skin-mid`, `skin-deep`.
  - Mỗi người đúng một món đồ nhỏ `green`.
  - Thẻ chân dung khổ 2:3, nền `card`, viền `line`; khi được chọn thì viền 6 px `accent`.
- **CEO đứng trên `ground-line`**, chỉ thở khi đứng yên. Mỗi cảnh tối đa một hai nhịp diễn, mỗi nhịp gắn với một chữ trong lời đọc; biên độ nhỏ (nghiêng đầu 2–4°). CEO không nhép miệng.

## Icon

- Dùng bộ 43 icon hai tông trên lưới 48, góc bo lớn, không viền.
  - Thân icon là tông sáng, chi tiết là tông đậm của cùng một màu.
  - Không ghép hai màu khác nhau trong một icon.
- File SVG ở nhóm Icons là bộ xanh chính (`primary-light` và `primary`). `assets/Icons/icon-sets.json` chứa cả năm bộ màu: xanh, xanh lá, hồng, vàng, cam.
- Thứ của AI dùng bộ xanh; thứ của doanh nghiệp dùng bộ màu nhấn của bài.
- Cả phim chỉ có một đồng hồ (`schedule`) và một lịch (`calendar_month`).
  - Khi đồng hồ chạy, kim phút quay quanh tâm; số vòng nói thời gian dài hay ngắn.
  - Lịch lật số tháng ngay dưới icon.
  - Không vẽ đồng hồ hay lịch riêng.
- Câu hỏi cần nhớ dùng `help`; dải Ghi nhớ dùng `push_pin`; chỗ AI có thể sai dùng `warning` (thêm 04/11, thành phần DanhDauLoi).
- Cỡ icon (chốt 04/11, tính sau khi nhân hệ số camera):
  - Mọi icon mang thông tin từ `icon-min` (48 px): icon trong chip, thẻ, nút, cạnh chữ. 48 trùng lưới vẽ nên chi tiết tông đậm rõ nhất.
  - Icon chính từ `icon-key-min` (88 px): icon là vật chính của khung (chấm AI biến thành icon giữa khung, icon đứng một mình làm hình chính) và `help` cạnh câu cần nhớ. Người xem để dọc phải nhận ra được icon này.
  - Không tính: icon mờ lùi, icon trang trí trong ô đã có chữ nói cùng điều (`push_pin` trong dải Ghi nhớ). Lúc icon đang phóng to vào khung thì đo lúc đã đứng yên.
  - Cần icon nhỏ hơn thì rút bớt thứ trên khung, không thu icon.

## Chuyển động

Chuyển động có lý do, ngắn và chính xác.

- Chuyển động này kéo chuyển động kia: lớp sau trễ `t-stagger`.
- Mỗi lúc chỉ một điểm nhìn chuyển động; camera chỉ đi giữa hai chặng.
- Thứ đã có trên màn hình biến thành thứ tiếp theo, thay vì mờ đi rồi hiện thứ mới.
- Kết khung bằng một khoảnh khắc "xong".
- Độ dài lấy từ thang `t-…`; đường cong lấy từ `ease-a` đến `ease-d`.
- Motion blur chỉ thêm ở lần xuất final: góc màn trập 60°.

Hai mươi hai luật đầy đủ và bảng 12 nguyên tắc hoạt hình ở mục Chuyển động.

## Âm thanh

Chín tiếng hiệu ứng, mỗi tiếng một nghĩa cho cả khóa; tiếng của AI cao và sáng, tiếng của người thấp và ấm; chữ và nhãn vào im lặng. Giọng đọc −16 LUFS. Nhạc ở mở bài, khung chuyển mục, kết bài và một lớp nền rất nhỏ dưới cảnh giảng (bản C, 04/11). Từ điển và mức ở mục Âm thanh.

## Thành phần

- **ChamAI**: hình đại diện của AI.
- **The**: khối chứa nội dung.
- **Chip**: chip có icon, chip chữ và nhãn cảnh.
- **NutNangLuc**: nút trên bản đồ năng lực.
- **ChuoiBuoc**: chuỗi bước kể tiến độ.
- **TieuDeNhom**: tiêu đề nhóm ở vùng đầu.
- **CauChot**: câu kết của một khung.
- **TheGhiNho**: điều CEO cần nhớ.
- **BongBongSuyNghi**: câu hỏi CEO tự đặt ra.
- **BongBongThoai**: khung chat, gồm trạng thái "AI đang trả lời".
- **LuongViec**: quy trình AI tự làm, trong khung Phạm vi.
- **KhungChuyenMuc**: mở một phần mới.
- **HinhM3**: năm khối hình mềm.
- **CuaSoCode**: cửa sổ code.
- **HieuUngDoc**: mọi cảnh đọc.
- **ChuHien**: ba cách chữ vào khung.
- **TrucNangLuc**: trục Hiểu → Tạo ra → Tự làm dưới bản đồ năng lực (nhịp 3).
- **GiaDinh**: dòng giả định trong kết quả của AI (nhịp 4).
- **DanhDauLoi**: chỗ AI có thể sai (nhịp 4).
- **KiemChung**: CEO kiểm chứng trước khi kết quả đi tiếp (nhịp 4).
- **CuaCuon**: cổng cửa cuốn của nhịp phán đoán (nhịp 5).

Hình hay thành phần mới chỉ được AD duyệt trên prototype chuyển động, dựng đúng cỡ 1080p trong ngữ cảnh một bài thật; năm thành phần cuối được duyệt như vậy ngày 04/11.

Bản xem trước của mỗi thành phần vẽ bằng đúng mã đã dựng Bài 2, thu nhỏ từ khung 1080p. Các bản xem trước còn theo cỡ chữ của Bài 2 (trước 04/11); cỡ mới lấy theo token.

## Chưa chốt

- Màu chữ làm nổi ở các bài dùng màu nhấn khác. Style guide gửi khách ngày 31/10 ghi chữ làm nổi luôn là `primary`.
- Thứ tự màu nhấn của các bài sau, vì bài mẫu đã dùng xanh.
- Mã cam khi làm nền có chữ trắng: #FF7033 hay #F5652A.
- Màu mặc định của icon.
- CEO:
  - Còn thiếu tư thế toàn thân, bản CEO nữ và tỉ lệ toàn thân của style B.
  - Mặt và tóc CEO đang trùng với người vận hành.
- Asset mascot độ phân giải cao: mắt, miệng.
- Giọng đọc. Nhạc đã chọn cách dùng (bản C, mục Âm thanh); bản nhạc sẽ compose lại.
- Ngoại lệ mascot với slop checklist.

# Gói test · Nhà máy video AI cho CEO trên Mac

Bluebolt gửi Học Viện ngày 17/11/2026 (bản cuối của ngày, thay các bản gửi trước). Người nhận: bạn kỹ thuật của Học Viện.

**Mục tiêu của đợt test:** biết chắc trên Mac của Học Viện, (1) kit dựng phim chạy được trọn một bài, (2) Chromium dựng bằng GPU của Mac và ffmpeg mã hóa bằng Media Engine thì nhanh hơn bao nhiêu, chất lượng có giữ nguyên không, (3) máy chịu được bao nhiêu việc song song và chạy nền có ổn không. Kết quả dùng để chốt cấu hình mặc định và chọn máy trước khi dựng 40 bài.

Đợt này **chưa** test hàng đợi, n8n, đẩy lên LMS hay chia máy cho nhiều bên; các phần đó làm sau khi có số đo.


## Cập nhật 30/11: mascot chốt

- Mascot chốt là robot xanh trong `01-he-thong/mascot/mascot-master.png`; kit có sẵn bản này ở `02-kit/aichoceo-kit/assets/characters/mascot-hero-t.png`.
- `01-he-thong/mascot/` có character sheet, 15 sơ đồ dáng và `mascot-spec-for-ai.txt` (spec, prompt từng pose, khối tự chấm, tiếng Anh) để tạo pose mới bằng ChatGPT mà vẫn giữ đúng nhân vật. Đọc `01-he-thong/mascot/DOC-TRUOC.md`.
- Pose mới phải qua AD duyệt trước khi vào kit.
- **15 dáng AD duyệt 30/11** nằm sẵn trong kit (`assets/characters/mascot-pose-02-chi-phai.png` … `mascot-pose-16-lang-nghe.png`), gọi `mascot('ms', 'pose-05-hoi', 'pose-02-chi-phai')`. Bảng dáng và lúc dùng: `02-kit/aichoceo-kit/assets/characters/README.md`. Kit lên 0.7.2+mac2 (quầng sáng bóng đèn theo đúng dáng, tự kiểm không báo nhầm mặt bị che).
- Character sheet v2 (sheet gốc, xoay 4 hướng, 5 biểu cảm, 15 dáng): `01-he-thong/mascot/mascot-character-sheet-v2.png`.

## Trong gói

| Thư mục | Là gì | Ai đọc |
|---|---|---|
| `01-he-thong/` | Lớp kể chuyện: skill quy trình, skill motion, skill tự chấm, luật chuyển động và bố cục, gu AD, luật viết script, AI Tester, và **skill Viết KB phân cảnh (bản demo)** kèm một KB ví dụ. Đây là phần quyết định video có ra "slide có hiệu ứng" hay không. Đọc `01-he-thong/README.md`. | Đội nội dung, người dựng, AD |
| `02-kit/aichoceo-kit/` | Kit dựng phim 0.7.2+mac2 (HTML → MP4): engine, 21 thành phần, tự kiểm, khớp giọng, âm thanh, 6 phim ví dụ. Bản này thêm công tắc chế độ phần cứng Mac; không bật công tắc nào thì chạy y như 0.7.2. Đọc `README.md` và `CHANGELOG.md` trong đó. | Kỹ thuật, người dựng |
| `03-test-mac/` | Bộ test T1–T8, script cài đặt, mẫu báo cáo. | Kỹ thuật |

**Cập nhật 19/11:** cả khóa một font và một bộ màu: màu nhấn mọi bài là xanh thương hiệu, không xoay màu theo bài (kit tự ép `mau_nhan` về `blue`; luật và skill dựng đã ghi).

**Đổi trong bản cuối (17/11):** skill Viết KB phân cảnh sửa theo lần dựng thử 7.3 nhịp 5 (thêm "Phép thử dựng được"); thẻ Câu hỏi của CEO chuyển từ vùng đầu lên dải thế giới của nhịp (luật bố cục 3, luật 24, skill quy trình, skill dựng); kit thêm `tools/kiem_vung_dau.py`, bản thử phép đo thứ của thế giới nằm dưới vùng đầu (kit 0.7.2 chỉ bắt chữ bị đè). Học Viện không dùng After Effects: cả bài dựng bằng code tới bản final, không grain, không master ProRes; T8 không còn xuất master. Phần còn lại của test Mac không đổi.

## Cần có

- Mac Apple Silicon (M1 trở lên; Mac Studio là máy dự kiến), macOS 14 trở lên, còn trống khoảng 10 GB.
- Homebrew (https://brew.sh), mạng Internet lúc cài.
- Một tài khoản macOS đăng nhập được, có quyền cài phần mềm. T7 cần thêm Remote Login nếu muốn thử qua SSH.

## Chạy

```bash
cd 03-test-mac
bash setup-mac.sh                 # một lần: ffmpeg, Python 3.12, Chromium, thư viện
bash chay-tat-ca.sh --nhanh       # vài phút: chỉ để chắc bộ test chạy được trên máy
bash chay-tat-ca.sh               # bản đầy đủ T1–T6, T8: khoảng 30–90 phút
bash t7_chay_nen.sh --khoa-man-hinh   # T7, cần thao tác tay (khóa màn hình khi được nhắc)
```

Kết quả nằm trong `03-test-mac/ket-qua/`: mỗi bài một file `.md` và `.json`, gom lại ở `BAO-CAO-MAY.md`. Thư mục `_nhap/` là chỗ làm việc, xóa được.

## Tám bài test

| Bài | Đo gì | Đạt khi |
|---|---|---|
| T1 Môi trường | Chip, RAM, phiên bản; ffmpeg có VideoToolbox không | Đủ công cụ, có `h264_videotoolbox` |
| T2 GPU | Chromium headless dùng GPU thật hay vẽ bằng phần mềm, ở từng chế độ; ms mỗi khung ở cảnh nhiều thẻ và cảnh shader | Có chế độ ra bộ vẽ "Apple M…" và nhanh hơn chế độ A ở cảnh shader |
| T3 Tốc độ | Dựng phim ví dụ 22,75 giây ở chế độ A–E; motion blur 60° trên một cảnh | Ghi chế độ nhanh nhất và mức nhanh hơn A |
| T4 Mã hóa | x264 so với VideoToolbox (H.264 ở bốn mức, HEVC, ProRes): thời gian, dung lượng, SSIM, ảnh cắt vùng nhiều chữ | Có mức `-q:v` mà SSIM không thấp hơn x264 crf18 quá 0,002 và chữ không vỡ khi nhìn |
| T5 So khung | Phim dựng bằng GPU so từng khung với phim dựng như hiện tại | SSIM trung bình từ 0,99, không khung nào lệch thấy bằng mắt |
| T6 Song song | 1, 2, 3, 4, 6 tiến trình blur cùng lúc: thời gian, RAM, swap, tiến trình chết | Tìm được số tiến trình lớn nhất còn ổn và còn nhanh thêm |
| T7 Chạy nền | GPU và Media Engine khi chạy bằng LaunchAgent, qua SSH, lúc màn hình khóa | LaunchAgent vẫn có GPU và Media Engine |
| T8 Trọn một bài | `check` ở chế độ A và chế độ phần cứng; xuất final có blur và bản 720p | Hai lần check cùng kết luận; final đủ hai file (1080p, 720p), không khung trống |

Năm chế độ so trong T2, T3, T5:

| Chế độ | Bật gì |
|---|---|
| A mặc định | Như kit 0.7.2: Chromium tự chọn (thường vẽ bằng phần mềm), chụp JPEG, x264 |
| B GPU | Chromium vẽ bằng Metal (`AICHOCEO_GL=metal`) |
| C GPU chụp nhanh | B + chụp PNG qua CDP (`AICHOCEO_CAP=png-fast`) |
| D GPU + Media Engine | C + mã hóa bằng VideoToolbox (`AICHOCEO_ENC=vt`) |
| E GPU headless mới | C + Chromium đầy đủ ở headless mới (`AICHOCEO_HEADLESS=new`) |

Mô tả đủ các biến môi trường ở đầu file `02-kit/aichoceo-kit/aichoceo/render.py`. Dùng kit tay ở một chế độ: `source 03-test-mac/env.sh`, đặt biến, rồi chạy lệnh kit như README của kit.

## Số tham chiếu (máy đám mây của Bluebolt, không phải Mac)

Bộ test đã chạy bản `--nhanh` trên máy Linux 2 nhân, không GPU, ngày 17/11/2026, để chắc bộ test chạy được. Số dưới đây chỉ để so; số trên Mac mới là số dùng để quyết định.

| Phép đo | Máy đám mây (vẽ bằng phần mềm SwiftShader) |
|---|---|
| T2 · cảnh C02 nhiều thẻ, ms mỗi khung (vẽ + chụp) | 61–75 |
| T2 · cảnh CA1 shader chấm AI, ms mỗi khung | 565–596, chậm gấp khoảng 8 lần cảnh thẻ: chỗ GPU được kỳ vọng giúp nhiều nhất |
| T3 · phim ví dụ 546 khung, không blur, tổng | 47,5 giây (A), 46,7 giây (C) |
| T3 · blur 60° cảnh C03 (131 khung, 1.059 lần chụp) | 48,5 giây: chụp 34,9 · cộng mẫu 11,1 · vẽ 1,7 |
| T4 · x264 crf18, 48 khung | 73 khung/giây, SSIM 0,9993 |
| T5 · C so với A | SSIM trung bình 0,9994, thấp nhất 0,9986 |
| T6 · blur song song (2 nhân) | 1 tiến trình 2,6 khung/giây; 2 tiến trình 4,4 khung/giây |
| T8 · check phim ví dụ | Đạt ở cả chế độ A và C |

Ở máy này, blur tốn chủ yếu ở bước chụp (72%), cộng mẫu chiếm 23%. Trên Mac, nếu T3 cho thấy cột Cộng mẫu vẫn nhỏ so với Chụp thì cộng mẫu bằng GPU (MLX) không đáng làm.

## Xem bằng mắt và gửi lại

Máy chỉ đo được phần đo được. Làm thêm các mục ở phần 2 của `03-test-mac/MAU-BAO-CAO.md` (ảnh so chữ, ảnh so khung, xem final trên điện thoại), điền file đó, rồi gửi lại Bluebolt cùng thư mục `ket-qua/`.

## Khi gặp lỗi

| Hiện tượng | Xử lý |
|---|---|
| T1 báo ffmpeg không có VideoToolbox | `brew reinstall ffmpeg`; kiểm `which ffmpeg` trỏ vào bản Homebrew (`/opt/homebrew/bin/ffmpeg`) |
| Chromium không chạy, hay chế độ E lỗi | `source env.sh && python -m playwright install chromium` |
| Python chạy dưới Rosetta (T1 ghi kiến trúc x86_64) | Mở Terminal không bật "Open using Rosetta", cài lại bằng `setup-mac.sh` |
| T6 có tiến trình chết, máy dùng swap nhiều | Bình thường ở K lớn; ghi lại K cuối cùng còn ổn |
| T7 LaunchAgent không ra kết quả | Xem `03-test-mac/_nhap/t7_launchagent.log`, gửi kèm báo cáo |
| Lệnh kit báo "không thấy … trong lời đọc" | Lỗi của cảnh, không phải của máy; phim ví dụ không gặp lỗi này |
| Phim ví dụ `dien-xuat`, `hinh-moi` báo thiếu ảnh nhân vật | Hai phim này cần chân dung CEO trong design system, không có trong gói (xem `assets/characters/README.md` của kit). Bộ test không dùng hai phim này |

## Quyền dùng

Kit, skill, luật và gu AD trong gói là tài sản của Bluebolt Media, gửi để Học Viện test nội bộ cho khóa AI cho CEO. Không chia sẻ ra ngoài trong lúc hai bên chưa chốt cách chuyển giao. Font trong kit (Wix Madefor Display, JetBrains Mono, Fraunces) dùng giấy phép SIL Open Font License.

Các link claude.ai trong skill và luật là trang riêng của Bluebolt; cần mở trang nào thì báo Bluebolt chia sẻ.

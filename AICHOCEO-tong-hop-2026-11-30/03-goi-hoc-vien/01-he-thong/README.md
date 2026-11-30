# 01 · Lớp kể chuyện: vì sao video ra như slide, và bộ luật chặn nó

Kit (thư mục 02) chỉ dựng đúng những gì cảnh được viết ra. Video ra như "slide có hiệu ứng" là do lớp trước kit: kịch bản và KB phân cảnh viết theo kiểu mỗi ý một trang, chữ hiện dần. Thư mục này là lớp đó.

## Ba dấu hiệu của "animated slide"

| Dấu hiệu | Luật chặn | Máy đo được không |
|---|---|---|
| Hình đứng yên trong lúc giọng vẫn đọc | Luật 23 (đổi sau tối đa khoảng 4 giây), 24 (cảnh trên 8 giây có cú camera có lý do) | Có: `film` tự in bảng hình đứng; mã DUNG_LAU, CAMERA |
| Chữ chép lại lời đọc thay vì có hình | S29 (mỗi câu một vật để vẽ), S30 (chữ trên hình là từ khóa), G2 (cụ thể thắng trừu tượng) | Không: soát ở KB phân cảnh |
| Ý mới cắt sang trang mới, thông tin "hiện lên" giữa khung đứng yên | Luật 11, 13, 16, 25 (mỗi nhịp một dải không gian, camera đi tới thông tin mới), câu tự chấm 11 | Một phần: chỉ xem bằng mắt |

## Dây chuyền chữ → hình

1. **Script** viết theo `luat/luat-viet-script.md`. Câu nào không có vật để vẽ thì sửa ở đây, đừng để người dựng phải bịa ẩn dụ.
2. **KB phân cảnh bằng skill `aichoceo-viet-kb-phan-canh` (bản demo):** đi từ lớn xuống nhỏ: câu chuyện bằng hình của cả bài, khuôn vào–ra mỗi đoạn (mặc định D + C), bản đồ thế giới mỗi nhịp, đặt lời lên chặng, nhịp hình khoảng 4 giây, camera có lý do, rồi mới tra từng vật trong Từ điển hình. Kết quả: bảng cảnh có cột Ý đồ, Chặng · Camera, Nhịp hình, kèm số tự đo. Ví dụ đầu ra: `vi-du/KB-thu-7.3-nhip-5.md`.
3. **Soát KB bằng phép thử slide** (mục 7 của skill): thông tin mới của mỗi cảnh phải nằm sẵn trên bản đồ và camera đi tới nó, không "hiện lên" giữa khung đứng.
4. **Tự chấm trên KB** (câu 1–3 của `luat/gu-ad-ai-for-ceo.md`) trước khi dựng, rồi animatic, AI Tester, Cổng Bản phác thảo.
5. **Dựng** bằng kit (skill `aichoceo-dung-animation-bang-code`), máy kiểm `check`, tự chấm câu 4–13, người chấm độc lập, Cổng QC.

## Trong thư mục

| Đường dẫn | Dùng để |
|---|---|
| `skills/aichoceo-viet-kb-phan-canh/` | **Bản demo, chưa AD duyệt.** Viết KB phân cảnh từ lời đọc theo cách chống slide, rút từ các phim thử 2.4, 7.3 và Bài 2; đã sửa theo lần dựng thử 7.3 nhịp 5 (17/11) |
| `vi-du/KB-thu-7.3-nhip-5.md` | KB do skill demo viết cho một đoạn chưa từng làm ví dụ (7.3 nhịp 5), kèm số tự đo và bảng tự chấm; đầu file ghi kết quả dựng thử và 6 chỗ skill đã sửa sau đó |
| `skills/aichoceo-quy-trinh-video-nguoi-ai/` | Quy trình 5 cổng, 6 nhịp, 5 khung A–E, bước dịch lời sang hình, mẫu KB phân cảnh |
| `skills/motion-graphic-ke-chuyen/` | Kiến thức nghề: dịch chữ sang hình, kể bằng chuyển động, dẫn mắt, nhịp, chọn kỹ thuật |
| `skills/ai-for-ceo-tu-cham/` | Tự chấm 13 câu theo gu AD, người chấm độc lập |
| `skills/aichoceo-dung-animation-bang-code/` | Dựng bằng kit (dùng cùng thư mục 02) |
| `luat/luat-chuyen-dong-va-bo-cuc.md` | Luật chuyển động 1–26, luật bố cục 1–10, thông số dùng chung |
| `luat/gu-ad-ai-for-ceo.md` | Gu AD G1–G8, thứ tự ưu tiên, 13 câu tự chấm |
| `luat/luat-viet-script.md` | Luật viết script S1–S32 và bảng soát trước khi thu |
| `luat/ai-tester-prompt.md` | Prompt soát độc lập chạy trên ChatGPT hoặc Gemini |

## Lưu ý khi cài skill

- Bốn thư mục `skills/` là skill của Claude (mỗi thư mục một `SKILL.md`). Cài vào tài khoản Claude của Học Viện ở phần cài đặt Skills, hoặc để trong `.claude/skills/` của thư mục làm việc khi chạy Claude Code.
- Skill trỏ tới nhiều trang claude.ai (design system, Từ điển hình, doc Dịch lời sang hình, kit, KB mẫu) và tới file trong project AI CHO CEO của Bluebolt. Các trang đó đang riêng tư; Bluebolt cần chia sẻ cho tài khoản của Học Viện, hoặc Học Viện dùng bản chép trong thư mục `luat/` này.
- Kit trong gói này lấy từ thư mục 02, không lấy từ artifact kit như mục 0 của skill dựng: đặt `PYTHONPATH` tới `02-kit/aichoceo-kit` (file `03-test-mac/env.sh` làm việc đó).
- Skill `aichoceo-viet-kb-phan-canh` là bản demo ngày 17/11/2026: gom phần viết KB đang nằm rải ở skill quy trình, skill motion và gu AD. Thử trên bài thật rồi gửi góp ý về Bluebolt (mục 5 của `03-test-mac/MAU-BAO-CAO.md`).
- Đổi 17/11/2026: Học Viện không dùng After Effects. Cả bài dựng bằng code tới bản final; không có nhánh giao animator, không có grain hay bước tinh chỉnh sau khi xuất (skill dựng mục 6, skill quy trình bước 4 và 5). Nhân vật chỉ diễn trong giới hạn của kit; KB không viết hành động kit không làm được.
- Đổi 17/11/2026: thẻ Câu hỏi của CEO là một vật trên dải thế giới của nhịp, không dán ở vùng đầu (luật bố cục 3 trong `luat/luat-chuyen-dong-va-bo-cuc.md`; skill quy trình, skill dựng và skill Viết KB đã theo). Lý do: thẻ dán cố định nằm đè lên thế giới mỗi khi camera đi, làm đứt cú máy liền mạch. Vùng đầu chỉ còn nhãn cảnh, tiêu đề nhóm; bộ kiểm thử cho vùng đầu: `02-kit/aichoceo-kit/tools/kiem_vung_dau.py`.
- Thử nhanh: cài skill, đưa Claude lời đọc đã duyệt của một đoạn (30–90 giây) cùng câu hỏi của CEO và câu hỏi nhỏ của đoạn, nhắn "viết KB phân cảnh cho đoạn này". So đầu ra với `vi-du/KB-thu-7.3-nhip-5.md`.

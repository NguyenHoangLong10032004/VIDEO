---
name: "aichoceo-viet-kb-phan-canh"
description: "Viết KB phân cảnh (storyboard) cho video bài giảng AI cho CEO từ lời đọc đã duyệt, theo cách chống \"slide có hiệu ứng\" rút từ các phim thử 2.4, 7.3 và Bài 2. Dùng khi cần lên KBPC, storyboard, dịch lời sang hình, sửa KB bị chê tĩnh, như slide hay abstract, hoặc khi đội nội dung, Học Viện cần KB cho một bài."
---

# AI cho CEO · Viết KB phân cảnh

> **Bản demo 17/11/2026, chưa qua AD duyệt.** Đã sửa theo lần dựng thử 7.3 nhịp 5 (mục "Vì sao", "Phép thử dựng được" ở mục 7) và theo quyết định thẻ Câu hỏi của CEO nằm trên dải thế giới (17/11). Dùng để thử; góp ý gửi về Bluebolt. Đường dẫn `claude/...` là file trong project AI CHO CEO của Bluebolt; ở gói này, bản chép nằm trong `01-he-thong/luat/`.

Skill này biến lời đọc đã duyệt của một bài (hay một đoạn) thành KB phân cảnh (KBPC) để dựng. Nó nằm ở bước Bản phác thảo của skill `aichoceo-quy-trinh-video-nguoi-ai`, giữa script và dựng (`aichoceo-dung-animation-bang-code`).

Lỗi nó chặn: **video ra như slide có hiệu ứng**. Kit chỉ dựng đúng điều KB viết; KB viết mỗi ý một trang thì phim ra mỗi ý một trang.

## Vì sao làm theo cách này: kết quả các phim thử

| Lần thử | Cách viết KB | Số đo | Góp ý của AD |
|---|---|---|---|
| Phim mẫu bản 1, 2.4 và 7.3 (7/11) | Đi từ câu sang hình: mỗi câu một từ khóa, một hình | Đứng yên 82% và 78% thời lượng; 25 lần đứng liền từ 3 giây, dài nhất 12 giây; 8/30 cảnh có camera, đẩy tối đa 1,08 | "Không có bất kì di chuyển camera nào, hình đứng cũng rất nhiều" |
| Bản 2b, cùng lời (7/11) | Bản đồ thế giới mỗi nhịp, đặt lời lên chặng | 7.3 C09–C19: 1 → 10 cú camera trong khoảng 56 giây, đứng liền dài nhất 6,8 → 2,2 giây. 2.4 C34: 0 → 3 cú camera, 5,9 → 1,6 giây. Người chấm độc lập: 5/10 → 7/10 và 4/10 → 7/10 | Chọn tiếp năm phương án |
| Năm phương án A–E cho cùng lời (7/11) | A một mặt phẳng, B trên file thật, C đi theo một trường hợp, D đi vào từ chấm câu hỏi, E đối chiếu hai phía | Bảng so ở mục 3 | Đề xuất ghép D + C; AD cho dựng tiếp |
| D + C, 2.4 C34 (8/11) | D làm cú vào và cú ra, C làm phần trong | Prototype 1080p: tự kiểm Đạt, đứng liền dài nhất 2,0 giây, 3 cú camera | Dựng tiếp thành bản dài |
| D + C bản dài dc2–dc3 (8/11) | Thông tin mới "hiện lên" giữa khung đứng; cuối đoạn lùi bày cả cột | Tự kiểm của kit vẫn Đạt | "Như animated slide"; "dàn trải như slide, ta có viết rule rồi mà" |
| dc4–dc6 (8–9/11) | Ba câu nằm sẵn trong một cột, camera trượt tới câu ③; bỏ cú lùi toàn cột; bỏ cú đi xuyên ×20 | Mọi cú camera trong 1,0–1,1 | Luật 25 tính ở cấp nhịp; chữ không tràn thẻ |
| Dựng thử KB 7.3 nhịp 5 viết bằng skill này (17/11) | Đúng KB, mốc ước lượng, cả nhịp một thế giới, năm cảnh nối không thấy cắt | Đứng liền dài nhất 3,0 giây (KB hứa 3,0); 20 cú camera, 16 cú mỗi phút; đứng 49% thời gian có lời (bản 1: 82% và 78%); tự kiểm của kit 0 Chặn | Chưa qua AD. Tự soát: C27–C28 vẫn như slide (sân trống, ba chip xếp cột); phải lệch KB 6 chỗ, nay thành luật ở mục 2–7. Thẻ Câu hỏi dán ở vùng đầu nằm đè lên thế giới 6 đoạn; anh chọn đưa thẻ Câu hỏi lên dải thế giới: "nó sẽ cho cảm giác seamless hơn" (mục 4) |

Hai bài học chính:
1. **Bắt đầu từ hình lớn** (câu chuyện, thế giới, chặng, camera), rồi mới tra từng vật. Cột Từ khóa → hình là hệ quả, không phải điểm bắt đầu.
2. **Máy kiểm Đạt chưa đủ.** dc2–dc3 Đạt mọi phép đo mà AD vẫn thấy slide: lỗi nằm ở chỗ thông tin mới hiện giữa khung đứng, không nằm sẵn trên dải. Phép thử slide ở mục 7 bắt lỗi này trên KB, trước khi dựng.
3. **KB phải dựng được.** Lần dựng thử 7.3 nhịp 5 phải lệch KB 6 chỗ: cú ra đặt trước chỗ lời còn cần thế giới, mốc trôi, thẻ câu hỏi ở vùng đầu đè lên thế giới, sân trống, mascot dời sang bên mà không có gì vào chỗ, thẻ không lọt cửa cuốn. Phép thử dựng được ở mục 7 bắt các lỗi này trên KB.

## 0. Đọc trước

Không đọc được gu AD và luật brand thì dừng và báo, không viết theo trí nhớ.

- **Lời đọc đã duyệt** của bài, và brief: câu hỏi của CEO, 2–3 câu nhỏ (chấm ① ② ③ trên thẻ Câu hỏi của CEO), khung A–E, case, mảnh Blueprint.
- **Luật brand và chuyển động:** `claude/luat-brand-chuyen-dong-ai-for-ceo.md` trong project AI CHO CEO. Nhất là luật 9–16, 23–26, luật bố cục 2, 3, 5, 7, 10.
- **Gu AD:** `claude/gu-ai-for-ceo.md` (G1–G8, 13 câu tự chấm, bảng góp ý dc2–dc3).
- **Luật script:** `claude/luat-viet-script-ai-for-ceo.md` (S14, S29–S31).
- **Từ điển hình:** https://claude.ai/artifact/V2JPqVpcLJdsTj4urnwgSu. Từ điển âm thanh: mục Âm thanh của luật brand.
- **Ví dụ:** doc "KBPC năm phương án" (https://claude.ai/artifact/MZ3aCJzz6foUQnTgMgwALU, mục Bản ghép D + C); tab "Bản 2 · Đề xuất hình chủ động" của doc Dịch lời sang hình (https://claude.ai/artifact/QF8CdF8tE3wBJ7gMwCk2BD).
- Kiến thức nghề chung: skill `motion-graphic-ke-chuyen`, mục 1–4.
- Dùng ngoài Bluebolt (gói Học Viện): các luật trên nằm ở `01-he-thong/luat/`; link claude.ai cần Bluebolt chia sẻ.

## 1. Soát lời trước khi dịch

Phần lớn cảnh "slide" sinh ra từ lời. Lời đã khóa thì không tự sửa; ghi vào bảng "Báo đội nội dung" ở cuối KB.

- **S29:** câu không có vật để vẽ (toàn khái niệm). Đây là chỗ hình phải bịa ẩn dụ (F30, F35 Bài 2: "abstract quá").
- **S14:** danh sách đọc quá ba mục. Hình liệt kê, lời nói tên nhóm.
- **S30:** câu định in nguyên văn lên hình. Chữ trên hình là từ khóa; ngoại lệ là câu trích và câu hỏi cần nhớ.
- **Đ5:** dữ liệu bất thường trước giây 10, câu hỏi của CEO trước giây 30.
- **Đ1:** mỗi câu hỏi nhỏ được đọc lại nguyên văn trước phần trả lời. Đó là chỗ đặt cú vào của khuôn D.
- **Đ9:** tên đã có hình (ba cửa, bản đồ năng lực, Câu hỏi của CEO, Blueprint) đổi chữ là đổi hình.
- **S19:** một chữ chỉ hai vật thì hình phải vẽ hai vật cùng tên. Ví dụ 7.3: "ô" vừa là vùng của ma trận, vừa là chỗ trong ngân sách.

## 2. Tám bước, từ lớn xuống nhỏ

1. **Câu chuyện bằng hình** (cả bài, 3–5 câu): vật nào đi suốt bài, điểm xoay ở đâu, khoảnh khắc "xong" của bài là gì. Ví dụ 2.4: thẻ Câu hỏi của CEO với ba chấm được tích dần; ô dữ liệu nét đứt sinh ra ở câu ② rồi chặn công tắc quyết định ở ④; bài khép bằng chính ba câu đó, thành phiếu nhiệm vụ.
2. **Khuôn vào–ra của mỗi đoạn** (mục 3): đoạn trả lời câu nhỏ nào thì mở bằng cú vào chấm của câu đó và kết bằng cú ra về chấm đó, chấm đổi trạng thái.
3. **Bản đồ thế giới, mỗi nhịp một bản:** một mặt phẳng rộng hơn khung, chia thành chặng; ghi chỗ của từng chặng trên dải và đường camera đi. Thông tin mới **nằm sẵn** trên dải; camera đi tới nó. Chỉ cắt hay trượt cảnh khi đổi nhịp (luật 25). Ghi chỗ của **thẻ Câu hỏi của CEO** trên dải (thường ở đầu dải, nơi cú vào và cú ra đi qua) và đường camera trở lại nó khi lời nhắc câu hỏi (mục 4). Vùng đầu chỉ còn nhãn cảnh, tiêu đề nhóm khi cần; khi có, ở mọi khung camera đứng dải 100–220 px dưới chúng phải trống, kể cả trục, viền vùng, đường kẻ (kit 0.7.2 chỉ bắt chữ bị đè, nên đường kẻ lọt qua khe giữa các chữ). Không vẽ chặng nào trống chờ vật tới: một "sân" trống là một trang mới (7.3 C27–C28).
4. **Đặt lời lên bản đồ:** mỗi đoạn lời rơi vào một chặng. Đoạn lời dài hơn số thay đổi của chặng thì thêm hình phụ lấy từ chính lời (chip từ khóa, icon có trong từ điển, đổi trạng thái, làm nổi), không kéo dài khung đứng. Lý do của một lựa chọn cho hiện trên hình đã có trước (vị trí trên trục, vùng của ma trận đang chứa thẻ đó); chip chỉ thêm khi hình chưa nói được, và không xếp quá hai chip thành cột (ba chip dọc đọc như gạch đầu dòng, 7.3 C28).
5. **Nhịp hình theo giây:** khoảng 4 giây một thay đổi thấy được (vật vào, đổi trạng thái, đổi bố cục, làm nổi, camera đi; thở và chớp mắt không tính). Khung cần đọc đứng theo 17 ký tự mỗi giây cộng 1 giây, ghi "đọc". Cảnh giảng khoảng 4 giây; cảnh làm việc 4–10 giây; dài hơn 10 giây thì chia chặng (luật 23, 26). Vật phải nằm sẵn trên đường ít nhất 1,5 giây trước chữ đầu tiên dùng tới nó; ít hơn thì cho nó lên đường từ cảnh trước (7.3 C26: chỉ 1,4 giây từ đầu cảnh tới «cửa giá trị»).
6. **Camera có lý do** (mục 4): cảnh trên 8 giây có ít nhất một cú, ghi lý do; camera đứng khi thẻ đang vào, đổi trạng thái hay đang được đọc (luật 11, 24).
7. **Âm thanh** theo từ điển âm thanh: mỗi cú sang chặng có `chuyen_chang`; chữ, nhãn, giả định, câu chốt vào im lặng; mỗi chặng tối đa hai tiếng.
8. **Sau cùng mới tra từng vật** (mục 5) và điền cột Từ khóa → hình.

## 3. Chọn khuôn cho từng đoạn

Mặc định là **D + C** (đề xuất 7/11, AD cho dựng tiếp thành phim mẫu từ 8/11): D làm cú vào và cú ra, C làm phần trong.

- **D · Đi vào từ chấm câu hỏi, trở về chấm đó.** Mở bằng zoom-through vào chấm của câu nhỏ trên thẻ Câu hỏi của CEO (tối đa 0,8 giây); kết bằng zoom-through ngược về đúng chấm (0,8 giây); chấm đổi trạng thái: dấu tích nếu trả lời được, vẫn nét đứt nếu chưa, mảnh còn thiếu treo dưới chấm. Bài nào cũng có thẻ Câu hỏi với 2–3 câu nhỏ, nên đây là khuôn chung cho 40 bài và là chữ ký zoom-through của luật 26. **Cú ra đặt sau chữ cuối cùng còn cần thế giới:** dò lời sau chỗ định ra; vật nào của thế giới còn được nhắc thì dời cú ra xuống sau nó (7.3 nhịp 5: KB đặt cú ra ở «Vậy», nhưng «Còn chatbot… chưa làm» vẫn cần ma trận). Câu hỏi lớn đọc nguyên văn trước cú ra thì camera đi tới thẻ Câu hỏi trên dải, làm nổi câu ở đó, rồi trở lại thế giới; không cần ra sớm.
- **C · Đi theo một trường hợp.** Phần trong: mỗi lúc một vật, chữ và số ở cỡ chữ chính; làm trọn **một** trường hợp có số thật (một đơn hàng, một đề xuất) trước, rồi mới nhân ra cả nhóm. C sửa được cỡ chữ trên điện thoại, lỗi người chấm độc lập báo Bắt buộc sửa ở bản 2b.
- Dùng khuôn khác khi nội dung hợp hơn:

| Khuôn | Hợp khi | Rủi ro đã gặp |
|---|---|---|
| A · Một mặt phẳng, vật biến hình | Vật này biến thành vật kế tiếp (bảng chấm → ma trận; viền cột Giá trị → trục dọc) | Đổi cỡ khung nhiều lần; nhãn nhỏ |
| B · Trên file thật | CEO sẽ tự làm lại (khung D, E): bảng tính, giao diện thật trong khung demo | Giống video hướng dẫn phần mềm; ô bảng tính nhỏ trên điện thoại |
| E · Đối chiếu hai phía | Cảnh chốt có đối lập (Làm trước / Chưa làm), khung C | Hai phía hiện trước khi lời nói tới; mỗi bên hẹp |

- Khuôn D cần 2–3 câu nhỏ, vì mỗi câu là một cánh cửa. Brief chưa có thì đề xuất một câu cho đoạn đang viết, ghi [PO?], và viết tiếp; đừng để KB chờ.
- Mỗi đoạn tối đa 2 cú zoom-through (vào và ra); zoom-through lặp nhiều lần trong một đoạn thành trò (dc6 bỏ cú đi xuyên ×20).

## 4. Camera: luật đã kiểm trên phim

- **Lý do là một trong bốn:** đẩy cùng chủ thể đúng lúc nó sáng lên (luật 2); theo vật dẫn sang chặng sau, trễ 0,1–0,2 giây (luật 11); lùi ra toàn cảnh ở cuối khung (luật 16); đi dọc câu (luật 10). Cú đẩy chậm 1,05–1,1 suốt cảnh làm việc cũng tính. Không có lý do thì không đi.
- **Ý mới thì camera đi tới, thông tin không hiện lên.** Ví dụ dc4: lời "chuyển sang câu hỏi cuối cùng" → ba câu nằm sẵn trong một cột, camera trượt qua ① ② rồi dừng ở ③.
- **Không lùi ra bày cả sơ đồ, nhiều cụm cùng lúc.** Cần toàn cảnh thì lùi ở cuối, và sau khi lùi chữ vẫn từ 32 px (luật 16, luật bố cục 8). Cú lùi toàn cột ở dc3 bị chê "dàn trải như slide".
- **Mức:** trong cảnh 1,0–1,1 là đủ; đẩy tối đa 1,32; zoom-through tới 1,7 chỉ ở cú vào và cú ra. Kiểm cụm còn trong lề sau khi đẩy: C34 bỏ cú đẩy ở giây 7,8 vì cụm rộng 1.620 px, đẩy thêm là ra ngoài lề.
- **Thẻ Câu hỏi của CEO nằm trên dải thế giới, không dán ở vùng đầu** (anh chọn 17/11, phương án C: "nó sẽ cho cảm giác seamless hơn"). Lý do: thẻ dán cố định trên màn hình nằm đè lên thế giới mỗi khi camera đi (phim thử 7.3 nhịp 5 có 6 đoạn, dài nhất 5 giây lúc camera đứng), và thu gọn hay mở ra liên tục cũng là một lớp động không thuộc thế giới. Cách làm: đặt thẻ ở đầu dải của nhịp; cú vào và cú ra của khuôn D đi qua chấm trên chính thẻ đó. Giữa nhịp, lời nhắc lại câu hỏi hay điền vào câu hỏi (vd hai chỗ trong ngân sách) thì camera đi tới thẻ theo vật dẫn (thẻ được chọn bay về chỗ của nó trên thẻ Câu hỏi, camera theo sau), hoặc thẻ Câu hỏi đi theo tới chặng đang kể. Vùng đầu chỉ còn nhãn cảnh, tiêu đề nhóm: cú đẩy làm cụm chạm chúng thì lía ngang hay đẩy nhẹ hơn (luật bố cục 3).

## 5. Dịch từng vật: luật từ góp ý AD

- **Cụ thể thắng trừu tượng (G2).** Màn hình thật, chữ thật đúng ví dụ đang kể: một đơn hàng có mã, một dòng có số tiền. Không khung xám thanh xám, cửa, vòng mũi tên, mạng icon không tên. (F30 Bài 2 lưới 3 × 2 màn hình thật thay hàng sáu khung xám; dc: thông tin đơn thành màn hình chi tiết đơn.)
- **Không chế ẩn dụ ngoài từ điển.** F31: "tại sao minh họa cho Lập trình lại là cái cửa vậy" → cửa sổ code có trong từ điển.
- **Quan hệ thành bố cục.** Đối lập → hai vế đối xứng trên cùng một việc thật (F35 bản B). Câu hỏi và câu trả lời là hai vật riêng, nối bằng chuyển động: đường kẻ chạy ra từ thẻ câu hỏi, chấm AI ở đầu đường, chạm thẻ kết luận bên cạnh (dc4).
- **Thứ tự hình theo thứ tự ý (G3).** Kết quả không hiện trước khi phân tích xong; câu hỏi hiện trước câu trả lời; ranh giới hiện trước vật dùng tới nó.
- **Biến hình thay cho xuất hiện mới (luật 13).** Hình sinh từ thứ đã có rồi trở về đó. Chỉ biến hình khi hai thứ thật sự là một.
- **Điều cần nhớ trông khác thông tin thường (G5):** thẻ ghi nhớ, dấu hỏi lớn, bong bóng suy nghĩ của CEO.
- **Số, tên riêng, khẳng định giữ là chữ;** chữ trên hình là từ khóa (S30).
- **Một hệ (G4):** cùng ý cùng hình cả phim; tra từ điển trước. Hình mới ghi "mới · Chờ prototype" và gom vào bảng "Hình cần có trước khi dựng"; AD chỉ duyệt hình mới trên prototype 1080p trong ngữ cảnh bài thật.
- **Bố cục khả thi trên điện thoại:** chữ chính từ 54 px, chữ khác từ 32 px, icon từ 48 px, icon chính 88 px; một thẻ chính viền 6 px; câu chốt ở vùng chốt 880–940 px; cụm chính rộng từ 8 cột; không đặt chữ cần đọc trong 950–1040 px (phụ đề). Ước bề ngang ngay trên KB: C34 có bảy bậc thác trên 1.640 px, mỗi bậc khoảng 200 px, vừa nhãn 32 px.
- **Bốn hình đã duyệt dùng đúng nghĩa:** giả định (ô nét đứt), lỗi có thể có (vòng mực và icon cảnh báo), CEO kiểm chứng (đọc, gật, dấu tích), cổng cửa cuốn (nhịp phán đoán; kẹt thì cửa nét đứt, phương án lắc, pill lý do; cửa rộng 134 px nên thẻ không đi qua: thẻ đứng ở đầu đường, đồng xu của thẻ đi qua cửa như hình AD đã duyệt; thẻ sau đi cùng đường thì cửa hạ lại trước). Không mượn hình đã duyệt cho nghĩa khác: thứ "đang chờ", "chưa có" là pill hay ô nét đứt thường, không phải hình Giả định. Tiếng cũng vậy: `dau_tich` chỉ cho người kiểm chứng; đóng một câu hỏi thì im lặng.
- **Nhân vật chỉ làm những gì kit làm được** (gói Học Viện không có After Effects): CEO và người trong thẻ chân dung gật, lắc, nghiêng đầu, nhìn sang, nhận ra, nghiêng người (rig lưới, tối đa hai nhịp mỗi cảnh); mascot đổi tư thế bằng thay hình. Không viết vào KB hành động cần tay, thân, toàn thân hay đi bộ; để vật làm thay người, hoặc ghi "mới · Chờ prototype" nếu thật sự cần một tư thế mới.
- **Mascot nhường sân khấu (luật 5)** chỉ ghi "dời sang bên" khi có thứ vào chỗ mascot vừa rời; không có thì mascot bay tới ngang tầm thứ nó đang nói tới (7.3 C27: dời sang bên mà không có gì vào thì khung lệch tâm và cú dời không có ý đồ).

## 6. Định dạng KB

**Đầu KB:** bài · khung A–E · câu hỏi xuyên bài · câu nhỏ ① ② ③ · thời lượng ước (theo mốc ước của kit) · case · mảnh Blueprint.

**Câu chuyện bằng hình:** 3–5 câu (bước 1).

**Mỗi nhịp:** một khối "Bản đồ thế giới": các chặng theo thứ tự trên dải (tên, vị trí so với chặng trước), đường camera, cú vào và cú ra, chỗ của thẻ Câu hỏi của CEO trên dải, vùng đầu nếu có (nhãn cảnh, tiêu đề nhóm).

**Bảng cảnh**, mỗi cảnh một dòng:

`Cảnh | Nhịp | Mốc | Lời đọc | Từ khóa → hình | Hình | Ý đồ | Chữ trên hình | Chuyển động chính | Chặng · Camera | Nhịp hình | Âm thanh`

- **Mốc:** ước như kit (`python3 -m aichoceo.align uoc-luong loi-doc.txt`: 0,24 giây mỗi âm tiết, nghỉ sau dấu phẩy và dấu chấm), cộng khoảng dừng chủ ý (dừng suy ngẫm), làm tròn 0,1 giây. Không tính theo 180 âm tiết mỗi phút: chậm hơn nhịp đọc nên mốc trôi (7.3 nhịp 5: KB 77 giây, ước của kit 72,5 giây). Có giọng thật thì đặt theo chữ.
- **Từ khóa → hình:** từ được chọn · cách dịch (vật, hành động, bố cục, nhịp và màu, giữ là chữ) · dòng từ điển hay "mới".
- **Ý đồ:** bắt buộc, một câu gắn với một chữ trong lời (G1).
- **Chuyển động chính:** ghi trước "động", "đứng" hay "động rồi đứng", rồi từng nhịp: mốc · «chữ trong lời» mà chuyển động bám vào. Thẻ: [VÀO] [RA] [NẢY] [TỰ VẼ] [BIẾN HÌNH] [TÁCH] [GỘP] [MỜ LÙI] [SÁNG LÊN] [THU NHỎ] [ĐỔI TỪ] [LÀM NỔI]; thành phần có sẵn [ĐỌC] [AI LÀM] [AI TRẢ LỜI] [TÍCH] [GIẢ ĐỊNH] [LỖI] [CỬA LÊN] [CỬA KẸT]. Chữ vào kiểu A, B, C (luật 9), không gõ từng ký tự.
- **Chặng · Camera:** chặng nào trên bản đồ; camera đi đâu và vì sao (một trong bốn lý do); "đứng" kèm lý do, "đọc", hay "suy ngẫm" (khoảng lặng không lời sau lượt mascot nhắc dừng; mascot vẫn thở).
- Lấy đà (luật 19), vòng cung (luật 21) và lò xo đi kèm sẵn khi vật bay; không cần thẻ riêng, chỉ ghi khi muốn khác mặc định.
- **Nhịp hình:** mốc từng thay đổi thấy được, ví dụ "0,0 · 2,5 · 5,9 · 9,6 · 11,0".
- **Âm thanh:** tên trong chín tiếng (`vao_khung`, `ai_lam_viec`, `ai_xong`, `dau_tich`, `loi`, `chuyen_chang`, `cua_cuon_mo`, `cua_cuon_ket`, `chuyen_nhip`).
- Người nói: [CG] chuyên gia (chỉ có giọng), [MASCOT] xưng "mình". Nhãn chờ: [CG?], [PO?], [Quay thật].

**Ví dụ đã dựng thành prototype (2.4 C34, D + C, 8/11):**

| Mốc | Lời đọc | Hình | Camera | Ý đồ |
|---|---|---|---|---|
| 0–1,2 s | Doanh nghiệp còn thiếu… | Chấm ③ của câu hỏi "Có nên tăng ngân sách bán hàng?" sáng, rời vùng đầu ra giữa khung | Zoom-through vào chấm ③ (0,8 s) | Câu ba mở ra từ đúng chỗ của nó trong câu hỏi lớn |
| 1,2–2,5 s | …hai thông tin quan trọng: | Bên trong: dòng CAP-09 của đơn DH2500688 thành thác nước, năm bậc nằm sẵn: giá niêm yết, trừ chiết khấu, doanh thu, trừ giá vốn, lãi gộp | Đứng (camera vừa vào tới) | Một đơn có số thật: CEO thấy tiền đi đâu |
| 2,5–5,9 s | chi phí giao hàng và hạn thanh toán của khách dự án. | Bậc "− Chi phí giao hàng ?" nét đứt hiện đúng chữ đọc; pill "Hạn thanh toán ?" kèm icon Lịch | Đứng | Hai thứ thiếu nằm đúng chỗ của chúng |
| 5,9–9,6 s | Nếu chưa có hai thông tin này, CEO vẫn chưa thể biết | Cột cuối "Lợi nhuận thực ?" nét đứt; thẻ chân dung CEO bước vào, nhìn sang cột | Lia theo CEO bước vào (luật 2) | Người quyết định đứng trước con số không có |
| 9,6–11 s | kênh dự án thực sự mang lại | CEO lắc đầu nhẹ, không có dấu tích | Đứng | Không kiểm chứng được thì chưa quyết |
| 11–13 s | bao nhiêu lợi nhuận. (dừng 0,6 s) | Thác nước thu về chấm ③; hai mảnh nét đứt treo dưới chấm; chấm ③ vẫn nét đứt | Zoom-through ngược ra chấm ③ (0,8 s) | Câu ba trở về mà chưa đóng được; mảnh thiếu đi theo câu hỏi sang cảnh sau |

**Trước và sau trên cùng lời (7.3 C09–C11):**

| Lời | Bản 1 (slide) | Bản 2 |
|---|---|---|
| "Thước đo ở đây gồm năm tiêu chí" | Bảng trống đứng; năm tiêu đề hiện | Năm thẻ đề xuất nằm sẵn bên trái mặt phẳng xếp thành năm hàng bằng đổi bố cục; năm tiêu đề cột trượt vào |
| "chia làm hai nhóm" | Đứng | Cột Giá trị tách ra; camera đẩy vào cột cùng lúc viền màu nhấn tự vẽ |
| "Nhóm thứ nhất chỉ có giá trị: làm xong, công ty được gì" | Đứng | Chip "Công ty được gì?" trồi lên dưới tiêu đề Giá trị (hình phụ lấy từ lời) |
| "Giá trị sẽ là trục dọc…" | Bảng dời trái; hai trục tự vẽ | Camera lùi ra, ma trận nằm sẵn bên phải; viền cột Giá trị biến thành trục dọc |

Bản 1 có khoảng 6 thay đổi trong 32 giây, không có camera; bản 2 khoảng 14 thay đổi và 4 cú camera, cùng lời, không thêm hình ngoài từ điển.

**Cuối KB:**
- **Số tự đo** (tính trên cột Nhịp hình): khoảng đứng dài nhất khi có lời, số cảnh trên 8 giây không có camera, cú camera mỗi phút, số hình mới.
- **Hình cần có trước khi dựng:** hình · dòng từ điển · trạng thái · dùng ở cảnh nào.
- **Báo đội nội dung** (mục 1) và **Chỗ cần CG, PO xác nhận**.

## 7. Tự chấm trước khi gửi

Không gửi KB nào khi chưa chấm (bài học dc2–dc3: gửi khi chưa chấm nên AD phải nhắc lại luật đã viết).

1. **Đếm trên cột Nhịp hình:** không khoảng nào quá 4 giây khi có lời, trừ khung ghi "đọc"; mỗi cảnh trên 8 giây có camera và lý do; cảnh trên 10 giây đã chia chặng.
2. **Phép thử slide:** đọc lần lượt từng cảnh. Thông tin mới của cảnh đã nằm trên bản đồ từ trước chưa, và camera có đi tới nó không? Nếu nó "hiện lên" giữa khung đứng, hay cảnh sau không sinh từ thứ có ở cảnh trước, thì làm lại bước 3 cho nhịp đó.
3. **Phép thử dựng được** (từ lần dựng thử 7.3 nhịp 5): (a) sau cú ra, lời còn nhắc vật nào của thế giới không; (b) mỗi vật đã nằm sẵn trên đường từ 1,5 giây trước chữ đầu tiên dùng tới nó chưa; (c) có thứ gì dán cố định lên màn hình mà thế giới trượt qua dưới nó không: thẻ Câu hỏi phải nằm trên dải; nhãn cảnh, tiêu đề nhóm thì dải 100–220 px dưới chúng trống ở khung camera đứng, kể cả đường kẻ, trục, viền; (d) chặng nào trống chờ vật tới, cột nào quá hai chip; (e) mascot dời sang bên thì có gì vào chỗ đó không; (f) vật đi qua hình đã duyệt có vừa hình đó không (thẻ không lọt cửa cuốn).
4. **Tắt tiếng đoán ý (G1):** chỉ đọc cột Hình và Chữ trên hình của ba cảnh bất kỳ, đoán được câu đang nói không?
5. **Câu tự chấm 1–3, 11, 12** của skill `ai-for-ceo-tu-cham` trên KB; khung khái niệm, so sánh, câu hỏi lớn có 2–3 phương án và một đề xuất.
6. **Người chấm độc lập:** một phiên khác (subagent nếu có) chỉ nhận KB, lời đọc và gu AD, không nhận lời giải thích của người viết; chấm từng cảnh, liệt kê lỗi cụ thể.
7. Gửi KB kèm bảng số tự đo, kết quả tự chấm và người chấm độc lập.

## 8. Sau KB

- Animatic theo KB, pre-test, AI Tester, Cổng Bản phác thảo: skill `aichoceo-quy-trinh-video-nguoi-ai`.
- Dựng bằng `aichoceo-dung-animation-bang-code`. Lệnh `film` và `dung` của kit đo lại luật 23, 24 trên phim; số trên phim phải bằng hoặc tốt hơn số KB đã hứa. Lệch thì sửa KB rồi dựng lại, không vá trên phim. Kit 0.7.2 chưa đo thứ của thế giới nằm dưới vùng đầu: soát bằng mắt trên ảnh mốc cho tới khi kit có phép đo `VUNG_DAU_DE` (bản thử 17/11 bắt được 6 đoạn trên phim 7.3 nhịp 5).
- Mỗi góp ý mới của AD về KB: thêm vào bảng "Vì sao làm theo cách này" ở đầu skill và vào gu AD, qua Nhật ký feedback.

## Nhật ký feedback

Góp ý về skill ghi vào Nhật ký feedback skill (skill `nhat-ky-feedback`); chỉ đưa vào đây sau khi anh duyệt bản tổng hợp thứ bảy.
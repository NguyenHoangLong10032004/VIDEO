---
name: "ai-for-ceo-tu-cham"
description: "Tự chấm KB phân cảnh và bản dựng video AI for CEO theo gu AD trước khi gửi duyệt, chạy người chấm độc lập, và cập nhật bộ ví dụ gu sau mỗi vòng góp ý của AD."
---

# Tự chấm video AI for CEO theo gu AD

Luật brand bắt lỗi đã biết. Skill này bắt phần luật không bắt được: thứ AD thấy "chưa ổn" dù khung không vi phạm luật nào (Bài 2: 8/32 góp ý là "trừu tượng", 4 lần AD hỏi "ý đồ là gì"). Mục tiêu: AD chỉ phải nói mỗi điều một lần; số góp ý lặp lại giữa các bản về 0.

## Nguồn phải đọc

1. `claude/gu-ai-for-ceo.md` trong project AI CHO CEO (nguồn duy nhất của gu, bản chính từ 7/11; bản ở RESEARCH_HUY BÙI là bản cũ, không dùng; trang gu và bản chụp `tai-lieu/gu-ai-for-ceo.md` chỉ là bản sao, ghi ngày chụp, không sửa trực tiếp, khác thì lấy file trong project): thứ tự ưu tiên, gu G1–G8, 13 câu hỏi tự chấm, vòng làm việc. Đọc bằng Projects `project_read`. Phiên không gắn project AI CHO CEO: đọc bản chụp `tai-lieu/gu-ai-for-ceo.md` trong thư mục AICHOCEO trên Mac nếu phiên nối được máy, và nói rõ đang dùng bản chụp; không có cả hai thì dùng bộ ví dụ có hình (mục 3) và các câu 14–20 ở Bước 4, rồi báo AD một dòng rằng chưa đọc được file gu.
2. `claude/luat-brand-chuyen-dong-ai-for-ceo.md` (cùng project, bản chụp ở `tai-lieu/` trên Mac): luật brand, xem trên điện thoại (hai tầng chữ, hai tầng icon), chuyển động 1–26 (23–26 thêm 7/11: hình không đứng quá khoảng 4 giây khi có lời, cảnh trên 8 giây có cú camera, mỗi nhịp một cú máy liền mạch, nhịp cắt theo phim Claude; luật 25 tính ở cấp nhịp), bố cục 1–10. Từ 9/11 cả video dùng một font, không còn chữ có chân Fraunces.
3. Bộ ví dụ có hình: https://claude.ai/artifact/2auaNWG1EYMfCfrbMDaJNQ. Đọc trang bằng Artifact `read`; xem ảnh một cặp bằng Artifact `read` với `path` = `cap/<slug>.jpg` rồi Read file ảnh. Trước khi chấm, mở 3–5 cặp cùng loại với khung đang làm (khung ví dụ → G2; khung có câu cần nhớ → G5; khung sơ đồ → G4, G7).

## Khi nào chạy

- **Trước khi dựng** (KB phân cảnh, khung thử, ý tưởng hình cho style frame): bước 1–2.
- **Trước khi gửi AD một bản dựng**: bước 3–7. Không gửi bản nào chưa qua cả bước 4 và bước 5, kể cả bản nháp dc (gu 8/11: dc2 và dc3 của phim mẫu 2.4 gửi khi chưa tự chấm, nên AD phải nhắc lại luật đã viết).
- **Sau mỗi vòng góp ý của AD**: bước 8.

## Bước 1 · Đọc gu

Đọc gu và thứ tự ưu tiên. Khi hai điều chọi nhau: hiểu đúng ý > một hệ brand > bố cục sạch > chuyển động > đẹp.

## Bước 2 · Mỗi khung một câu

Với từng khung trong KB, viết: "Khung này nói [ý của câu đọc] bằng [thứ CEO nhận ra trong công ty mình]". Nếu vế sau là ký hiệu (khung xám, vòng mũi tên, mạng icon không tên, hình khối, cánh cửa), tìm thứ cụ thể: màn hình có chữ thật đúng ví dụ, người có vai trò, việc có tên, số có đơn vị. Mỗi vật và chuyển động phải viết được ý đồ thành một câu gắn với một chữ trong lời đọc; không viết được thì bỏ.

Viết thêm dòng **"Hình cộng thêm"**: điều hình nói mà lời đọc chưa nói (sức ép "quá nhiều" bằng đống thẻ dày lên, chi phí bằng tờ lịch kín dần, "mục đích khác nhau" bằng ba thước đo khác đơn vị, "sợ bỏ lỡ, sợ chọn sai" bằng lá thư nghiêng như cán cân). Hình chỉ vẽ lại đúng chữ đang đọc (đọc "năm công cụ" thì hiện năm thẻ, hết) là chưa đạt.

Khung khái niệm, so sánh hay câu hỏi lớn: chuẩn bị 2–3 phương án A/B/C, mỗi phương án 2–3 dòng, nói phương án nào mình đề xuất và vì sao.

## Bước 3 · Tấm ghép khung

Trước khi ghép: chạy `check` của kit dựng phim (bản 0.7.2 trở lên) và sửa hết lỗi Chặn; đọc bảng hình đứng và camera mà lệnh `film` in ra (hoặc `check --mp4 <phim>`), sửa mọi DUNG_LAU (hình đứng từ 4 giây khi có lời, luật 23) và xem lại mọi CAMERA (cảnh trên 8 giây không có cú camera, luật 24). Phần máy đo được (cỡ chữ và cỡ icon hai tầng, chữ bị che, chữ tràn khỏi thẻ, mặt người bị che, đầu người bị khung cắt, cụm lệch tâm, dải phụ đề, tên tiếng và khoảng cách giữa hai tiếng, hình đứng, cú camera) không cần tốn lượt chấm bằng mắt; bước 4–5 dồn sức vào ý đồ, độ cụ thể và nhịp. Từ 9/11 cả video một font Wix Madefor Display: khung nào còn chữ có chân là lỗi.

Từ bản dựng (MP4) và bảng cảnh (F, t0, t1), cắt 3 khung mốc mỗi cảnh ở 25%, 60% và 95% thời lượng cảnh, ghép mỗi cảnh một hàng kèm số F và lời đọc. Với đoạn chuyển động chính của cảnh (chuyển cảnh, biến hình, thứ tự hiện), thêm dải 12 khung liền nhau.

```bash
ffmpeg -v error -y -ss <t> -i ban.mp4 -frames:v 1 -vf scale=640:-2 khung.png
```

Ghép bằng Pillow, 4–6 cảnh mỗi tấm để còn đọc được chữ.

## Bước 4 · Tự chấm 13 câu và 7 câu bổ sung

Chấm từng cảnh theo 13 câu hỏi trong `gu-ai-for-ceo.md`. Ghi bảng cảnh × câu hỏi: đạt, hoặc lỗi kèm mô tả cụ thể (vật gì, giây nào, vì sao). Câu 12: đặt khung cạnh bộ ví dụ, khung giống cột "Trước" của cặp nào thì ghi tên cặp đó.

Câu 11 và 13 thêm 8/11, sau góp ý "nguyên video chưa follow toàn bộ rule":

- Câu 11 (phần thêm): lời sang ý mới thì thông tin mới nằm sẵn trên dải và camera đi tới nó, không hiện lên giữa khung đứng yên kiểu "animated slide"; không có cú lùi bày cả sơ đồ, nhiều cụm cùng lúc, chữ nhỏ lại (luật 16, luật bố cục 2); câu hỏi và câu trả lời là hai vật riêng, nối bằng chuyển động (luật 10).
- Câu 13: rà cả bản theo bảng luật, lần lượt luật bố cục 1–10 (nhất là điểm nhìn tỉ lệ vàng, cụm đủ lớn, một thẻ chính viền 6 px), luật chuyển động 8–26 (biến hình, lấy đà, vòng cung, CEO tối đa hai nhịp, camera đứng khi thẻ vào, hình không đứng quá khoảng 4 giây khi có lời, cảnh trên 8 giây có cú camera) và các dòng hệ ở mục 1 của luật brand (AI đang trả lời, đồng hồ trong chip đứng yên, cỡ chấm AI, màu icon theo vai). Ghi bảng **Luật · Trước · Sau** gửi kèm bản; chỗ cố ý lệch luật ghi riêng để AD quyết.

Câu bổ sung của skill, rút từ đợt làm lại style frame concept 5, 7, 9 và luật xem trên điện thoại (03–04/11/2026). Đánh số tiếp sau 13 câu của file gu:

14. **Hình cộng thêm:** khung chính viết được dòng "Hình cộng thêm" ở bước 2, và hình thật sự cho thấy điều đó, không chỉ minh họa lại lời.
15. **Đạo cụ nối:** concept có đạo cụ nối các phần (C5 bản đồ, C7 sổ tay, C9 phong bì và con tem) thì đạo cụ có mặt ở mỗi phần và biến hình sang phần sau, thay cho một hình mới xuất hiện.
16. **Cảnh có chiều sâu (hệ hình B, C):** chữ nằm trên nền thẻ hay nhãn, không thả thẳng lên ảnh; vật che (mặt bàn, quầy) chỉ che nửa dưới người; khung đầu lúc camera đặt xuống và khung cuối lúc camera đẩy vào đều không cắt đầu người.
17. **So hệ hình ở cùng khoảnh khắc:** khi trình nhiều hệ hình, các bản đặt ở cùng một nhịp để người duyệt so cách dựng, không so nội dung.
18. **Xem trên điện thoại:** với khung chính và khung nhiều chữ hay nhiều icon, chạy `dt` của kit rồi xem ảnh ở 100%.
    - Để dọc: đọc được chữ chính, nhận ra icon chính, và hiểu khung nói gì chỉ bằng chúng cùng hình.
    - Xoay ngang: đọc được mọi chữ, nhận ra mọi icon.
    - Luồng 360p: dấu tiếng Việt còn rõ; chi tiết tông đậm của icon còn thấy.
    - Chưa đạt khi: điều cần nhớ nằm ở chữ phụ hay icon nhỏ; hoặc chi tiết mất ở 360p mà còn mang thông tin.
19. **Âm thanh (04/11):** nghe bản trộn có giọng bằng tai nghe.
    - Mỗi tiếng đúng nghĩa của nó trong từ điển âm thanh: tiếng AI cao và sáng, tiếng người thấp và ấm, cửa cuốn có tiếng cơ khí nhẹ.
    - Chữ, nhãn, giả định, câu chốt, dấu tích tổng kết vào im lặng; mỗi chặng tối đa hai tiếng.
    - Nhạc theo bản C: có ở mở bài, khung chuyển mục, kết bài; dưới cảnh giảng chỉ lớp nền rất nhỏ.
    - Chưa đạt khi: một tiếng dùng cho hai việc; chữ hiện ra có tiếng; lúc giảng nghe nhạc rõ hơn lời.
20. **Hình mới:** khái niệm đã có dòng trong Từ điển hình (https://claude.ai/artifact/V2JPqVpcLJdsTj4urnwgSu) thì dùng đúng hình đó. Hình chưa có dòng, hoặc đang "Chờ prototype", không gửi AD bằng ảnh tĩnh hay mô tả: dựng prototype chuyển động 1080p trong một bài thật; hai hình cùng nói một ý thì dựng cả hai trên cùng đoạn để AD chọn.

## Bước 5 · Người chấm độc lập

Dùng Agent tool (agent `general-purpose`) nếu có. Chỉ đưa cho agent: các tấm ghép, lời đọc theo cảnh, file gu (hoặc 20 câu tự chấm khi không có file gu), bảng Luật · Trước · Sau của câu 13 và link bộ ví dụ. Không đưa code, KB, kế hoạch hay lời giải thích của người dựng: người xem thật cũng không có chúng. Ngoại lệ: nếu kit có `out/check/su-kien.json` (bản 0.7.3 trở lên; do máy sinh từ phim, không do người dựng viết) thì đưa kèm, và dặn agent dùng nó chỉ để tìm chỗ đường nối đè chữ và chỗ cùng khái niệm khác icon giữa các mốc, rồi xác nhận bằng ảnh. Chưa có file này thì hai lỗi đó vẫn do người dựng soát (skill dựng animation, mục 4.6) và agent không được báo "không thấy lỗi" cho chúng. Lời giao việc mẫu:

> Bạn là người xem lần đầu và là AD khó tính của video khóa học AI for CEO. Chỉ dựa vào các tấm ghép khung và lời đọc đính kèm, với từng cảnh: (1) tắt tiếng, khung này nói gì? (2) chấm theo các câu hỏi tự chấm đính kèm; (3) nêu tối đa 3 lỗi cụ thể, mỗi lỗi chỉ rõ vật nào, ở đâu, giống cặp ví dụ nào; (4) cho điểm 1–10. Không khen. Trả bảng cảnh × lỗi.

Không có Agent tool: tự chấm lại ở vai người xem lạ, chỉ nhìn ảnh và lời đọc, chưa mở lại KB. Ảnh tĩnh không bắt được cảm giác nhịp; nhịp kiểm bằng thang nhịp luật 12 và để AD xem.

## Bước 6 · Sửa theo lớp

Mỗi lỗi tìm hết các khung cùng kiểu trong cả phim rồi sửa một lượt (đồng hồ ở F20 rồi F31; nhãn bị dây đè ở F14 rồi F32 là hai lần AD phải nói lại vì sửa theo chỗ). Khung khó: gửi AD phương án A/B/C thay vì tự quyết.

## Bước 7 · Gửi AD

Bản nào gửi AD cũng kèm: kết quả tự chấm (bảng cảnh × câu hỏi), kết quả người chấm độc lập, bảng Luật · Trước · Sau (câu 13) với chỗ cố ý lệch luật ghi riêng, danh sách ngắn đã tự sửa gì sau bước 4–5, và khung nào đang chờ AD chọn phương án. Thiếu một trong các phần này thì chưa gửi.

## Bước 8 · Sau vòng góp ý của AD

Với mỗi luồng góp ý mới:

1. Xếp vào một nhóm gu G1–G8, hoặc mở nhóm mới nếu không vừa.
2. Nếu đã có trong gu hoặc bộ ví dụ: ghi "lặp lại", và siết câu tự chấm tương ứng cho chặt hơn (đây là lỗi của skill, không của bản dựng).
3. Khi bản sửa xong: cắt khung ở bản bị góp ý và bản đã sửa cùng thời điểm, ghép thành ảnh cặp 1616 px rộng có nhãn "Trước · F · bản · thời điểm" và "Sau", lưu `cap/<f-so>-<ten>.jpg`.
4. Cập nhật bộ ví dụ: Artifact `read` trang (url ở trên) để lấy bản mới nhất, thêm cặp vào đúng nhóm với lời AD (nguyên văn) và một dòng "Vì sao", publish lại cùng url kèm file ảnh mới. Ảnh không thể hiện được chuyển động thì thêm mục chữ Trước/Sau.
5. Cập nhật `claude/gu-ai-for-ceo.md` trong project AI CHO CEO: bảng nhóm, số luồng theo bản, góp ý lặp lại, câu gu nếu có ý mới. `project_read` rồi `project_write` cả file; phiên nối được Mac thì chép lại bản chụp `tai-lieu/gu-ai-for-ceo.md`.
6. Lỗi đo được bằng máy (vật đè, vật che, cắt khung, cỡ chữ, cỡ icon, lệch tâm) thì đề xuất thêm phép đo vào `check.py` của kit, kèm một mốc lỗi cố ý trong `examples/kiem-tra`, để lần sau máy bắt thay mắt.
7. Báo AD một dòng: số góp ý vòng này, số lặp lại, gu nào mới thêm.

## Giới hạn

- Claude chấm tốt bố cục, độ chật, tương phản, độ cụ thể trên ảnh tĩnh; chấm kém cảm giác nhịp và easing. Đừng thay mắt AD ở phần đó.
- Gu ở đây là gu của AD hiện tại, rút từ Bài 2 và đợt style frame concept 5, 7, 9. Khi AD đổi ý, câu mới nhất của AD thắng; ghi lại thay đổi trong gu doc.
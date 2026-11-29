> Trích mục 2, 3, 4 của "AI for CEO · Luật brand và chuyển động" (bản chính ở project AI CHO CEO của Bluebolt, cập nhật 17/11/2026: thẻ Câu hỏi của CEO nằm trên dải thế giới), chép ngày 17/11/2026 cho Học Viện dùng thử. Mục 1 (màu, chữ, viền, thành phần) đã nằm trong design system và trong kit (`aichoceo/tokens.json`, `parts.py`); mục 5 (cách dựng trong After Effects) và mục 6 (góp ý gốc của AD) không chép: Học Viện không dùng After Effects, cả bài dựng bằng code tới bản final (motion blur 60° do kit làm ở lần xuất final, không có grain). Cần bản đầy đủ thì xin Bluebolt. Link claude.ai là trang riêng của Bluebolt.
>
> Phần chống "slide có hiệu ứng" nằm chủ yếu ở luật 11, 13, 16 và 23–26, cùng luật bố cục 2, 3, 10.

## 2. Luật chuyển động

1. **Chuyển động này kéo chuyển động kia.** Chuyển động sau bắt đầu khi chuyển động trước còn đang chạy, cùng hướng, cùng đường cong, mỗi lớp trễ 0,1–0,2 giây. Không để một thứ dừng hẳn rồi thứ khác mới động. Ví dụ: mascot đi sang phải thì chữ trượt vào cùng hướng, mỗi dòng trễ một nhịp; dòng cuối chạm chỗ thì vệt vàng tô tiếp.
2. **Camera đi cùng chủ thể.** Cú đẩy hoặc lùi camera chạy cùng lúc với thay đổi của phần tử chính (sáng lên, di chuyển): cùng lúc bắt đầu, cùng thời lượng, cùng đường cong. Ví dụ: camera đẩy vào thẻ đúng lúc thẻ sáng lên; dolly-out khi mascot dời sang bên.
3. **Đổi kiểu chuyển cảnh.** Không lúc nào cũng zoom-in: xen zoom-through với trượt ngang. Trượt ngang: tăng tốc vào điểm cắt, cảnh sau mở ra khi camera còn trượt cùng hướng rồi chậm dần.
4. **Mascot không bao giờ fade in.** Mascot vào khung bằng chuyển động thật: chui từ dưới mép khung lên (nhanh rồi chậm dần, hơi kéo dãn), hoặc hiệu ứng hiện ra dạng pixel kỹ thuật số.
5. **Mascot nhường sân khấu.** Khi mascot vào khung để hỏi, nhắc dừng, đưa checklist hay giao việc: mascot đứng một mình giữa khung, camera gần; rồi dời sang bên theo đường vòng cung để chữ vào.
6. **Bóng đèn là giọng nói của mascot.** Sáng lên khi mascot nói (chữ hiện hoặc lời đọc), chậm và dịu: mỗi lần sáng khoảng 1,4 giây; lúc nghỉ thở chu kỳ khoảng 3 giây. Không chớp nhanh như báo động. Ánh sáng phát ra từ chính bóng đèn (bản sáng hơn của chính nó cộng quầng sáng mờ), không phải lớp màu phủ lên.
7. **Chuyển cảnh màu.** Vào khung chuyển mục nền màu: chữ trên phần tử màu đang nhấn tắt trước, phần tử đó giãn thành một dải ngang giữa khung (khi làm nổi chỉ còn là chữ xanh: dải màu nhấn giãn ra từ chính chỗ chữ được làm nổi) (đường cong A, khoảng 0,4 giây) rồi phủ kín khung (đường cong B, 7–10 hình); khung sau mở ra trên đúng màu đó. Rời khung màu: trang màu và trang trắng kế tiếp nằm cạnh nhau; camera trượt ngang, nhanh dần vào điểm cắt (đường cong B), cảnh sau nhận cú trượt cùng tốc độ rồi chậm dần (đường cong C), để chuyển cảnh liền mạch. Khung tổng kết nền trắng nên đi vào bằng camera trượt.
8. **CEO diễn theo nhịp ý, không cử động liên tục.**
   - Lúc đứng yên chỉ thở và chớp mắt thưa: thân phồng khoảng 1%, chu kỳ 3 giây, cùng nhịp với chấm AI và bóng đèn mascot; chớp mắt 3,4–4,6 giây một lần, mỗi lần khoảng 0,2 giây, không chớp trong lúc đang diễn nhịp khác. Không đung đưa, không tự vẫy tay. Nhiều người cạnh nhau thì thở lệch pha.
   - Mỗi cảnh tối đa một hai nhịp diễn, mỗi nhịp gắn với một chữ trong lời đọc. Ba loại nhịp: phản ứng (gật khi AI giao kết quả, lắc khi gặp ý phủ định, nghiêng đầu khi có câu hỏi, nhận ra: mày nhướng, mắt mở to, đầu ngẩng nhẹ); hành động (với tay, đưa cờ, gạt công tắc; cần tư thế mới); nhìn (nét mặt trượt về phía thứ đang được nói tới, đầu nghiêng theo; quay nhiều hơn thì lật hình).
   - Mỗi hành động có ba nhịp: lấy đà khoảng 0,15 giây, làm, rồi dừng có hơi quá đà. Tổng 0,4–0,8 giây. Camera đẩy vào cùng lúc (luật 2).
   - Biên độ nhỏ: nghiêng đầu 2–4°, lắc đầu khoảng 4° hai nhịp, nghiêng người 2–3°, bước lùi nửa bước.
   - Quay đầu: bằng lớp tách (tóc, da đầu, mắt, mày, mũi, miệng là lớp riêng; cổ và áo đứng yên), tối đa khoảng 16°; không quay hẳn sang ngang.
   - Vào khung bằng động tác thật: bước vào từ mép khung (nhún nhẹ 2–3 nhịp, dừng có hơi quá đà) hoặc trồi lên từ mép dưới; không hiện mờ (giống luật 4 của mascot).
   - Không nhép miệng (CEO không phải người nói), không chu kỳ đi bộ dài, không cử động trong lúc thông tin chính đang chạy trên màn hình.
9. **Chữ không gõ từng ký tự; vào theo nhịp đọc.** Không dùng hiệu ứng gõ chữ, không con trỏ nhấp nháy, không tiếng gõ phím. Chữ vào theo một trong ba cách, chọn theo loại chữ:
   - **C · Trồi lên từ mép che:** câu lớn (câu tuyên bố ở Mở bài, tên Phần trên khung chuyển mục). Dòng trượt lên từ sau một mép vô hình ngay dưới dòng, 0,9 giây.
   - **A · Cả dòng hiện lên:** nhãn, chip, tiêu đề nhóm, dòng phụ. Cả dòng mờ thành rõ và nhích lên khoảng 28 px, 0,8 giây.
   - **B · Từng chữ nổi lên:** câu trích dẫn hoặc câu hỏi giọng đọc đọc nguyên văn. Mỗi chữ hiện đúng lúc giọng đọc tới chữ đó (lấy theo âm tiết trong file giọng), mỗi chữ 0,45 giây, nhích lên khoảng 22 px.
   - **Tốc độ "chậm, theo nhịp đọc":** mỗi dòng bắt đầu khi giọng đọc bắt đầu đọc dòng đó; dòng sau trễ ít nhất 0,15 giây (luật 1). Đường cong chậm dần (ease-out bậc ba). Làm nổi chữ (chữ chuyển sang xanh) chạy sau khi dòng đã vào.
   - **Ngoại lệ:** dòng là thứ duy nhất trong khung mà giọng đọc tới muộn thì dòng vào ngay khi mở khung, vẫn theo kiểu C, để khung không trống.
10. **Ghép hai cụm chữ.** Khi hai cụm chữ đứng cạnh nhau (đảo ý, thay câu hỏi, đối lập, song song), chuyển động phải kể quan hệ giữa chúng, không chỉ xếp chồng rồi gạch và làm mờ. Mỗi chữ hoặc cụm nằm trong mask riêng: vào thì trồi lên từ mép dưới của mask, ra thì đi lên khỏi mép trên (tăng tốc), không mờ dần. Bảy cách, chọn theo quan hệ:
    - **Giữ chữ chung, đổi chữ khác** (đảo ý, thay câu hỏi có chữ chung): chữ có ở cả hai câu đứng lại và trượt sang chỗ mới, chữ cũ rời đi, chữ mới lăn vào đúng ô.
    - **Đẩy thay** (thay câu hỏi): câu mới đẩy câu cũ lên trong một ô che hẹp quanh dòng chữ (thẻ chứa câu hỏi chính là mask).
    - **Dấu bằng bị bẻ** (đối lập): dấu "=" vẽ bằng nét tròn đầu như bộ icon, nét chéo xanh cắt qua đúng lúc giọng đọc nói "không", hai vế bị đẩy giãn ra.
    - **Chung đầu, xếp đuôi** (song song): phần chung viết một lần, các đuôi xếp thẳng mép trái; câu hiện từng chữ; đuôi dài được tách cụm.
    - **Cộng dồn** ("không chỉ…"): thêm từng mục, khối dời để luôn cân. Nếu hình minh họa đã liệt kê các mục thì không lặp lại bằng chữ; cho hình kể.
    - **Giãn rồi khép** (riêng lẻ → kết hợp): cụm cũ đặt cách nhau rộng bất thường, khoảng cách khép lại khi đảo ý.
    - **Camera đi dọc câu** (hành trình, "từ… đến…"): câu đặt trong không gian, một đường kẻ chạy giữa hai vế, đầu mũi tên trượt ra khỏi mask nhỏ ở cuối đường kẻ (không mờ dần), camera chạy theo đầu đường kẻ.
    - **Nhấn chữ:** chữ chuyển xanh. Không gạch chân.

**Luật 11–18** học từ tham chiếu "Ui Animation" (Andrei Inozemtsev). Tham chiếu là video demo không lời, nhịp theo nhạc, chữ nhỏ; phim mình theo giọng đọc và chữ từ 32 px, nên lấy tỉ lệ và nguyên tắc, không lấy nguyên con số.

11. **Mỗi lúc một điểm nhìn chuyển động.** Trong một chặng, camera đứng yên khi thẻ đang vào, đang đổi trạng thái hoặc đang được đọc. Camera chỉ đi khi chặng đã xong, sang chặng kế tiếp; một vật dẫn đường đi trước (chấm dữ liệu trên dây, đầu đường kẻ), camera theo sau, trễ 0,1–0,2 giây (luật 1). Khác luật 2: luật 2 là một cú đẩy camera cùng lúc với đúng một phần tử sáng lên, hai chuyển động thành một cử chỉ; luật 11 cấm camera đi trong lúc nhiều thứ đang vào.
12. **Một thang nhịp cho cả phim.** Thời điểm theo giọng đọc (luật 9); độ dài lấy từ một thang (24 hình/giây):
    - Lệch giữa các phần tử cùng cấp: 3 khung (0,125 giây).
    - Biến hình nhỏ (chấm → tick, tick tự vẽ, đổi icon): 4–5 khung.
    - Đổi trạng thái (chữ cũ mờ đi, chữ mới vào): 6 khung, hai chữ chồng nhau 2–3 khung.
    - Vào khung (thẻ, nút, viên thuốc): 10 khung.
    - Camera sang chặng, dòng chữ kiểu A: 20 khung (0,8 giây).
    - Dừng sau mỗi chặng 12–36 khung (0,5–1,5 giây); dừng cuối khung ít nhất 24 khung.
13. **Biến hình thay cho xuất hiện mới.** Thứ đã có trên màn hình biến thành thứ tiếp theo thay vì mờ đi rồi một thứ khác hiện ra: chấm AI thành dấu tick, nút nở thành viên thuốc kết quả, viên thuốc thành thẻ. Mắt bám theo một vật suốt câu chuyện nên thấy nguyên nhân dẫn tới kết quả. Chỉ cho mờ đi khi vật đó thật sự rời câu chuyện. Đổi bố cục cũng vậy: khi các khối xếp lại (rải rác thành hàng, hàng thành lưới, gom thành đống), chính các khối đó dời sang chỗ mới bằng lò xo gọn, lệch nhau 3 khung, đi vòng cung (luật 21), lấy đà khi quãng dài hơn 200 px (luật 19); không cho cả cụm mờ đi rồi hiện lại ở bố cục mới.
14. **Kể bằng trạng thái.** Tiến độ hiện bằng chính phần tử đổi trạng thái: viền màu nhấn khi đang làm, chữ đổi thì khi xong, dấu tick thay chấm AI. Chữ trên hình viết cùng lúc với chuyển động: mỗi trạng thái có dòng chữ của nó.
15. **Ít loại phần tử, lặp lại nhiều.** Mỗi bài một bộ phần tử cố định (thẻ, dây, chấm AI, dấu tick, viên thuốc, nhãn, khung "Phạm vi"); cái mới đến từ cách xếp, không từ hình mới. Cùng một ý thì cùng một hình trong cả bài.
16. **Mỗi lúc một chặng.** Màn hình cho thấy chặng đang kể và đầu dây dẫn sang chặng sau; không bày cả sơ đồ ngay từ đầu, nhờ vậy chữ giữ được cỡ lớn. Cần toàn cảnh thì lùi camera ra ở cuối khung, và sau khi lùi chữ vẫn từ 32 px (luật bố cục 8).
17. **Kết bằng khoảnh khắc "xong".** Khung có quy trình hoặc kết quả kết bằng một nhịp rõ: kết quả nở ra, dấu tick tự vẽ, rồi dừng (luật 12). Không sang khung sau khi kết quả còn đang chạy.
18. **Mờ là tốc độ.** Mờ chỉ nằm ở mép đang lướt vào (thẻ quét từ trái sang, mép trước mờ khoảng 5 px rồi nét dần trong 10 khung) và ở motion blur lúc xuất final; đứng yên thì mọi thứ nét. Dòng chữ đứng riêng vẫn vào theo luật 9 (A, B, C).

**12 nguyên tắc hoạt hình** ứng với luật: co giãn (luật 20), lấy đà (luật 19), dàn cảnh (luật 11, 16; bố cục 2, 4, 10), theo tư thế chính (keyframe ở tư thế chính, nội suy theo đường cong A–D), chuyển động trễ và gối nhau (luật 1, 8, 12), chậm vào chậm ra (đường cong A–D; không tuyến tính trừ thứ quay đều), vòng cung (luật 21), chuyển động phụ (chấm AI thở, bóng đèn mascot, CEO thở; luôn nhỏ hơn chuyển động chính), nhịp thời gian (luật 9, 12), phóng đại (luật 22), khối vững (luật 20), sức hút (bộ brand, luật 15).

19. **Lấy đà cho mọi vật, không riêng CEO.** Trước một cú đi xa (chấm AI rời chỗ, thẻ chạy tới người nhận, bong bóng đổi thành thẻ, mascot dời sang bên), vật lùi nhẹ ngược hướng 3 khung: khoảng 8–12 px, kèm co lại 3–4%, rồi mới đi. Camera không giật lùi: lấy đà của camera chính là đoạn tăng tốc chậm đầu đường cong. Thứ nhỏ đổi tại chỗ (dấu tick, chip, đổi trạng thái chữ) không lấy đà.
20. **Co giãn có mức chuẩn, giữ diện tích.** Chỉ vật tròn hoặc mềm co giãn (chấm AI, nút tròn, chấm dữ liệu, mascot). Khi bay nhanh: dãn theo hướng bay tối đa 8% (dãn 1,08 thì bề ngang 0,93, giữ diện tích). Khi chạm đích: dẹt 6% rồi về tròn trong 4–6 khung. Thẻ, chữ, icon, ảnh không bao giờ co giãn méo; khi cần nảy thì nảy đều cả hai chiều (1 → 1,04 → 1). Vào khung bằng cú bật: quá đà tối đa 10% rồi về. Độ quá đà lấy từ ba lò xo chuẩn (mục 4). Biến hình (chấm → tick, nút → viên thuốc) đổi dạng nhưng giữ nét 3 px và góc bo đúng bộ.
21. **Vật bay đi theo vòng cung.** Vật tự bay từ chỗ này sang chỗ khác đi theo vòng cung, điểm giữa lệch khỏi đường thẳng khoảng 5–10% quãng đường: vật nhẹ (chấm AI, thẻ, bong bóng) cong lên, vật nặng võng xuống. Ngoại lệ, đi thẳng: chạy theo dây (dây đã có đường), camera, chữ trồi trong mask.
22. **Phóng đại vừa đủ, theo vai.** Người (CEO) giữ biên độ nhỏ (luật 8). Vật không phải người được phóng đại hơn để đọc được trên điện thoại: chấm AI phồng 10–12% khi nhận việc (lúc thở chỉ 3%), icon công cụ phồng 20% khi được dùng, kết quả nảy 4% khi xong. Mascot là nhân vật hoạt hình nên được diễn rộng hơn CEO. Mỗi lúc chỉ một chỗ phóng đại lớn (luật 11).

**Luật 23–26: đề xuất hình chủ động (AD chốt 7/11, sau phim mẫu ngôn ngữ hình bản 1).** Bản 1 của hai phim mẫu đứng yên 82% (2.4) và 78% (7.3) thời lượng; 8 trong 30 cảnh có camera. Các luật trên chủ yếu là luật phanh (khi nào camera đứng yên, khi nào đẩy nhẹ hơn), chưa luật nào đòi hình phải đổi. Bốn luật dưới là phía ga; luật 11 vẫn giữ: camera không đi trong lúc thẻ đang vào, đang đổi trạng thái hay đang được đọc. Cách làm (giữ nguyên lời đọc, hình do người dựng chủ động đề xuất): tab "Bản 2 · Đề xuất hình chủ động" của doc Dịch lời sang hình (https://claude.ai/artifact/QF8CdF8tE3wBJ7gMwCk2BD).

23. **Hình không đứng quá khoảng 4 giây khi có lời.** Trong lúc giọng đọc chạy, cứ khoảng 4 giây hình có một thay đổi người xem thấy được: vật mới vào, vật đổi trạng thái, đổi bố cục, chữ làm nổi, hay camera đi. Thở, vệt sáng quay trong chấm AI và chớp mắt không tính. Ngoại lệ là khung đọc: khung có chữ cần đọc được đứng đủ lâu theo khoảng 17 ký tự mỗi giây cộng 1 giây, ghi "đọc" ở cột Chặng · Camera của storyboard. Dừng cuối khung (luật 12) cũng không tính. Cơ sở: cảnh trung vị khoảng 3,85 giây của phim Claude; "khung đứng yên vẫn thở" của doc Motion graphic kể chuyện.
24. **Cảnh dài hơn 8 giây có ít nhất một cú camera có lý do.** Lý do là một trong bốn: đẩy vào chỗ giọng đọc đang nói (luật 2), theo vật dẫn sang chặng sau (luật 11), lùi ra khi cần thấy toàn cảnh (luật 16), đi dọc câu (luật 10). Cú đẩy chậm 1,05–1,1 suốt một cảnh làm việc, hướng về thứ đang được nói tới, cũng tính. Ghi cú camera và lý do vào cột "Chặng · Camera" của storyboard. Không có lý do thì không đi: camera trôi cho có là "chuyển động trôi" của slop checklist. Mức đẩy theo mục 4 (tới 1,32); cú đẩy làm cụm chạm vùng đầu (nhãn cảnh, tiêu đề nhóm) thì lia ngang hay đẩy nhẹ hơn (luật bố cục 3). Trước 17/11: thu gọn câu hỏi ở vùng đầu thay vì bỏ cú đẩy; từ 17/11 thẻ Câu hỏi của CEO nằm trên dải thế giới, không còn ở vùng đầu.
25. **Mỗi nhịp một thế giới, một cú máy liền mạch.** Các cảnh trong cùng một nhịp (sáu nhịp của bài) đặt trên một dải không gian chung; khung hình là cửa sổ trên dải đó, sang cảnh là camera đi tiếp trên dải, không cắt sang trang trống. Hình sinh ra từ thứ đã có trên dải rồi trở về đó (luật 13); nhịp mở và khép cùng một hình. Cắt dành cho lúc sang nhịp mới, và cắt khớp hình khi được. Luật tính ở cấp nhịp: một đoạn dựng riêng hay một phần của nhịp không bắt buộc tự mở và khép cùng một hình.
26. **Nhịp cắt theo phim Claude.** Cảnh giảng một ý khoảng 4 giây; cảnh làm việc (AI làm, CEO kiểm, demo) 4–10 giây; dài hơn 10 giây thì chia chặng, mỗi chặng một thay đổi theo luật 23. Zoom-through là chữ ký khi sang nhịp mới (luật 3; mức tới 1,7 ở mục 4).

Máy kiểm của kit (0.7.2) đo luật 23 và 24 trên phim đã dựng (`dung`, `check --mp4`). Cảm giác nhịp vẫn phải xem phim ở tốc độ thật.

## 3. Luật bố cục

Đo ở 1920×1080, không tính lúc camera đang đẩy vào một chi tiết.

1. **Lưới và lề.** Lưới 12 cột, lề 140 px, rãnh 40 px. Mọi thứ nằm trong lề. Thứ cố ý tràn thì tràn hẳn ra ngoài khung, không dừng sát mép.
2. **Ba vùng cố định.** Vùng đầu (khoảng 100–200 px): nhãn cảnh hoặc số nhóm và tiêu đề nhóm ở trái; không có thanh vị trí. Khung ví dụ của một nhóm ghi nhóm ngay trong nhãn: "Ví dụ · Nhóm 6"; khung ví dụ không thuộc nhóm nào giữ "Ví dụ minh họa". Vùng sân khấu (khoảng 220–860 px): một cụm chính. Vùng chốt (khoảng 880–940 px): câu chốt.
3. **Vùng đầu đứng yên.** Nhãn cảnh và tiêu đề nhóm gắn với màn hình, không co hay trôi theo camera. Vì thế khi camera đẩy hay lia, cụm chính không được trượt lên dưới vùng đầu; nếu cú đẩy làm cụm chạm vùng đầu thì đẩy nhẹ hơn hoặc lia ngang. Ở khung camera đứng, dải dưới nhãn cảnh và tiêu đề nhóm (khoảng 100–220 px) trống cả đường kẻ, trục, viền, không chỉ chữ (17/11: phim thử 7.3 nhịp 5 có trục ma trận lọt qua khe giữa icon và chữ của vùng đầu; kit 0.7.2 chỉ bắt chữ bị đè; mã thử `VUNG_DAU_DE` ở `02-kit/aichoceo-kit/tools/kiem_vung_dau.py`). Riêng lúc chuyển cảnh trượt ngang, vùng đầu trượt đi cùng cảnh của nó, không đứng lại trên cảnh sau. **Thẻ Câu hỏi của CEO (nhịp 2 trở đi) không đứng ở vùng đầu mà là một vật trên dải thế giới của nhịp (anh chọn 17/11: "Nó sẽ cho cảm giác seamless hơn")**: đặt ở đầu dải của nhịp; cú vào và cú ra của khuôn D (zoom-through) đi qua chấm ① ② ③ trên chính thẻ đó; giữa nhịp, lời nhắc lại hay điền vào câu hỏi thì camera đi tới thẻ, hoặc thẻ được chọn bay về chỗ của nó trên thẻ Câu hỏi và camera theo sau (luật 11, 25). Không dán thẻ Câu hỏi cố định lên màn hình: thẻ đứng yên trong lúc thế giới trượt qua dưới nó làm đứt cú máy liền mạch. Trước 17/11: câu hỏi ở vùng đầu, thu gọn còn icon và ba chấm khi camera đẩy vào cụm chính, rồi mở lại khi camera lùi về.
4. **Cụm chính cân trong khung.** Tâm thị giác của cụm lệch khỏi tâm khung không quá khoảng 240 px (1/8 chiều ngang), không để một phía trống. Khung so sánh hai vế thì hai vế đối xứng qua trục giữa, cùng cỡ, cùng đường ngang. Điểm nhìn chính trong cụm đặt theo luật 10.
5. **Cụm chính đủ lớn.** Rộng ít nhất 8 trong 12 cột, hoặc cao ít nhất 4 trong 6 hàng; không để cụm nhỏ giữa khoảng trống lớn.
6. **Chữ bám vật.** Chú thích nằm ngay dưới (hoặc cạnh) thứ nó nói tới, cách 24–40 px, canh giữa theo thứ đó. Tiêu đề của một cụm cách cụm 60–80 px: gần cụm hơn khoảng cách giữa các phần tử trong cụm, và gần hơn hẳn khoảng cách tới mép hay thứ khác.
7. **Một kiểu câu chốt.** Câu chốt luôn ở vùng chốt, cùng một kiểu: thẻ trắng viền 6 px màu nhấn, bo góc 40 px, chữ 56–60 px đậm 600. Mặc định canh giữa khung; được dời sang bên khi phía dưới cụm có chữ khác.
8. **Cỡ chữ tối thiểu.** Ở 1080p, sau khi nhân hệ số camera: chữ chính tối thiểu 54 px; mọi chữ cần đọc khác tối thiểu 32 px, kể cả nhãn dưới icon. Cần thu nhỏ một khối thì dựng lại ở đúng cỡ, không thu bằng scale. Số trong ô số nhỏ là ký hiệu, không tính. Thứ để mờ cho có không khí thì không mang thông tin. Icon cùng hai tầng: mọi icon mang thông tin tối thiểu 48 px, icon chính tối thiểu 88 px.
9. **CEO trên đất, mascot bay.** CEO đứng trên một đường đất chung: đáy hình nằm trên đường 940 px, hoặc trên đường đáy của hàng đồ vật CEO đang đứng cạnh; không đứng đè hay đứng sau đồ vật; chỉ được cắt ở mép dưới, không sát mép trái hay phải. Mascot là robot bay nên không cần chạm đất: lơ lửng trong vùng sân khấu, ngang tầm cụm nó đang nói tới; không để mép khung cắt, trừ lúc chui lên từ mép dưới. Cả hai nằm trong lề kể cả khi đang diễn.
10. **Điểm nhìn theo tỉ lệ vàng.** Thứ mắt cần nhìn trước (thứ giọng đọc đang nói tới, chữ được làm nổi, chấm AI lúc nó làm việc) đặt trên một trong bốn điểm mạnh: giao của đường dọc 733 hoặc 1187 px với đường ngang 413 hoặc 667 px (0,382 và 0,618 của khung). Các thứ phụ xếp ở phía còn lại để cả cụm vẫn cân (luật 4). Khi điểm nhìn đổi trong cảnh, camera đưa điểm mới về một điểm mạnh thay vì về tâm. Ngoại lệ: khung một vật đối xứng (vòng icon, sơ đồ tỏa tròn, thẻ trích, thẻ chuyển phần) đặt điểm nhìn ở tâm. Khung đầu sau một cắt (ngay sau cắt, mắt người xem dồn về giữa khung): vật chính nằm gần giữa hoặc đúng chỗ mắt vừa rời cảnh trước, rồi bố cục hay camera mới đưa nó về điểm mạnh.

**Đúng cả lúc đang chuyển động.** Mười luật trên đo lúc khung đứng yên, nhưng lỗi hay nằm giữa hai tư thế: chữ trượt qua mép khung khi camera lùi, thẻ dừng che chữ giữa chừng, đầu người bị mép khung cắt trong cú lia. Giữa hai mốc, chữ không bị mép khung cắt và đầu người không bị cắt quá 0,25 giây; một chỗ trên chữ không bị che liền quá 0,4 giây. Thứ lướt ngang qua nhanh hơn thế (thẻ bay qua chữ) thì được. Kit quét các lỗi này mỗi 3 khung; người duyệt vẫn xem phim ở tốc độ thật, vì máy chỉ thấy lỗi về chỗ, không thấy lỗi về cảm giác.

## 4. Thông số dùng chung

- 24 hình/giây, 1920×1080.
- Motion blur: góc màn trập 60°, chỉ thêm ở lần xuất final; các bản dựng để duyệt không có blur.
- Camera chỉ 2D: scale và position. Ở nhịp đứng, camera giữ yên.
- Chuyển động phụ chạy "on twos" (đổi hình mỗi 2 khung).
- Đường cong (theo style guide phim Claude):
  - A `cubic-bezier(0.6, 0.15, 0.1, 0.85)`: đẩy camera trong cảnh, 0,8–1 giây.
  - B `cubic-bezier(1, 0.2, 0.9, 0.85)`: tăng tốc vào điểm cắt, 7–9 khung.
  - C `cubic-bezier(0.16, 0.65, 0.63, 0.96)`: chậm dần sau điểm cắt.
  - D `cubic-bezier(0.14, 0.21, 0.03, 0.98)`: dòng chữ đi lên.
- Mức zoom: đẩy vào chủ thể 1,0 → 1,32; zoom-through vào điểm cắt tới 1,7.
- Bóng đèn mascot: lúc nói sáng tới 85%, lúc nghỉ 35%; quầng sáng tối đa 45%.
- **Lò xo chuẩn:** thẻ, chip, dấu tích, đổi bố cục đi bằng lò xo (dao động tắt dần) thay vì đường cong có thời lượng cố định, nên đổi hướng giữa chừng vẫn liền. Ba mức, theo token `spring-*` của design system:
  - Nhẹ `spring-nhe`: 0,5 giây, không quá đà. Chữ, nhãn, chuyển đổi lặng.
  - Gọn `spring-gon`: 0,42 giây, quá đà 4%. Thẻ, chip, đổi bố cục (luật 13).
  - Nảy `spring-nay`: 0,55 giây, quá đà 10% (mức tối đa của luật 20). Điểm nhấn: dấu tích, cú bật vào khung; một lần mỗi khung (luật 22).
  - Camera không dùng lò xo, vẫn theo đường cong A–D. Chữ vào theo luật 9 vẫn dùng đường cong của luật đó.

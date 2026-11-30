# Nhật ký thay đổi

## 0.7.2+mac2 · 30/11/2026 · 15 dáng mascot AD duyệt
- `assets/characters/`: thêm 15 dáng `mascot-pose-02-chi-phai.png` … `mascot-pose-16-lang-nghe.png` (khung 2048 vuông, nền trong suốt, bóng đèn đường kính 212 px). Gọi `mascot('ms', 'pose-05-hoi', 'pose-02-chi-phai', w=…)`.
- `parts.py`: `BULBS` có tâm bóng đèn của 15 dáng. Cùng `w`, dáng mới to hơn `hero-t` khoảng 7% (muốn bằng nhau thì nhân `w` với 0,94).
- `parts.mascot`: quầng sáng bóng đèn gắn `data-che` (cố ý đè lên đầu mascot) nên tự kiểm không còn báo `MAT_BI_CHE` khi bóng đèn sáng; quầng dời sang bóng đèn của dáng b lúc `swap` (`engine.js`, `mascotAt`). Thử: một cảnh dáng 05 → 02 có `speak` trước và sau `swap`, `check` Đạt.

## 30/11/2026 (gói Học Viện)
- Mascot chốt: `assets/characters/mascot-hero-t.png` nằm sẵn trong kit, không cần lấy từ design system.
- Bộ file mascot chuẩn ở `01-he-thong/mascot/`: master, character sheet, 15 sơ đồ dáng, spec cho AI tạo hình, spec JSON.

## 0.7.2+mac1 · bổ sung 19/11/2026

- Cả khóa một màu nhấn (anh Đạt 19/11: một font, đồng bộ màu): `mau_nhan` mặc định và bắt buộc là `blue`; giá trị khác bị đổi về `blue` kèm lời nhắc. Ví dụ `hinh-moi` đổi sang blue.

## 0.7.2+mac1 · bổ sung 17/11/2026

- `tools/kiem_vung_dau.py`: bản thử phép đo `VUNG_DAU_DE` (đề xuất cho 0.7.3). Ẩn vùng đầu, chụp mỗi 3 khung, báo chỗ thứ của thế giới (cả đường kẻ, trục, viền) nằm dưới khối vùng đầu đang hiện liền từ 0,25 giây. Kit 0.7.2 chỉ bắt chữ bị đè nên lỗi này lọt qua (phim thử 7.3 nhịp 5: 6 đoạn).
- Luật bố cục 3 đổi 17/11: thẻ Câu hỏi của CEO nằm trên dải thế giới (`world`), không đặt ở `hud`.
- Luồng Học Viện không dùng After Effects: bản final là bản phẳng của kit (`film --ban final --mb 60 --720`); `AICHOCEO_MASTER=prores` để tắt mặc định, chỉ bật khi cần ghép trong phần mềm dựng khác.

## 0.7.2+mac1 · 17/11/2026 · chế độ phần cứng Mac (bản thử cho Học Viện)
Thêm công tắc bằng biến môi trường để thử dựng trên phần cứng Apple Silicon. Không đặt biến nào thì kit chạy y như 0.7.2.
- render.py: `AICHOCEO_GL` (metal: Chromium vẽ bằng ANGLE trên Metal), `AICHOCEO_HEADLESS` (new: Chromium đầy đủ ở headless mới),
  `AICHOCEO_CAP` (png-fast, jpeg-fast: chụp qua CDP với optimizeForSpeed), `AICHOCEO_MB_BACKEND` (mlx: cộng 12 mẫu blur trên GPU),
  `AICHOCEO_ENC` (vt: h264_videotoolbox của Media Engine, `AICHOCEO_VTQ` chất lượng), `AICHOCEO_DO_THOI_GIAN` (ghi thời gian vẽ, chụp, cộng).
- film.py: thư mục cache clip có đuôi theo chế độ (clips_gl-metal_enc-vt_q75…), để hai chế độ không dùng chung clip; bản ghép và
  bản 720p mã hóa theo `AICHOCEO_ENC`; `AICHOCEO_MASTER=prores` ghi thêm master ProRes 422 HQ (`-master.mov`, không tiếng).
- Chưa đưa lên trang kit chính; chưa đổi mặc định. Chọn mặc định mới sau khi có số đo trên Mac.

## 0.7.2 · 09/11/2026 · một font, chữ tràn thẻ, hình đứng và camera
AD trên trang góp ý dc6 (khung 00:07.0, 9/11): "text out ra khỏi box, vẫn lại update rule mới là dùng 1 font chữ cho toàn bộ Video".
Luật 23–24 (7/11): hình không đứng quá khoảng 4 giây khi có lời, cảnh trên 8 giây có cú camera.
- Một font: tiêu đề nhóm, tên phần, số phần (700), câu chốt, câu ghi nhớ, câu hỏi trong bong bóng (600) chuyển sang Wix Madefor Display.
  tokens.py có TITLE (700) và DISPLAY (600); T.SERIF giữ tên cũ, giờ bằng DISPLAY. parts.py có chu_lon(text, size, weight=600);
  serif() giữ tên cũ. tokens.json: nhóm "Chữ có chân" đổi thành "Chữ chính", họ display trỏ Wix Madefor Display. Bỏ ba file Fraunces
  khỏi assets/fonts và khỏi danh sách font của kit (file vẫn để trên trang kit cho skill bản cũ không lỗi khi đọc).
- Tự kiểm: CHU_TRAN_THE (Chặn) khi chữ tràn ra ngoài thẻ, chip hay ô chứa nó (tổ tiên gần nhất có nền hoặc viền; ngang quá 2 px,
  dọc quá 20% cỡ chữ). Nhãn đặt hẳn ngoài thẻ (nhãn dưới nút năng lực) không tính. Thẻ hay chữ đang đổi cỡ thì hạ xuống Gợi ý.
  Cảnh thử kiem-tra mốc 7 thêm chip rộng cố định 300 px có chữ dài hơn chip.
- dung.py mới (đưa do_dung.py của xưởng Mac vào kit): DUNG_LAU (Nên sửa), CAMERA (Gợi ý), bảng % đứng và cú camera. Lệnh mới
  `dung`, `check --mp4`; `film` tự đo ngay trên bản vừa dựng và ghi out/check/dung-<phim>.txt.
- Năm phim ví dụ (vi-du, hinh-moi, bo-cuc, shader, dien-xuat) check Đạt, film vi-du không khung trống; kiem-tra ra đủ mã cũ và CHU_TRAN_THE; C01 dài 8,2 giây không có cú camera nên dung báo CAMERA (Gợi ý).

## 0.7.1 · 04/11/2026 · năm hình mới, từ điển âm thanh, phụ đề một dòng
AD duyệt trên prototype (04/11): trục Hiểu → Tạo ra → Tự làm, giả định, lỗi có thể có cùng icon cảnh báo, CEO kiểm chứng, cổng cửa cuốn
(chọn trong bốn kiểu cổng). Âm thanh: "Duyệt hết", độ to "Vừa"; nhạc chọn bản C, bản nhạc compose lại sau. Phụ đề: "giới hạn phụ đề 1 dòng nhé".
Thành phần đã thêm vào design system trước (TrucNangLuc, GiaDinh, DanhDauLoi, KiemChung, CuaCuon, icon warning, mục Âm thanh).
- Thành phần mới (parts.py): `nut` (nút năng lực có vòng và phần mờ đổi được), `truc`; `gia_dinh`; `danh_dau_loi` (vòng mực đậm 4 px,
  icon warning, dòng lý do; không màu riêng cho lỗi); `dau_dong` (dấu tích 76 px ở góc thẻ); `cua_cuon`, `cong_ten`, `cong_chu`, `pill_dut`.
  engine.js: `trucAt`, `giaDinh`, `danhDauLoi`, `kiemChung`, `cuaCuonMo`, `cuaCuonKet`, `congTen`, `congChu`, `lacDung`. TK có thêm ink, ink45.
- Icon thứ 43: `warning` (tam giác bo góc tông sáng, chấm than tông đậm), đủ năm bộ màu.
- tieng.py mới: chín tiếng tổng hợp bằng code (vao_khung, ai_lam_viec, ai_xong, dau_tich, loi, chuyen_chang, cua_cuon_mo, cua_cuon_ket,
  chuyen_nhip) ở đúng mức đã duyệt. sfx trong cảnh: (lúc, 'tên') hoặc (lúc, 'tên', dB âm). Tên tạm cũ vẫn phát (pop → vao_khung,
  tick → dau_tich, whoosh → chuyen_chang, low → loi, chime → ai_xong), mức kiểu cũ 0..1 bỏ qua.
- Trộn (film.py): giọng −16 LUFS (đo theo BS.1770, audio.lufs), nhạc thấp hơn giọng `nhac_db` (−8) và né giọng `ne_giong_db` (−10, nhìn
  trước 0,15 giây, không nhảy lên giữa hai chữ), tổng −16 LUFS, hạn đỉnh −1,5 dBFS (audio.limit). Trước: giọng chuẩn theo đỉnh, nhạc hạ 7 dB.
- Tự kiểm: TIENG_LA (Chặn), TIENG_CU, TIENG_SAT (Nên sửa), TIENG_DAY (Gợi ý). Dải phụ đề 950–1040 px (phụ đề CC một dòng; trước 860–1040).
- Ví dụ mới examples/hinh-moi (ba cảnh, có tiếng). Phim ví dụ vi-du và mẫu cảnh đổi sang tên tiếng mới, bỏ tiếng cho chữ, dấu hỏi và chữ làm nổi.

## 0.7.0 · 04/11/2026 · chấm AI và tách gộp bằng shader
AD xem trang thử shader (04/11): "Tôi thích shader". Mascot hiện ra dạng điểm ảnh cần thêm glow, làm riêng sau.
Grain, nền gradient, kính và khối 3D đã thử rồi bỏ (AD: "ok thôi bỏ 3 hiệu ứng này nhé"): khung dựng bằng code giữ phẳng.
- shaders.py mới: lớp shader dùng chung gl_layer(u, w, h, glsl) và shade(u, t, {…}) trong scene(t). Mã GLSL viết hàm vec4 shade(vec2 p),
  có sẵn màu brand, nhiễu, gộp mềm smin, cover (khử răng cưa). Mọi lớp vẽ chung một ngữ cảnh WebGL2 rồi chép sang canvas 2D của lớp,
  nên một cảnh có bao nhiêu chấm AI cũng được (trình duyệt chỉ cho khoảng 16 ngữ cảnh mỗi trang).
- Chấm AI mặc định vẽ bằng shader ở mọi cỡ (dot, dot_svg và các thành phần có chấm: thẻ bước, nút kết quả): ba vệt sáng giữ chỗ và
  nhịp quay của bản SVG, thêm dòng chảy chậm; mép sắc. dotWork(id, lúc nhận việc, lúc xong) cho hạt theo luật 29/10: trong chấm là
  vệt nhòe, ra khỏi mép thành chấm đặc xanh chính; xong việc thì hạt chậm dần rồi tan trong 0,7 giây. parts.DOT_GL = False về bản SVG.
- goo_gl(u, w, h, mode): tách và gộp mềm (smin) cho luồng việc: chấm AI nảy ra các bước, các bước gộp thành viên thuốc; mode 1 vẽ
  ruột trắng viền 3 px mực 14% chạy liền quanh cả khối (luật 20). Nhịp mẫu trong examples/shader.
- Bộ tự kiểm hiểu lớp shader: phần trong suốt của canvas không tính là che chữ hay là khối; tâm cụm, cỡ cụm và cảnh môi trường đo theo
  vùng có hình thật. Dừng cuối không tính vùng chấm AI (vệt sáng luôn trôi). Trước đây cảnh có ba chấm lớn bị báo "khung chưa đứng yên".
- Ví dụ mới examples/shader (chấm AI ba cỡ có hạt; tách và gộp hai kiểu). mascot_px (điểm ảnh, chưa có glow) để trong shaders.py, chưa dùng.

## 0.6.0 · 04/11/2026 · lò xo chuẩn, đổi bố cục, quét chuyển động
Ba việc đầu rút từ video John Kim về chuyển động trong app AI, AD đồng ý thứ tự 04/11.
- Lò xo chuẩn theo design system (họ token spring): nhe 0,5 s không vượt (chữ, nhãn, chuyển đổi lặng), gon 0,42 s vượt 4%
  (thẻ, chip, đổi bố cục), nay 0,55 s vượt 10% (điểm nhấn, một lần mỗi khung; mức tối đa luật 20). tokens.py có T.SPRING.
  engine.js: spring(u, kiểu) trả 0 → 1 theo dao động tắt dần, springTo(t, lúc, từ, tới, kiểu). pop() và dấu tích của tickAt()
  giờ đi bằng lò xo nay thay đường back. Camera không dùng lò xo.
- Đổi bố cục bằng một hàm: flipAt(ids, t, lúc, bố_cục_sau, {lo, tre, cong, lay_da, tu}) dời chính các khối đã đặt bằng P (anchor C)
  sang bố cục hang, cot, luoi, chong hay tu_do. Mặc định lò xo gon, lệch nhau t-stagger, đi vòng cung cong lên 6% quãng (luật 19),
  lấy đà 10 px trong 3 khung khi quãng dài hơn 200 px; gọi nối tiếp bằng {tu: bố_cục_trước}. Hộp mờ theo mép đi theo khối.
- Bộ tự kiểm quét chuyển động giữa các mốc (mặc định bật, `check --nhanh` để bỏ): đo mỗi 3 khung, gộp thành khoảng thời gian;
  QUET_CHU_CAT (chữ bị mép khung cắt), QUET_NGUOI_CAT (đầu người bị mép khung cắt), QUET_HINH_CAT (hình trên rig lưới chạm
  mép canvas) kéo dài từ 0,25 s, QUET_CHE (một chỗ trên chữ bị che liền 0,4 s; thẻ lướt qua không tính) đều là Nên sửa, kèm
  "từ … tới … s" và ảnh đánh dấu ở giữa khoảng. Chữ đang ở sau mép che của chính nó (lật số, chữ trồi lên) không tính.
- Đầu người bị mép khung cắt giờ đo từ đỉnh tóc thật (đọc độ trong của ảnh) thay vì mép trên của khung ảnh: trước đây camera
  lùi qua phần trong suốt phía trên tóc cũng bị tính là cắt.
- Đống thẻ: các khối cùng giá trị data-che là một đống, chữ trong đống đè nhau không bị báo (trước chỉ khi chung một khối bọc).
- Ví dụ mới examples/bo-cuc (ba lò xo cạnh nhau; năm chip rải rác → hàng → lưới → cột → đống). Cảnh thử kiem-tra thêm mốc 9
  (chữ trượt ra mép và thẻ dừng che chữ giữa hai mốc; thẻ lướt nhanh không bị báo), dài 9,4 giây.

## 0.5.0 · 04/11/2026 · diễn xuất bằng rig lưới
- AD chọn rig lưới thay rig cắt ở cằm. Cả chân dung là một ảnh phủ lưới 48 × 72 điểm, vẽ bằng WebGL, mỗi điểm theo vài "ghim"
  với trọng số mềm, giống Puppet tool của After Effects: đầu xoay quanh cổ và cổ uốn mềm (không còn đường cắt ở cằm), nét mặt
  trượt trong khuôn mặt để giả quay đầu và cúi ngẩng, mắt khép (chớp) và mở to, mày nhướng, thân phồng khi thở, nghiêng người.
- parts.py: ceo(u, name, w) dựng rig lưới; nguoi(u, src, w, rig) cho ảnh khác (SVG hay PNG) với mốc mặt riêng; RIG_B là mốc chung
  của năm chân dung style B. Ảnh nhúng thẳng vào trang nên không cần preload.
- engine.js: act(u, t, beats, {ph, blink}) với bảng nhịp gat, gat2, lac, nghieng, nhin, ngac, chop, nguoi (lấy đà 0,15 s, dừng
  hơi quá đà, theo luật 8 và 19–22). Lúc đứng yên tự thở và chớp mắt thưa 3,4–4,6 giây một lần (AD chốt thêm chớp mắt 04/11),
  không chớp trong lúc đang diễn nhịp khác; {blink: false} để tắt. rig(u, t, {tilt, nod, shake, lean}) vẫn chạy cho cảnh cũ.
- render.py bỏ tin hiệu năng của WebGL khỏi log. Ví dụ mới examples/dien-xuat (cần portrait-ceo.svg từ design system).

## 0.4.0 · 04/11/2026 · cỡ icon hai tầng
- Tokens theo design system bản 04/11 chiều (AD chọn "hai tầng như chữ"): icon-min 48 px cho mọi icon mang thông tin
  (≈ 17 pt khi xoay ngang máy nhỏ, cỡ icon mặc định của iOS cạnh chữ 17 pt; trùng lưới vẽ 48 của bộ icon), icon-key-min 88 px
  cho icon chính (≈ 17 pt khi để dọc). tokens.py có T.ICON_MIN, T.ICON_KEY_MIN.
- icons.svg gắn data-icon="<tên>" để bộ kiểm nhận ra icon của bộ (cả đồng hồ chạy được).
- parts.py: chip icon 44 → 48 px; nút năng lực icon không dưới 48; dấu hỏi cạnh câu cần nhớ (memo_q) đánh dấu data-icon-chinh;
  ghim trong dải Ghi nhớ đánh dấu data-ky-hieu (ký hiệu đi cùng chữ "Ghi nhớ", không tính cỡ).
- check.py: ICON_NHO (Chặn) icon dưới 48 px sau khi nhân hệ số camera; ICON_CHINH_NHO (Chặn) icon chính dưới 88 px. Icon mờ lùi
  dưới 50% và icon trong data-ky-hieu không tính; data-min trên khối bọc đặt ngưỡng riêng.
- Lỗi cỡ chữ và cỡ icon giờ qua phép thử chuyển động như lỗi che: thứ đang phóng to hay chạy vào khung ở mốc kiểm thì hạ xuống
  Gợi ý (trước đây chip "hóa đơn / phút" đang bật vào bị báo Chặn 18 px).
- Cảnh thử kiem-tra thêm mốc 8 (icon 40 px, dấu hỏi 60 px, thẻ Ghi nhớ, icon đang phóng to), dài 8,4 giây.

## 0.3.0 · 04/11/2026 · xem trên điện thoại
- Tokens theo design system bản 04/11 (AD chốt hai tầng chữ): body-min, label, tab, caption-icon, code lên 32 px; closing 56 px;
  thêm key-min 54 px cho chữ chính. Căn cứ: Apple đặt tối thiểu 11 pt trên iOS; xoay ngang máy nhỏ thì 32 px ≈ 11 pt,
  để dọc (video rộng 360–390 pt) thì 54 px ≈ 10–11 pt.
- parts.py lấy cỡ chữ từ token thay cho số viết cứng: nhãn, chip, nhãn cảnh, dải Ghi nhớ, nhãn dưới nút, cửa sổ code, tên phần.
  Câu chốt mặc định y 876 cho thẻ 56 px nằm trong lề dưới. goal_card, step_card, result_node, scope nhận size / label_size
  cho cảnh sẽ lùi camera ra.
- Đánh dấu chữ chính bằng data-chinh="1": câu chốt, thẻ Ghi nhớ (trừ dải "Ghi nhớ"), tiêu đề nhóm, bong bóng suy nghĩ, tên phần.
- check.py: CHU_NHO theo body-min 32 px; CHU_CHINH_NHO (Chặn) khi chữ chính dưới key-min 54 px; VUNG_PHU_DE khi film.json có
  "phu_de": "cc" (Nên sửa) hoặc "cung" (Chặn), dải 860–1040 px, gộp theo khối. Lề khối chỉ tính thứ thật sự vẽ ra (khung chứa
  rỗng có nội dung đang ẩn không còn bị báo ngoài lề).
- Lệnh mới dt <cảnh> [t …]: ảnh xem như trên điện thoại (xoay ngang máy nhỏ 667 × 375 pt, luồng 360p, để dọc) ở out/dt/.
- Phim ví dụ sửa cho đạt chuẩn mới: C01 dòng phụ 32 px; C02 chữ luồng việc 34 px, rút chữ các bước, thu khoảng cách, lùi camera
  0,94 thay 0,892. Cảnh thử kiem-tra thêm mốc 7 (câu chốt 52 px, nhãn 30 px).

## 0.2.0 · 04/11/2026
- Tự kiểm (check.py) bắt thêm các lỗi đã phải soi bằng mắt khi dựng concept 5, 7, 9:
  - CHU_BI_CHE (Chặn): chữ bị thẻ, chip hay ảnh khác che từ 20%.
  - KHOI_BI_CHE (Nên sửa): thẻ hay ô có chữ bị khối khác chồng lên từ 12% (chip đè hàng ô lịch).
  - MAT_BI_CHE (Chặn): mặt người bị che từ 30% (câu chốt đè người).
  - NGUOI_BI_CAT (Chặn lúc camera đứng yên, Nên sửa lúc camera đi): đầu người bị mép khung cắt.
  - ANH_HONG (Chặn): ảnh không tải được.
  - LECH_TAM (Nên sửa): tâm thị giác của cụm chính lệch quá 240 px (luật bố cục 4); không đo ở cảnh có ảnh môi trường kín khung.
  - CUM_NHO (Gợi ý): cụm chính dưới 8 cột và dưới 4 hàng (luật bố cục 5).
- Vật đang chuyển động (bay ngang qua) mà đè hay che thì hạ xuống Gợi ý, áp cả cho CHU_DE_CHU.
- Thuộc tính mới: data-che="1" cho nhóm cố ý xếp chồng (đống thẻ, xấp giấy, mặt bàn che người); data-nguoi="<tên>" cho ảnh người
  không nằm trong assets/characters; data-nen="1" cho mảng nền không tính vào bố cục. Báo cáo gộp theo vật che.
- examples/kiem-tra: cảnh thử bộ kiểm, mỗi mốc một lỗi cố ý; chạy check phải ra đúng các mã ghi đầu file.
- Đã chạy lại: phim ví dụ Đạt; sáu phim mở bài C7, C9 (ba hệ hình) Đạt, không báo nhầm.

## 0.1.0 · 03/11/2026
- Bản đầu, gom từ mã Bài 2 (bản final 1/11, F34 luồng việc 2/11, luật chuyển động 1–18).
- Tokens từ design system AI for CEO (bản 2); màu nhấn theo bài qua `use_accent`.
- Engine: render(t) thuần, camera 2D có đường cong ease-a…d, vùng đầu trượt cùng cảnh (sửa lỗi nhãn đứng lại của bản 2g),
  mép khung làm mờ vật bị cắt, cú trượt 0,6 giây ghép theo điểm ảnh khác nền.
- 16 thành phần của design system trong parts.py; bộ 42 icon, năm bộ màu.
- film.json: cảnh gắn vào chữ đầu tiên trong lời đọc, ranh giới cảnh tự rơi vào khoảng lặng gần nhất.
- Tự kiểm (check.py): cỡ chữ theo hệ số camera, chữ bị cắt, chữ đè chữ, chữ đè nét, lề, dừng cuối, khớp chữ; khung trống ở chỗ chuyển cảnh.
- align.py: nhận dạng giọng tiếng Việt offline rồi khớp với lời đã duyệt; chế độ ước lượng cho animatic.
- Phim ví dụ 3 cảnh, đã chạy: check Đạt, không khung trống, blur 60° chạy được.

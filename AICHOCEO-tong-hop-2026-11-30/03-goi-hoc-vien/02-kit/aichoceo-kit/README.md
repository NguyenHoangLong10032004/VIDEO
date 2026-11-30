# Kit dựng phim AI cho CEO

Bộ mã dựng video bài giảng hoạt hình của khóa AI cho CEO bằng code: mỗi cảnh là một trang HTML 1920 × 1080 có hàm `render(t)`, chụp từng khung ở 24 hình/giây rồi ghép thành MP4. Gom từ mã đã dựng Bài 2 (bản final 1/11/2026), làm lại thành bộ dùng chung cho mọi bài.

- Nhận diện: design system **AI for CEO** (https://claude.ai/artifact/34T9ZxUf3dyARfMqakJZhL). `aichoceo/tokens.json` là bản sao tokens; đổi tokens thì đổi ở design system trước, rồi chép lại vào đây.
- Luật: `claude/luat-brand-chuyen-dong-ai-for-ceo.md` trong project AI CHO CEO. Luật thắng mọi mặc định trong kit.
- Quy trình: kit này là bước 4 (Thực thi). Chỉ dựng khi đã có storyboard có cột Ý đồ và bản thu giọng đã khóa.

## Trong kit

| Đường dẫn | Dùng để |
|---|---|
| `aichoceo/tokens.py`, `tokens.json` | Màu, chữ, lề, vùng, thang nhịp, đường cong; `use_accent('green')` đặt màu nhấn của bài |
| `aichoceo/engine.js` | Runtime của trang cảnh: đường cong, thang nhịp, camera 2D, vùng đầu đứng yên, mép mờ, trượt cảnh, mọi hàm chuyển động |
| `aichoceo/page.py` | `P` (đặt phần tử), `M` (phần tử di chuyển), `page()` ghép trang |
| `aichoceo/parts.py` | 21 thành phần dùng chung: 16 vẽ bằng đúng mã của Bài 2, 5 hình AD duyệt 04/11 trên prototype |
| `aichoceo/shaders.py` | Lớp shader dùng chung (`gl_layer`), chấm AI bằng shader, tách và gộp mềm (`goo_gl`) |
| `aichoceo/icons.py`, `icons.json` | Bộ 43 icon hai tông (thêm `warning` 04/11), năm bộ màu; đồng hồ chạy được |
| `aichoceo/film.py` | Dựng phim theo `film.json`: plan, stills, check, render, film, sheet |
| `aichoceo/check.py` | Tự kiểm bằng máy trước mỗi lô duyệt |
| `aichoceo/align.py` | Mốc từng chữ của giọng đọc (sherpa-onnx, offline) hoặc ước lượng khi chưa có bản thu |
| `aichoceo/tieng.py` | Từ điển âm thanh: chín tiếng AD duyệt 04/11, mỗi tiếng một nghĩa, đúng mức trộn đã duyệt |
| `aichoceo/audio.py`, `render.py` | Đo độ to (LUFS), hạn đỉnh, nhạc né giọng, ghép tiếng; chụp khung, motion blur 60° |
| `scenes/mau_canh.py` | Mẫu một cảnh, có hợp đồng với `film.py` |
| `examples/vi-du/` | Phim ví dụ 3 cảnh (22,75 giây): thẻ báo cáo, luồng việc (F34 Bài 2), thẻ ghi nhớ |
| `examples/dien-xuat/` | CEO diễn bằng rig lưới: thở, chớp mắt, gật, lắc, nghiêng đầu, nhìn sang, nhận ra |
| `examples/shader/` | Chấm AI bằng shader ở ba cỡ, có hạt (`dotWork`); tách và gộp mềm giữ nét 3 px (`goo_gl`) |
| `examples/bo-cuc/` | Ba lò xo chuẩn cạnh nhau; năm chip đổi bố cục bằng `flipAt`: rải rác → hàng → lưới → cột → đống |
| `examples/hinh-moi/` | Năm hình duyệt 04/11, có tiếng: trục Hiểu → Tạo ra → Tự làm; giả định, lỗi có thể có, CEO kiểm chứng; cổng cửa cuốn |
| `assets/fonts/` | Wix Madefor Display (một font cho mọi chữ từ 9/11), JetBrains Mono 500 cho cửa sổ code (đủ dấu tiếng Việt) |
| `assets/ds-assets.json` | Mã asset của mascot, chân dung, ảnh minh họa trong design system |

## Bắt đầu một bài

Kit chạy trên Python 3 có numpy, Pillow, Playwright + Chromium, ffmpeg (máy đám mây của Claude có sẵn cả; không cài lại Playwright).

```bash
export PYTHONPATH=$K                     # $K = thư mục kit (chứa aichoceo/)
B=<thư mục nháp>/bai3                    # thư mục của bài
cp -r $K/examples/vi-du $B && rm -f $B/scenes/*.py && cp $K/scenes/mau_canh.py $B/scenes/
```

Trong `$B`:

1. `loi-doc.txt`: lời đọc đã duyệt, mỗi đoạn lớn cách nhau một dòng trống.
2. Bản thu đã khóa → `python3 -m aichoceo.align giong-doc.wav loi-doc.txt -o words.json`. Lệnh in tỉ lệ khớp và những chỗ bản thu đọc khác lời đã duyệt; báo các chỗ đó cho người duyệt (cổng giọng đọc). Chưa có bản thu thì `align uoc-luong loi-doc.txt -o words.json` để làm animatic, và ghi rõ là mốc ước lượng.
3. `film.json`: tên, màu nhấn, giọng, chữ, danh sách cảnh (mỗi cảnh có chữ đầu tiên trong lời đọc). Mô tả đầy đủ ở đầu `aichoceo/film.py`.
4. Mỗi cảnh một file trong `scenes/`, chép từ `mau_canh.py`.
5. `python3 -m aichoceo.film film.json plan`: xem bảng cảnh, mốc giọng, số khung.

## Dựng một cảnh

`build(c)` trả `dict(body, js, cam, sfx, keys)`:

- **body**: HTML ghép từ `parts.py` đặt bằng `P(id, x, y, html)`. Vùng đầu (nhãn cảnh, tiêu đề nhóm) dùng `tag()`, `title()`: đứng yên, không theo camera, trượt cùng cảnh.
- **js**: `function scene(t){…}` gọi các hàm của engine. Thời điểm lấy từ chữ: `c.word('một mục tiêu')`, `c.word(..., end=True)`, `c.words_at('cụm')` cho chữ kiểu B; truyền vào JS bằng `consts(T_GOAL=…)`. Độ dài lấy từ thang nhịp: `T_STAGGER`, `T_MORPH`, `T_SWAP`, `T_ENTER`, `T_CAMERA`, `T_TEXT_A/B/C`, `T_HIGHLIGHT`, `T_HOLD_END`.
- **cam**: `[{'t':0,'x':960,'y':540,'s':1}, {'t':…, 'd':0.85, 'x':…, 'y':…, 's':…, 'e':'a'}]`. Camera chỉ 2D; đứng yên khi thẻ đang vào hay đổi trạng thái; chỉ đi giữa hai chặng.
- **sfx**: `[(lúc, 'tên'), (lúc, 'tên', dB)]`, tên trong từ điển âm thanh (`aichoceo/tieng.py`): `vao_khung`, `ai_lam_viec`, `ai_xong`, `dau_tich`, `loi`, `chuyen_chang`, `cua_cuon_mo`, `cua_cuon_ket`, `chuyen_nhip`. Mức đã duyệt nằm sẵn trong kit; dB âm chỉ khi cần nhỏ hơn (vd `-3`). Chữ, nhãn, giả định, câu chốt, dấu tích tổng kết vào im lặng; mỗi chặng tối đa hai tiếng, cách nhau từ 0,25 giây. Tên tạm cũ (`pop`, `tick`, `whoosh`, `low`, `chime`) vẫn phát nhưng tự kiểm báo `TIENG_CU`.
- **keys**: các mốc để chụp ảnh xem trước và tự kiểm (khoảnh khắc chính, cuối cảnh).

**Lò xo (0.6.0):** thẻ, chip, dấu tích đi bằng lò xo chuẩn thay vì đường cong có thời lượng. `spring(t - lúc, 'nhe'|'gon'|'nay')` trả 0 → 1; `springTo(t, lúc, từ, tới, kiểu)`. `nhe` (0,5 s, không vượt) cho chữ, nhãn và chuyển đổi lặng; `gon` (0,42 s, vượt 4%) cho thẻ, chip, đổi bố cục; `nay` (0,55 s, vượt 10%) cho điểm nhấn, một lần mỗi khung. Camera vẫn đi bằng đường cong `a`.

**Shader (0.7.0):** chấm AI (`dot`, `dot_svg`, chấm trong thẻ bước và nút kết quả) vẽ bằng shader ở mọi cỡ, tự vẽ mỗi khung. Trong `scene(t)`: `dotWork(pid, lúc nhận việc, lúc xong)` cho hạt bay ra rồi tan; không gọi thì chấm chỉ có vệt sáng trôi và thở. Tách và gộp mềm cho luồng việc: `goo_gl(u, w, h, mode)` đặt bằng `P`, mỗi khung `shade(u, t, {u_b: [[x, y, r]…], u_pill: [x, y, nửa đoạn, r], u_k: 44, u_mode})`. Hiệu ứng shader mới thì viết `gl_layer(u, w, h, glsl)` với hàm `vec4 shade(vec2 p)`; đừng phủ grain, nền gradient, kính hay khối 3D (AD đã bỏ 04/11). Xem `examples/shader`.

**Đổi bố cục (0.6.0):** đặt các khối bằng `P(id, x, y, …)` ở bố cục đầu, rồi `flipAt(ids, t, lúc, {kieu: 'hang'|'cot'|'luoi'|'chong'|'tu_do', cx, cy, gap, cot, …})`; lần sau `flipAt(ids, t, lúc2, bố_cục_mới, {tu: bố_cục_trước})`. Thứ tự `ids` là thứ tự trong bố cục mới. Mặc định đã theo luật 13, 19, 21: lò xo gon, lệch nhau `T_STAGGER`, vòng cung cong lên, lấy đà khi quãng dài; đổi bằng `{lo, tre, cong, lay_da}`. Đống thẻ: gắn cùng một giá trị `data-che` cho mọi khối trong đống từ lúc bắt đầu gom. Xem `examples/bo-cuc`.

Hàm chuyển động hay dùng (engine.js): `spring` / `springTo`, `flipAt`, `dotWork`, `shade`, `vin`, `pop`, `wipe` (mép trước mờ, luật 18), `swapWords` (đổi thì của chữ), `doneAt` (chấm AI → dấu tích), `run` (chấm dữ liệu chạy trước, dây vẽ theo), `draw`, `breathe`, `tickAt`, `textA` / `textB` / `textC` (ba cách chữ vào), `highlight` (chữ đổi sang primary), `mup` / `mout` / `neqAt` / `mark` (ghép cụm chữ), `memoTab` / `memoQ`, `readBand` (hiệu ứng đọc), `typingDots` (AI đang trả lời), `clockRun`, `rig` (CEO thở, nghiêng, gật), `mascotAt`, `flood` (vào khung chuyển mục).

Thành phần (parts.py) theo design system: ChamAI `dot`, The `card` / `doc_card`, Chip `chip` / `text_chip` / `tag`, NutNangLuc `node`, ChuoiBuoc `num` / `tick`, TieuDeNhom `title` + `hl`, CauChot `closing`, TheGhiNho `memo_card` + `memo_q`, BongBongSuyNghi `thought` + `thought_dots`, BongBongThoai `speech` + `answer`, LuongViec `goal_card` / `step_card` / `result_node` / `wires` / `comet` / `scope`, KhungChuyenMuc `section`, HinhM3 `m3`, CuaSoCode `code_window` + `kw` `st` `cm` `fn` `tx`, HieuUngDoc `reading_page`, ChuHien `line_c` / `words_b` / `masked_words`; ảnh kiểu A `img_card`; nhân vật `ceo`, `mascot`.

Năm hình duyệt 04/11 (design system: TrucNangLuc, GiaDinh, DanhDauLoi, KiemChung, CuaCuon), xem `examples/hinh-moi`:
- **Trục Hiểu → Tạo ra → Tự làm** (nhịp 3): `nut(pid, icon, tên, số)` cho nút có vòng và phần mờ đổi được; `truc(pid, [(x0, x1)…], y, [nhãn…])`; JS `trucAt(pid, t, {chay, doan: [lúc…], nhom: [[id nút…]…], het})`. Tiếng `chuyen_chang` lúc chấm chạy.
- **Giả định** (nhịp 4): `gia_dinh(pid, html)` trong thẻ; JS `giaDinh(pid, t, lúc)`. Im lặng.
- **Lỗi có thể có** (nhịp 4): `danh_dau_loi(pid, giá_trị, lý_do, nhan=…)`; JS `danhDauLoi(pid, t, lúc)`. Tiếng `loi`.
- **CEO kiểm chứng** (nhịp 4): `dau_dong(pid)` ở góc thẻ kết quả; JS `kiemChung(t, {nguoi, nhin, gat, doc, dai, dau, cham, day})` (đọc chậm, gật, dấu tích sau cú gật 0,25 giây, dây đi tiếp sau 0,8 giây). Tiếng `dau_tich` rồi `chuyen_chang`. Hàm này gọi `act` cho người đó; nhịp diễn khác truyền qua `nhip`.
- **Cổng cửa cuốn** (nhịp 5): `cua_cuon(pid, ket=…)`, `cong_ten(pid, tên, tich=…)`, `cong_chu(pid, html, ly_do)`, `pill_dut(text)`; JS `cuaCuonMo`, `cuaCuonKet`, `congTen`, `congChu`, `lacDung` (phương án lắc trước cửa kẹt). Tiếng `cua_cuon_mo`, `cua_cuon_ket`.

Thiếu thành phần thì thêm vào design system và `parts.py` trước khi dựng; đừng để mỗi cảnh tự chế một kiểu (luật 15). Hình mới chỉ vào kit sau khi AD duyệt trên prototype chuyển động 1080p trong một bài thật.

## Lệnh

```bash
python3 -m aichoceo.film film.json stills C02            # ảnh tĩnh ở các mốc keys, cỡ thật
python3 -m aichoceo.film film.json stills C02 3.2 --luoi # chồng lưới 12 cột, lề, ba vùng, tỉ lệ vàng
python3 -m aichoceo.film film.json check                 # tự kiểm cả phim (hoặc check C02 C03; --nhanh bỏ quét chuyển động)
python3 -m aichoceo.film film.json dt C02 9.03            # ảnh xem như trên điện thoại: xoay ngang máy nhỏ, 360p, để dọc (out/dt/)
python3 -m aichoceo.film film.json film --ban 2 --720    # phim bản 2 + bản 720p xem điện thoại; xong tự in bảng hình đứng và camera
python3 -m aichoceo.film film.json dung                  # hình đứng và camera trên bản dựng mới nhất (hoặc dung out/phim.mp4 C02)
python3 -m aichoceo.film film.json check --mp4 out/phim.mp4   # tự kiểm, gộp cả DUNG_LAU và CAMERA của phim đó
python3 -m aichoceo.film film.json sheet --ban 2         # ảnh ghép khoảnh khắc chính, gửi kèm lô
python3 -m aichoceo.film film.json film --ban final --mb 60 --720   # xuất final: motion blur 60°
```

Trộn tiếng (0.7.1, chốt 04/11): giọng −16 LUFS; chín tiếng ở đúng mức đã duyệt; nhạc trong `film.json` (`"nhac"`, bản C: mở bài, chuyển mục, kết bài cộng nền rất nhỏ dưới cảnh giảng) thấp hơn giọng `"nhac_db"` (mặc định −8 dB) và tự hạ thêm `"ne_giong_db"` (−10 dB) khi có giọng; tổng −16 LUFS, đỉnh −1,5 dBFS. Phim không lời giữ mức tiếng như khi có giọng. Bản nhạc của khóa đang chờ compose lại.

Ra file trong `$B/out/`: phim, `-720.mp4`, stem tiếng (`-giong.wav`, `-hieu-ung.wav`, `-nhac.wav`), `-moc.txt` (mốc từng cảnh cho trang góp ý), ảnh tĩnh, báo cáo tự kiểm `out/check/bao-cao.txt` kèm ảnh đánh dấu lỗi. Clip cache theo nội dung cảnh trong `$B/clips/` (blur: `clips_mb60/`); đổi ảnh cùng đường dẫn thì cache tự biết.

## Xem trên điện thoại

Học viên xem cả xoay ngang lẫn để dọc (AD chốt 04/11). Chữ chia hai tầng: chữ chính từ `key-min` 54 px (đọc được khi để dọc, video rộng 360–390 pt), mọi chữ cần đọc khác từ `body-min` 32 px (≈ 11 pt khi xoay ngang máy nhỏ, theo mức tối thiểu của Apple). Cảnh lùi camera ra thì chữ phải lớn hơn để sau khi nhân hệ số vẫn đạt (`goal_card(..., size=34)` lùi 0,94). Trước khi chốt khung nhiều chữ, xem `dt`: khung 360p cho biết dấu tiếng Việt còn đọc được không. Phụ đề (AD chốt 04/11): bật tắt được (CC), một dòng, tối đa 42 ký tự, khoảng 17 ký tự mỗi giây, hộp phụ đề trong 950–1040 px. Khai báo `"phu_de": "cc"` trong `film.json` để tự kiểm báo chữ nằm trong dải đó; bố cục và vùng chốt giữ nguyên. Xuất file phụ đề từ mốc giọng: để sau.

Icon cũng hai tầng (AD chốt 04/11): mọi icon mang thông tin từ `icon-min` 48 px (≈ 17 pt khi xoay ngang), icon chính từ `icon-key-min` 88 px (≈ 17 pt khi để dọc). Icon chính là vật chính của khung (chấm AI biến thành icon giữa khung, icon đứng một mình làm hình chính) và dấu hỏi cạnh câu cần nhớ: bọc `data-icon-chinh="1"` (memo_q tự gắn). Chip dùng icon 48 px. Icon trang trí trong ô đã có chữ nói cùng điều (ghim trong dải Ghi nhớ) thì `data-ky-hieu="1"`. Cần icon nhỏ hơn thì rút bớt thứ trên khung, không thu icon.

## Tự kiểm

`check` đo trong trang ở các mốc keys và cuối cảnh. **Chặn**: chữ cần đọc dưới `body-min` 32 px sau khi nhân hệ số camera (≈ 11 pt khi xoay ngang trên điện thoại nhỏ), chữ chính (`data-chinh`: câu chốt, Ghi nhớ, tiêu đề nhóm, bong bóng suy nghĩ, tên phần) dưới `key-min` 54 px (CHU_CHINH_NHO: đọc được khi xem dọc), icon dưới `icon-min` 48 px (ICON_NHO), icon chính (`data-icon-chinh`) dưới `icon-key-min` 88 px (ICON_CHINH_NHO), chữ bị mép khung cắt, chữ đè chữ, chữ đè đường nối hay viền, chữ bị thẻ, chip hay ảnh khác che (CHU_BI_CHE), mặt người bị che (MAT_BI_CHE), đầu người bị mép khung cắt lúc camera đứng yên (NGUOI_BI_CAT), ảnh không tải được (ANH_HONG), lỗi JS, chữ tràn ra ngoài thẻ, chip hay ô chứa nó (CHU_TRAN_THE, 0.7.2: thẻ phải co theo chữ; nhãn đặt hẳn dưới nút là chú thích, không tính). **Nên sửa**: chữ hay khối ngoài lề (140 px hai bên, 100–940 px dọc; không tính lúc camera đang đi), thẻ hay ô có chữ bị khối khác chồng lên (KHOI_BI_CHE), tâm thị giác của cụm chính lệch quá 240 px (LECH_TAM, luật bố cục 4; không đo ở cảnh có ảnh môi trường kín khung), khung chưa đứng yên trong 1 giây cuối (không tính vùng chấm AI), cụm chữ không thấy trong lời đọc, hiệu ứng âm thanh ngoài cảnh, chữ trong dải phụ đề 950–1040 px khi `film.json` có `"phu_de": "cc"` ("cung" thì Chặn). **Âm thanh** (0.7.1): tên tiếng không có trong từ điển là Chặn (TIENG_LA); tên tạm cũ là Nên sửa (TIENG_CU); hai tiếng cách nhau dưới 0,25 giây là Nên sửa (TIENG_SAT); ba tiếng trong 1,5 giây là Gợi ý (TIENG_DAY). **Gợi ý**: thiếu keys, khối bị mép khung cắt nên đang mờ đi, cụm chính dưới 8 cột và 4 hàng (CUM_NHO), đè hay che khi một trong hai vật đang chuyển động, chữ hay icon dưới ngưỡng lúc đang phóng to hay chạy vào khung. Ngoài các mốc, `check` quét chuyển động mỗi 3 khung (0.6.0; `--nhanh` để bỏ): chữ bị mép khung cắt, đầu người bị mép khung cắt, hình trên rig lưới chạm mép canvas kéo dài từ 0,25 giây, hay một chỗ trên chữ bị che liền 0,4 giây đều là **Nên sửa**, kèm khoảng thời gian và ảnh đánh dấu (`*_quet_*.png`). Thứ lướt qua nhanh hơn không bị báo; lỗi đã báo ở mốc không báo lại. Lớp shader chỉ tính chỗ có hình: phần trong suốt của canvas không che chữ và không tính vào cụm (0.7.0). Kết luận: Đạt / Sửa rồi giao / Làm lại (từ 3 lỗi Chặn). Lệnh `film` còn báo khung trống ở chỗ chuyển cảnh. Sửa bộ kiểm thì chạy lại `examples/kiem-tra`: phải ra đúng các mã ghi đầu file cảnh.

**Hình đứng và camera** (0.7.2, `dung.py`, luật 23 và 24 chốt 7/11): đo trên phim đã dựng, ở 8 hình/giây, cỡ 192 × 108. Hình đứng liền từ 4 giây trong lúc có lời là **Nên sửa** (DUNG_LAU); cảnh dài hơn 8 giây không có cú camera nào là **Gợi ý** (CAMERA). Khung đọc (chữ dài người xem cần đọc) khai báo `"doc": [(từ, tới), …]` (giây trong cảnh) trong dict của `build()` để không bị tính; khung đọc được đứng theo 17 ký tự/giây cộng 1 giây. Kèm bảng mỗi cảnh: % đứng khi có lời, đoạn đứng dài nhất, số cú camera; cả phim: % đứng, cú camera mỗi phút. `film` tự chạy phép đo này; `dung` hay `check --mp4` chạy riêng. Luật 25 (mỗi nhịp một cú máy liền mạch) tính ở cấp nhịp nên máy không đo; cảm giác nhịp vẫn xem bằng mắt.

Cố ý tràn (đám chip tràn khung, CEO bị cắt ở mép dưới) thì thêm `data-tran="1"`; chữ cố ý nằm trên viền (nhãn khung Phạm vi) thì `data-onstroke="1"`; nhãn được phép 24 px thì `data-min="24"`. Cố ý xếp chồng (đống thẻ, xấp giấy, mặt bàn che nửa dưới người) thì `data-che="1"` trên nhóm đó. Ảnh người không nằm trong `assets/characters` (ảnh cắt nền, chân dung tạo bằng AI) thì thêm `data-nguoi="<tên>"` để bộ kiểm nhận ra; `data-nguoi="tran"` khi người cố ý bị mép khung cắt. Mảng nền không muốn tính vào bố cục thì `data-nen="1"`.

Máy chỉ đo được phần đo được. Ý đồ, nhịp, gu vẫn do người duyệt chấm trên ảnh và trang góp ý.

## Nhân vật và ảnh

Mascot, chân dung style B, ảnh minh họa kiểu A nằm trong design system, không nằm trong kit. Cần cái nào thì lấy đúng cái đó: xem `assets/characters/README.md`.

**Diễn xuất (0.5.0):** `ceo(u, name, w)` dựng chân dung trên rig lưới (giống Puppet tool, không tách bộ phận). Trong `scene(t)`: `act(u, t, [['gat', c.word('đồng ý')], ['nghieng', lúc, {'dir': -1, 'giu': 0.8}]])`. Kiểu nhịp: `gat`, `gat2`, `lac`, `nghieng`, `nhin`, `ngac`, `chop`, `nguoi`; `dir` là hướng (1 phải, −1 trái), `giu` là số giây giữ tư thế. Luật 8: mỗi cảnh tối đa một hai nhịp mỗi người, gắn với chữ; lúc đứng yên rig tự thở và chớp mắt thưa. Nhiều người cạnh nhau thì lệch pha thở bằng `{ph: i * 0.7}`. Ảnh khác style B (chân dung tạo bằng AI) dùng `nguoi(u, đường dẫn, w, rig)` với mốc mặt đo một lần (mẫu: `RIG_B` trong `parts.py`). Chưa có: tay và thân (cần tư thế mới), quay hẳn sang ngang (đổi hoặc lật hình).

## Đổi kit

Sửa trong thư mục kit, chạy lại phim ví dụ (`check` phải Đạt, `film` không có khung trống), tăng `VERSION` trong `aichoceo/__init__.py`, ghi `CHANGELOG.md`, chạy `python3 tools/dong_goi.py` để dựng lại `kit-text.json`, rồi publish lại vào artifact kit (đọc artifact trước).

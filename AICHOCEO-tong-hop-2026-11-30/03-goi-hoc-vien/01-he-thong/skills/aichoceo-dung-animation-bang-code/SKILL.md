---
name: "aichoceo-dung-animation-bang-code"
description: "Dựng video bài giảng hoạt hình của project AI cho CEO bằng code (HTML → MP4) theo design system AI for CEO, khớp từng chữ giọng đọc, tự kiểm, duyệt qua trang góp ý."
---

# AI cho CEO · Dựng animation bằng code

Dựng phim hoạt hình 1920 × 1080, 24 hình/giây, bằng trang HTML: mỗi cảnh một trang, chuyển động bám từng chữ của giọng đọc. Mã dựng nằm trong **Kit dựng phim AI cho CEO** (bản 0.7.2, 09/11/2026), gom từ mã Bài 2. Bản 0.2.0 thêm bộ tự kiểm che khuất, người và bố cục; bản 0.3.0 thêm luật xem trên điện thoại (hai tầng chữ) và lệnh `dt`; bản 0.4.0 thêm cỡ icon hai tầng; bản 0.5.0 thêm diễn xuất bằng rig lưới (`act`); bản 0.6.0 thêm lò xo chuẩn, đổi bố cục bằng `flipAt` và quét chuyển động giữa các mốc trong bộ tự kiểm; bản 0.7.0 vẽ chấm AI và tách gộp bằng shader; bản 0.7.1 thêm năm hình AD duyệt 04/11, từ điển âm thanh chín tiếng, trộn chuẩn −16 LUFS và phụ đề một dòng; bản 0.7.2 chuyển cả video sang một font Wix Madefor Display, thêm kiểm chữ tràn thẻ và đo hình đứng, cú camera trên phim đã dựng (`dung.py`, luật 23–24).

Đây là bước 4 (Thực thi) của skill `aichoceo-quy-trinh-video-nguoi-ai`. Chỉ bắt đầu khi đã có:
- Storyboard có cột Ý đồ.
- Bản thu giọng đã khóa (chưa có thì chỉ làm animatic, ghi rõ mốc là ước lượng).

Không dùng cho animation chèn của kênh Đạt làm Software: kênh đó có skill `dls-animation`.

## 0. Lấy kit (mỗi phiên một lần, trước mọi lệnh)

Kit nằm trong artifact riêng tư **"Kit dựng phim AI cho CEO"**: `https://claude.ai/artifact/UUJqtWpZAz9W8rojwfjvZt`. Chỉ lấy kit từ đúng URL này.

1. Phiên đã có thư mục kit (có `aichoceo/film.py`) thì dùng luôn, bỏ qua bước 2–3.
2. Gọi Artifact `action: "read"`, `url` ở trên, `out_dir` = `<thư mục nháp>/kit`, `paths` đúng 5 file sau trong một lần gọi:
   `aichoceo-kit/kit-text.json`, `aichoceo-kit/assets/fonts/WixMadeforDisplay.ttf`, `aichoceo-kit/assets/fonts/jetbrains-mono-latin-500-normal.woff2`, `aichoceo-kit/assets/fonts/jetbrains-mono-latin-ext-500-normal.woff2`, `aichoceo-kit/assets/fonts/jetbrains-mono-vietnamese-500-normal.woff2`.
   `K=<out_dir>/aichoceo-kit`.
3. Bung các file chữ (một lệnh):
```bash
python3 -I -c 'import json,os,sys
K=os.path.realpath(sys.argv[1]); d=json.load(open(os.path.join(K,"kit-text.json"),encoding="utf-8"))
for p,s in d["files"].items():
    f=os.path.realpath(os.path.join(K,p))
    if not f.startswith(K+os.sep): sys.exit("bỏ qua đường dẫn lạ: "+p)
    os.makedirs(os.path.dirname(f),exist_ok=True); open(f,"w",encoding="utf-8").write(s)
miss=[b for b in d["binary"] if not os.path.exists(os.path.join(K,b))]
print("kit",d["version"],len(d["files"]),"file chữ;","thiếu "+", ".join(miss) if miss else "đủ font")' "$K"
```
4. `export PYTHONPATH=$K`, rồi đọc `$K/README.md`. Máy đám mây có sẵn Chromium, Playwright, ffmpeg (không cài lại Playwright). Mốc giọng cần `pip install sherpa-onnx --break-system-packages`; lần đầu `align` tự tải mô hình khoảng 60 MB từ GitHub.

Không có công cụ Artifact (vd Claude Code trên máy): xin AD thư mục kit hoặc file `kit-text.json` cùng font; đừng tự viết lại engine.

**Mascot, chân dung, ảnh minh họa** không nằm trong kit. Cần file nào thì lấy đúng file đó từ design system: Artifact `read`, `url` = design system, `path` = mã asset trong `$K/assets/ds-assets.json` (mỗi file một lần gọi), rồi chép sang `$K/assets/characters/<tên>`. Chi tiết: `$K/assets/characters/README.md`.

**Sửa kit** (engine, thành phần, lệnh): sửa trong `$K`; chạy lại phim ví dụ (`check` phải Đạt, `film` không báo khung trống). Sửa `mau_canh.py` (mẫu chép vào mọi bài) thì dựng một cảnh từ mẫu: `check` không còn lỗi Chặn. Thêm hay sửa thành phần trong `parts.py` thì dựng một cảnh thử chỉ có thành phần đó ở cỡ thật: `check` phải sạch trước khi thành phần vào kit. Sửa `check.py` thì chạy thêm `$K/examples/kiem-tra`: `check` phải ra đúng các mã ghi đầu file cảnh thử. Tăng `VERSION` trong `aichoceo/__init__.py`, ghi `CHANGELOG.md`; `python3 tools/dong_goi.py`. Rồi đọc artifact kit (`read` để lấy trang tổng kết, và `read` với `path` = `aichoceo-kit/kit-text.json` để chắc bản đang đăng là bản mình dựa vào), sửa mục Nhật ký trên trang, publish vào đúng `url` đó: `file_path` = trang tổng kết, `files` = `aichoceo-kit/kit-text.json` (font không đổi thì không gửi lại). Thành phần mới thì thêm vào design system trước. Token đổi thì đổi ở design system trước, rồi chép `project/tokens.json` vào `aichoceo/tokens.json` của kit.

## 1. Đọc trước

- **Design system "AI for CEO":** https://claude.ai/artifact/34T9ZxUf3dyARfMqakJZhL. Đọc `project/README.md`.
  - Kit có bản sao `aichoceo/tokens.json`. Design system đổi tokens thì chép bản mới vào kit rồi đóng gói lại; không gõ mã màu hay cỡ chữ vào cảnh.
  - Dùng lại 21 thành phần (trong `parts.py`) trước khi vẽ hình mới. Thiếu thì thêm vào design system và `parts.py` trước khi dựng.
  - Màu nhấn: cả khóa một màu, xanh thương hiệu (`"mau_nhan": "blue"`; anh Đạt chốt 19/11, không xoay màu theo bài). Kit tự đổi giá trị khác về blue.
- **Từ điển hình:** https://claude.ai/artifact/V2JPqVpcLJdsTj4urnwgSu. Mỗi khái niệm lặp lại của khóa có đúng một hình. Hình mới nào một cảnh tạo ra cho một khái niệm thì đăng ký ngay lần dùng đầu thành một dòng "Chờ prototype" (không đợi tới lần lặp lại); từ lần dùng thứ hai, cảnh phải dùng lại đúng dòng đó. Khái niệm chưa có dòng, hoặc dòng đang "Chờ prototype": không đưa hình mới vào bài bằng ảnh tĩnh hay mô tả; dựng prototype chuyển động 1080p trong ngữ cảnh một bài thật để AD duyệt (hai hình cùng nói một ý thì dựng cả hai trên cùng đoạn để AD chọn). Hình được duyệt thì vào design system rồi vào kit.
- **Luật brand và chuyển động:** `claude/luat-brand-chuyen-dong-ai-for-ceo.md` trong project AI CHO CEO. Luật này thắng mọi mặc định trong kit và trong skill.
- **Xem trên điện thoại (AD chốt 04/11):** học viên xem cả xoay ngang lẫn để dọc. Mọi ngưỡng tính sau khi nhân hệ số camera.
  - Chữ: chữ chính (câu chốt, câu ghi nhớ, tiêu đề nhóm, câu hỏi trong bong bóng, tên phần) từ 54 px (`key-min`); mọi chữ cần đọc khác từ 32 px (`body-min`).
  - Icon: mọi icon mang thông tin từ 48 px (`icon-min`); icon chính từ 88 px (`icon-key-min`). Icon chính là icon làm vật chính của khung (chấm AI biến thành icon giữa khung, icon đứng một mình làm hình chính) và dấu hỏi cạnh câu cần nhớ. Không tính icon mờ lùi và icon trang trí trong ô đã có chữ nói cùng điều (ghim trong dải Ghi nhớ).
  - Điều cần nhớ không nằm ở chữ phụ hay icon nhỏ, vì khi để dọc chúng không đọc được.
  - Phụ đề (chốt 04/11): bật tắt được (CC), một dòng, tối đa 42 ký tự, khoảng 17 ký tự mỗi giây, hộp phụ đề trong 950–1040 px; bố cục và vùng chốt giữ nguyên. Không đặt chữ cần đọc trong 950–1040 px. Chữ trên hình là từ khóa, không chép lời đọc. Xuất file phụ đề: để sau.
- **Một font (AD chốt 09/11):** Wix Madefor Display cho mọi chữ, kể cả tiêu đề, câu lớn, câu hỏi, câu chốt, câu ghi nhớ, con số. Tiêu đề 700 (`T.TITLE`); câu lớn, câu hỏi, câu chốt, câu ghi nhớ 600 (`T.DISPLAY`, `chu_lon()` của `parts.py`); nhãn và chip 600; chữ thường 500. `serif()` và `T.SERIF` chỉ còn là tên cũ cho cảnh đã viết, nay ra Wix Madefor Display 600. Thẻ chứa chữ co theo chữ, không đặt bề rộng cố định rồi để chữ tràn.
- **Âm thanh (chốt 04/11):** mục Âm thanh của design system và dòng Âm thanh của luật brand. Chín tiếng, mỗi tiếng đúng một nghĩa cho cả khóa (tiếng AI cao và sáng, tiếng người thấp và ấm); chữ, nhãn, giả định, câu chốt, dấu tích tổng kết vào im lặng; mỗi chặng tối đa hai tiếng, cách nhau từ 0,25 giây. Nhạc theo bản C: mở bài, khung chuyển mục, kết bài, cộng một lớp nền rất nhỏ dưới cảnh giảng; bản nhạc đang chờ compose lại. Trang nghe thử: https://claude.ai/artifact/VzcBG86w4CcM2ekBuCKgfp.
- **Gu AD:** skill `ai-for-ceo-tu-cham` và `claude/gu-ai-for-ceo.md`: bắt buộc đọc trước khi dựng khung đầu tiên; chưa đọc được thì dừng và báo, không dựng theo trí nhớ.
- **Khung hình:** 24 hình/giây theo brand, thay cho mặc định 30 của skill `video-making`.

## 2. Kiến trúc (đã có trong kit)

- **Trang cảnh:** hàm `render(t)` thuần; mọi vị trí, độ mờ, trạng thái là hàm của `t`; không đồng hồ thật, không CSS animation. Trang báo READY sau khi font và ảnh decode xong.
- **Hai lớp:** `world` dưới camera; `hud` (vùng đầu: nhãn cảnh, tiêu đề nhóm) đứng yên, vẫn trượt cùng cảnh khi chuyển cảnh. Dùng `tag()`, `title()` của `parts.py`. Thẻ Câu hỏi của CEO đặt trong `world` như mọi vật trên dải, không đặt ở `hud` (luật bố cục 3, anh chọn 17/11).
- **Cả nhịp một thế giới (luật 25, cách dựng thử 17/11 trên 7.3 nhịp 5):** các cảnh của một nhịp dùng chung một mô-đun thế giới trong `scenes/` (vd `_the_gioi.py`) vẽ cả dải theo thời gian của nhịp `t + c.v0`, mốc lấy từ `words.json` của cả bài; camera là một danh sách khóa chung, mỗi cảnh nhận trạng thái lúc vào cảnh và các cú bắt đầu trong cảnh (không cú nào vắt qua ranh giới cảnh, để `dung` đếm đúng). `film.json` nối các cảnh bằng `"vao": "cat"`: khung cuối cảnh trước và khung đầu cảnh sau là một hình nên cú cắt không thấy. Vật dời chỗ đặt bằng `P` và dời bằng cách đổi vị trí hộp ngoài kèm hộp mờ theo mép (như `flipAt`), để vật bị mép khung cắt tự mờ đi.
- **Camera:** chỉ 2D, keyframe `{t, d, x, y, s, e}` với đường cong `ease-a` … `ease-d`; đứng yên khi thẻ đang vào hay đổi trạng thái.
- **Mốc chữ:** `align.py` nhận dạng giọng (sherpa-onnx, zipformer-vi) rồi khớp với lời đã duyệt; cảnh lấy thời điểm bằng `c.word('cụm chữ')`, không gắn vào giây tự đặt.
- **Phim:** `film.json` gắn mỗi cảnh vào chữ đầu tiên của nó; ranh giới cảnh tự rơi vào khoảng lặng gần nhất (dưới −60 dB, từ 60 ms), nên không sót đầu chữ câu sau. Cảnh không có lời (style frame, khung chuyển mục): `"khong_giong": true, "dai": <giây>`. Luôn khai báo `"phu_de": "cc"` (phụ đề bật tắt được, AD chốt 04/11) để tự kiểm báo chữ trong dải phụ đề.
- **Chuyển cảnh:** cú trượt 0,6 giây; ghép mỗi điểm ảnh lấy khung khác nền `ground` hơn (lấy `min` làm thẻ trắng xám đi).
- **Cache:** clip theo nội dung trang cảnh và thời gian sửa ảnh, nên đổi ảnh cùng đường dẫn cũng dựng lại.
- **Âm thanh (0.7.1):** `sfx=[(lúc, 'tên'), (lúc, 'tên', dB âm)]` với tên trong từ điển âm thanh `aichoceo/tieng.py`: `vao_khung` (chỉ thẻ chính), `ai_lam_viec`, `ai_xong` (chữ ký của chấm AI), `dau_tich` (người kiểm chứng), `loi`, `chuyen_chang` (dữ liệu hay camera sang chặng), `cua_cuon_mo`, `cua_cuon_ket`, `chuyen_nhip` (khung chuyển mục; đặt sớm 0,25 giây trước cú cắt). Mức đã duyệt ("Vừa") nằm sẵn trong kit, không tự đặt mức. Trộn: giọng −16 LUFS, nhạc trong `film.json` (`"nhac"`) thấp hơn giọng 8 dB và tự né giọng thêm 10 dB, tổng −16 LUFS, đỉnh −1,5 dBFS; xuất kèm stem. Tên tạm cũ (`pop`, `tick`, `whoosh`, `low`, `chime`) vẫn phát nhưng tự kiểm báo `TIENG_CU`.
- **Shader (0.7.0):** chấm AI ở mọi cỡ vẽ bằng shader; `dotWork(pid, lúc nhận việc, lúc xong)` cho hạt bay ra rồi tan. Tách và gộp mềm của luồng việc: `goo_gl`. Mẫu: `$K/examples/shader`.
- **Năm hình duyệt 04/11 (0.7.1):** trục Hiểu → Tạo ra → Tự làm (`nut`, `truc`, JS `trucAt`); giả định (`gia_dinh`, `giaDinh`); lỗi có thể có (`danh_dau_loi` với icon `warning`, `danhDauLoi`; không màu riêng cho lỗi); CEO kiểm chứng (`dau_dong`, `kiemChung`); cổng cửa cuốn của nhịp phán đoán (`cua_cuon`, `cong_ten`, `cong_chu`, `cuaCuonMo`, `cuaCuonKet`, `lacDung`). Mẫu có tiếng: `$K/examples/hinh-moi`.
- **Motion blur:** chỉ ở lần xuất final, 60°, 12 mẫu quanh `t`; khung đứng yên giữ nguyên. Máy thiếu RAM thì chạy lần lượt, không song song.
- **Lò xo (0.6.0):** `spring(t - lúc, 'nhe'|'gon'|'nay')` trả 0 → 1 theo dao động tắt dần, `springTo(t, lúc, từ, tới, kiểu)`; ba mức theo token `spring-*` của design system: nhe 0,5 s không vượt, gon 0,42 s vượt 4%, nay 0,55 s vượt 10%. `pop()` và dấu tích của `tickAt()` đã nảy bằng lò xo nay. Camera không dùng lò xo.
- **Đổi bố cục (0.6.0):** `flipAt(ids, t, lúc, {kieu: 'hang'|'cot'|'luoi'|'chong'|'tu_do', …}, {tu: bố_cục_trước})` dời chính các khối đã đặt bằng `P(id, x, y, …)` (anchor C) sang bố cục mới: lò xo gon, lệch nhau `T_STAGGER`, vòng cung cong lên, lấy đà khi quãng dài hơn 200 px. Thứ tự `ids` là thứ tự trong bố cục mới. Mẫu: `$K/examples/bo-cuc`.
- **Diễn xuất (0.5.0):** `ceo(u, name, w)` dựng chân dung style B trên rig lưới (giống Puppet tool); trong `scene(t)` gọi `act(u, t, [[kiểu, lúc, {dir, giu}]…])` với kiểu `gat`, `gat2`, `lac`, `nghieng`, `nhin`, `ngac`, `chop`, `nguoi`. Lúc đứng yên rig tự thở và chớp mắt thưa. Ảnh người khác dùng `nguoi(u, đường dẫn, w, rig)` với mốc mặt đo một lần. Mẫu: `$K/examples/dien-xuat`.

## 3. Làm một bài

1. Chép `$K/examples/vi-du` thành thư mục bài trong thư mục nháp; xóa ba cảnh ví dụ, chép `$K/scenes/mau_canh.py` vào `scenes/`.
2. Lời đã duyệt vào `loi-doc.txt` (đoạn lớn cách nhau một dòng trống). `python3 -m aichoceo.align giong.wav loi-doc.txt -o words.json`: báo người duyệt tỉ lệ khớp và những chỗ bản thu đọc khác lời đã duyệt (cổng giọng đọc).
3. Khai báo cảnh trong `film.json`, rồi `python3 -m aichoceo.film film.json plan` để xem mốc, độ dài, số khung.
4. Dựng từng cảnh theo dòng storyboard:
   - Ghi lời đọc, hình, ý đồ, thành phần dùng ở đầu file cảnh.
   - Chọn thành phần dùng chung. Cái mới đến từ cách xếp, không từ hình mới; cùng một ý thì cùng một hình.
   - Bố cục theo lưới 12 cột và ba vùng; điểm nhìn ở điểm tỉ lệ vàng; cụm chính cân và đủ lớn. Xem bằng `stills <cảnh> <t> --luoi`.
   - Cỡ chữ và cỡ icon theo hai tầng (mục 1): lấy từ token qua `parts.py` (`T.size(...)`, `T.ICON_MIN`, `T.ICON_KEY_MIN`), không gõ số. Icon dựng tay thì từ 48 px; icon chính từ 88 px. Cảnh sẽ lùi camera ra thì dựng chữ và icon lớn hơn để sau khi nhân hệ số vẫn đạt (`goal_card`, `step_card`, `result_node` nhận `size`, `scope` nhận `label_size`); không đạt thì rút bớt thứ trên khung hoặc lùi ít hơn.
   - Gắn chuyển động vào chữ, độ dài lấy từ thang nhịp (`T_ENTER`, `T_SWAP`, `T_CAMERA`…). Mỗi lúc một điểm nhìn; lớp sau trễ một nhịp; thứ đã có biến thành thứ tiếp theo; kể tiến độ bằng trạng thái; chữ vào theo A, B, C, không gõ từng ký tự.
   - Thẻ, chip, đổi bố cục đi bằng lò xo gon; điểm nhấn (dấu tích, cú bật vào khung) bằng lò xo nay, mỗi khung một lần; chuyển đổi lặng bằng nhe. Không tự đặt độ quá đà bằng `back` hay số tay.
   - Các khối xếp lại (rải rác thành hàng, hàng thành lưới, gom thành đống) thì dùng `flipAt` để chính các khối đó dời đi; không cho cụm mờ đi rồi hiện ở bố cục mới.
   - CEO và người trong thẻ chân dung: tối đa một hai nhịp `act` mỗi người mỗi cảnh, mỗi nhịp gắn một chữ (`c.word(...)`); nhiều người cạnh nhau thì lệch pha thở `{ph: i * 0.7}`.
   - Nội dung đã nằm sẵn khi cảnh trượt vào. Kết khung bằng khoảnh khắc "xong" rồi dừng ít nhất 1 giây (`"giu"` trong `film.json`).
   - Cần khối nhỏ hơn thì dựng lại ở đúng cỡ, không thu bằng `scale()` hay `chip(size<1)`: chữ bên trong sẽ dưới 32 px, icon dưới 48 px.
   - Gắn thuộc tính cho bộ kiểm ngay lúc dựng: nhóm cố ý xếp chồng (đống thẻ, xấp giấy, mặt bàn che nửa dưới người) thì `data-che="1"`; đống gom bằng `flipAt` thì gắn cùng một giá trị `data-che` cho mọi khối trong đống từ lúc bắt đầu gom; ảnh người không nằm trong `assets/characters` (ảnh cắt nền, chân dung tạo bằng AI) thì `data-nguoi="<tên>"`, cố ý để mép khung cắt thì `data-nguoi="tran"`; mảng nền không tính vào bố cục thì `data-nen="1"`; chữ chính dựng tay (không qua `closing`, `memo_card`, `title`, `thought`, `section`) thì `data-chinh="1"`; icon chính dựng tay (không qua `memo_q`) thì bọc `data-icon-chinh="1"`; icon trang trí trong ô đã có chữ nói cùng điều thì `data-ky-hieu="1"`. Icon của bộ phải vẽ bằng `ico()` (tự gắn `data-icon`), không dán SVG tay, để bộ kiểm đo được.
   - Tiếng: chỉ đặt tiếng cho sự kiện có trong từ điển âm thanh, đúng tên của nghĩa đó; chữ, nhãn, chữ làm nổi, giả định, câu chốt vào im lặng. Không dùng một tiếng cho hai việc; sự kiện mới cần tiếng thì thêm dòng "Chờ nghe thử" và để AD nghe trên bản trộn có giọng trước.
   - Khai báo `keys` (khoảnh khắc chính) để chụp và tự kiểm. Đặt `keys` lúc mọi thứ đã đứng yên, không giữa lúc vật đang bay hay đang nảy; khoảng giữa các mốc đã có phần quét chuyển động của `check` lo.
5. `stills` các khoảnh khắc chính ở cỡ thật, tự xem. Khung nhiều chữ hay nhiều icon thì chạy thêm `dt <cảnh> <t>`: ảnh xem như trên điện thoại (xoay ngang máy nhỏ 667 × 375 pt, luồng 360p, để dọc) ở `out/dt/`. Gửi người duyệt. Người duyệt gật rồi mới `film --ban <số> --720`.

## 4. Tự kiểm trước mỗi lô

1. `python3 -m aichoceo.film film.json check`: phải không còn lỗi Chặn. Ảnh đánh dấu lỗi ở `out/check/`. Máy đo (kit 0.7.2):
   - **Chặn:** chữ dưới 32 px sau khi nhân hệ số camera (`CHU_NHO`, ≈ 11 pt khi xoay ngang máy nhỏ); chữ chính dưới 54 px (`CHU_CHINH_NHO`, không đọc được khi để dọc); icon dưới 48 px (`ICON_NHO`); icon chính dưới 88 px (`ICON_CHINH_NHO`, không nhận ra khi để dọc); chữ bị mép khung cắt; chữ đè chữ; chữ đè đường nối; chữ bị thẻ, chip hay ảnh khác che (`CHU_BI_CHE`); mặt người bị che (`MAT_BI_CHE`); đầu người bị mép khung cắt lúc camera đứng yên (`NGUOI_BI_CAT`); ảnh không tải được (`ANH_HONG`); lỗi JS; tên tiếng không có trong từ điển âm thanh (`TIENG_LA`); chữ tràn ra ngoài thẻ, chip hay ô chứa nó (`CHU_TRAN_THE`, 0.7.2; nhãn đặt hẳn dưới nút là chú thích, không tính).
   - **Nên sửa:** lề 140 px; thẻ hay ô có chữ bị khối khác chồng lên (`KHOI_BI_CHE`); tâm cụm chính lệch quá 240 px (`LECH_TAM`, không đo ở cảnh có ảnh môi trường kín khung); dừng cuối chưa đủ 1 giây; cụm chữ không thấy trong lời đọc; chữ trong dải phụ đề 950–1040 px khi `film.json` có `"phu_de": "cc"` (`"cung"` thì Chặn); tên tiếng tạm cũ (`TIENG_CU`); hai tiếng cách nhau dưới 0,25 giây (`TIENG_SAT`).
   - **Gợi ý:** cụm chính dưới 8 cột và dưới 4 hàng (`CUM_NHO`); khối bị mép khung làm mờ; đè hay che khi một trong hai vật đang bay ngang qua; chữ hay icon dưới ngưỡng lúc đang phóng to hay chạy vào khung (đo lại lúc đứng yên); ba tiếng trong 1,5 giây (`TIENG_DAY`).
   - **Quét giữa các mốc (Nên sửa, kèm "từ … tới … s" và ảnh `*_quet_*.png`):** đo mỗi 3 khung, không tính lúc cảnh đang trượt vào hay ra. Chữ bị mép khung cắt (`QUET_CHU_CAT`), đầu người bị mép khung cắt (`QUET_NGUOI_CAT`, đo từ đỉnh tóc thật), hình trên rig lưới chạm mép canvas (`QUET_HINH_CAT`) kéo dài từ 0,25 giây; một chỗ trên chữ bị che liền 0,4 giây (`QUET_CHE`; thẻ lướt qua không tính). Chữ đang ở sau mép che của chính nó (lật số, chữ trồi lên) không tính. `check --nhanh` bỏ phần quét khi chỉ cần đo các mốc.
   - **Hình đứng và camera (0.7.2, đo trên phim đã dựng):** lệnh `film` tự in bảng mỗi cảnh (% đứng khi có lời, đoạn đứng dài nhất, số cú camera) và ghi `out/check/dung-<phim>.txt`. `DUNG_LAU` (Nên sửa): hình đứng liền từ 4 giây khi có lời (luật 23). `CAMERA` (Gợi ý): cảnh dài hơn 8 giây không có cú camera (luật 24). Khung đọc khai báo `"doc": [(từ, tới), …]` (giây trong cảnh) trong dict trả về của `build()` để không bị tính. Chạy riêng: `film.json dung [phim.mp4]` hoặc `check --mp4 <phim>` để gộp vào báo cáo tự kiểm.
2. Máy chưa đo: cảm giác của chuyển động ở tốc độ thật (xem phim, không chỉ ảnh tĩnh), tiếng có đúng nghĩa và đúng lúc không (nghe bản trộn bằng tai nghe; nhạc không lấn lời lúc giảng), tương phản của chữ đặt thẳng lên ảnh, ảnh người thiếu `data-nguoi`, chữ chính hay icon chính chưa được đánh dấu, icon vẽ tay không qua `ico()`, dấu tiếng Việt còn đọc được ở 360p, ý đồ, độ cụ thể, nhịp; **đường nối đè chữ giữa hai mốc** (kit 0.7.2 chỉ đo đường nối đè chữ ở các mốc `keys`, chưa quét giữa mốc; ca F14/F32 Bài 2); **cùng một khái niệm vẽ bằng hai icon khác nhau trong phim** (kit chưa có phép đo; ca F20/F31/F36 Bài 2). Phần này soát bằng mắt trên `stills` và `dt`, và bằng skill `ai-for-ceo-tu-cham`.
3. `film` báo khung trống ở chỗ chuyển cảnh: phải không có.
4. `sheet --ban <số>`: ảnh ghép khoảnh khắc chính gửi kèm lô.
5. Chạy skill `ai-for-ceo-tu-cham` trước khi gửi AD.
6. Hai lỗi chưa đo được ở mục 2 do người dựng soát trước khi gửi: xem phim ở tốc độ thật, theo dõi từng đường nối đi qua chữ; rồi đối chiếu Từ điển hình để mỗi khái niệm lặp lại chỉ có một icon trong cả phim. Khi AD sửa một lỗi thuộc nhóm "Máy chưa đo" thì ghi dòng Bài học ngay trong ngày (skill `bb-so-chung`), Tầng "Thiếu thước đo (chỉ thấy khi động)", Máy kiểm "Chưa đo" kèm tên người soát.

**Yêu cầu cho kit 0.7.3 (chưa làm; đến khi kit có thì hai lỗi trên vẫn do người soát):**
- `QUET_DAY_DE_CHU` (Nên sửa): thêm vào phần quét giữa mốc, báo chữ bị đường nối đè liền từ 0,25 giây, kèm ảnh `*_quet_*.png`.
- `VUNG_DAU_DE` (Nên sửa; bản thử 17/11 trên phim 7.3 nhịp 5 bắt được 6 đoạn mà kit 0.7.2 bỏ qua; mã thử ở `02-kit/aichoceo-kit/tools/kiem_vung_dau.py`): mỗi 3 khung, ẩn `hud`, chụp, đếm điểm ảnh khác màu nền trong hộp của từng khối vùng đầu đang hiện (độ mờ từ 0,3, không đang phóng to hay bay), nới 10 px; từ 30 điểm ảnh và liền từ 0,25 giây thì báo, ghi "camera đứng" hay "lúc camera đi". Bắt được cả đường kẻ, trục, viền lọt qua khe giữa các chữ của vùng đầu. Cú zoom-through có chủ ý cần một thuộc tính để bỏ qua.
- Cảnh khai `data-khai-niem="<tên>"` trên mỗi icon mang khái niệm lặp lại của khóa; lint cấp phim `ICON_LECH` (Nên sửa) báo cùng khái niệm mà hai tên icon khác nhau, ghi cảnh và giây.
- `check` xuất thêm `out/check/su-kien.json`: mỗi 3 khung, mỗi khối có thể thấy gồm id, loại, bbox, khối nào đang đè hay che nó, tên icon và khái niệm. Do máy sinh, không do người dựng viết, để người chấm độc lập đọc cùng ảnh (xem `ai-for-ceo-tu-cham`, Bước 5).

Cố ý tràn khung thì `data-tran="1"`; chữ cố ý nằm trên viền thì `data-onstroke="1"`; cố ý xếp chồng thì `data-che="1"` (các khối cùng giá trị là một đống); icon trang trí đi cùng chữ thì `data-ky-hieu="1"`.

## 5. Duyệt

**Trang góp ý video**
- Là một artifact:
  - Video 720p (`-720.mp4`) tải lên làm asset.
  - Danh sách cảnh có mốc thời gian (`-moc.txt`).
  - Bật comment.
- Tên điểm neo ghi bản, mốc và cảnh, ví dụ "2g · 04:29.5 · F31 · Lập trình".
- Khi người duyệt báo xong một vòng thì đọc thread.
  - Trả lời trong đúng thread, không tự đóng.
  - Đề xuất cách sửa bằng ảnh trước và sau, chưa render cả phim.
- Bài 2 đang dùng trang https://claude.ai/artifact/Sk8gJKWZ7wE443SyVzzRVb.

**Nhịp duyệt**
- Duyệt theo lô 5–10 cảnh.
- Mỗi lần dựng cả phim một số phiên bản (`--ban 2`, `2b`…), kèm danh sách thay đổi.
- Trước khi sửa một cảnh, giữ bản cũ của file cảnh đó.

**Âm thanh:** tiếng hay nhạc mới duyệt trên bản trộn có giọng đọc (trang nghe thử, so bản có và không có), không duyệt trên từng tiếng rời. Bản đã duyệt mới vào `tieng.py` của kit.

**File giao:** `film --ban final --mb 60 --720`, đổi tên thành `Bai<số>-<tên bài>-final-1080p.mp4`, kèm bản 720p để xem trên điện thoại.

## 6. Không có After Effects (bản Học Viện)

Học Viện không dùng After Effects, nên cả bài dựng bằng code từ đầu tới bản final; không có nhánh giao animator và không có bước tinh chỉnh sau khi xuất. Bản Bluebolt còn nhánh After Effects cho shot diễn kỹ và grain; bản này bỏ nhánh đó.

- **Nhân vật chỉ làm những gì kit làm được:** CEO và người trong thẻ chân dung diễn bằng rig lưới (`act`: gật, gật hai nhịp, lắc, nghiêng đầu, nhìn sang, nhận ra, nghiêng người, chớp mắt); mascot đổi tư thế bằng cách thay hình (tư thế a và b trong `mascot()`), lật hình khi đổi hướng. Cần tay, thân, toàn thân, đi bộ hay tư thế chưa có thì sửa từ KB: đổi cách kể (để vật làm thay người, dùng thẻ chân dung, dùng tư thế có sẵn), hoặc xin Bluebolt hình tư thế mới qua design system (AD duyệt trên prototype). Không giao animator.
- **Motion blur 60°** làm trong kit ở lần xuất final (`--mb 60`), không cần phần mềm khác.
- **Grain và texture: không có.** Khung dựng bằng code giữ phẳng, và bản final là bản phẳng đó (AD 04/11 bỏ grain, nền gradient, kính, khối 3D dựng bằng code; grain chỉ làm ở After Effects của Bluebolt). Bản thử texture C9: hạt 2–3 px ở 1080p bị nén H.264 xóa gần hết, hạt 6–10 px mới còn nhưng phim nặng thêm 13–62%. Muốn có grain thì phải thành một bước trong kit và AD duyệt trên bản thử trước.
- **Sửa sau QC:** sửa file cảnh rồi dựng lại cảnh đó (cache theo nội dung cảnh nên chỉ cảnh đổi được dựng lại), rồi xuất lại final. Không vá trên file video.
- **File giao và file nguồn:** final 1080p H.264, bản 720p, stem tiếng (giọng, hiệu ứng, nhạc) và `-moc.txt` do lệnh `film` tạo. File nguồn để lưu ở Cổng Bàn giao là thư mục bài: `film.json`, `scenes/`, `words.json`, `loi-doc.txt`, giọng và nhạc, kèm số bản kit. Master ProRes (`AICHOCEO_MASTER=prores`) không cần trong luồng này; chỉ bật nếu sau này ghép phim trong một phần mềm dựng khác.

## 7. Lỗi đã gặp

- **Đường tự vẽ để lại đốm:** `stroke-dasharray: 1` để lại một đốm tròn ở đầu kia. Dùng `1 2` (kit đã dùng).
- **Nhãn vùng đầu đứng lại:** nhãn nhấc ra khỏi camera rồi không trượt theo cảnh. Engine của kit cho vùng đầu trượt cùng cảnh; đừng tự đặt nhãn ngoài `tag()`, `title()`.
- **Cache dùng clip cũ:** đổi ảnh cùng đường dẫn mà cache không biết. Kit đưa thời gian sửa ảnh vào khóa cache.
- **Khung trống giữa hai cảnh:** cảnh sau trượt vào khi chưa có gì trên sân khấu. Để nội dung nằm sẵn, chuyển động bắt đầu sau.
- **Chromium crash:** chạy ba tiến trình blur song song làm Chromium crash.
- **Logo vẽ lại:** trông như bị đồ lại. Dùng file chính thức.
- **AD đã bỏ hai kiểu làm nổi:** ô màu sau chữ và chữ gõ từng ký tự. Làm nổi bằng `highlight()` (chữ đổi sang `primary`); chữ vào khung theo ba cách A, B, C.
- **Thu khối bằng scale (C5 ví dụ, 03/11):** tờ lịch thu 0,82 cho vừa phòng làm mọi chữ trong đó còn 23 px và icon còn 30–37 px. Dựng tờ lịch ở đúng cỡ.
- **Icon nhỏ (04/11):** AD từng góp ý icon bị nhỏ. Trước kit 0.4.0, chip dùng icon 44 px và cảnh gõ tay 36–44 px; để dọc, 44 px chỉ còn khoảng 9 pt. Giờ chip 48 px, mọi icon từ 48, icon chính từ 88.
- **Lỗi phải soi bằng mắt trước kit 0.2.0 (03/11):** chip "Nhập hàng · chờ" chồng lên hàng ô ngày, câu chốt đè người ở hệ hình C, đầu người bị khung cắt lúc camera đặt xuống ở hệ hình B, cụm chính dồn nửa trên khung, thẻ che tên vùng bản đồ ở C5 mở bài. Kit 0.2.0 bắt được cả năm, với điều kiện ảnh người có `data-nguoi`.
- **Luồng việc lùi ra toàn cảnh (04/11):** kiểu F34 lùi camera tới 0,892 với chữ 32 px chỉ còn 28,5 px, không đạt luật 32 px. Phim ví dụ của kit dùng chữ 34 px, rút chữ các bước, thu khoảng cách để chỉ lùi tới 0,94.
- **mix-blend-mode trong cảnh:** mỗi `P(...)` là một lớp riêng nên lớp `soft-light` không trộn được với ảnh nền bên dưới mà chỉ phủ xám lên khung. Muốn phủ texture lên nền thì ghép sẵn vào ảnh.
- **Texture mịn bị nén xóa:** xem mục 6; khung dựng bằng code giữ phẳng.
- **Tiếng tạm dùng cho mọi thứ (trước kit 0.7.1):** `pop` và `tick` gắn cả cho thẻ phụ, dấu hỏi, chữ làm nổi, nên một tiếng mang nhiều nghĩa. Giờ dùng từ điển âm thanh; chữ và nhãn im lặng.
- **Nhạc nền dưới lời giảng:** nghiên cứu cho thấy nhạc nền dưới phần giảng làm người học nhớ kém hơn (Moreno & Mayer 2000). AD chọn bản C (có lớp nền rất nhỏ dưới cảnh giảng); giữ lớp đó không giai điệu, thấp hơn giọng khoảng 20 dB.
- **Lỗi giữa hai mốc (04/11):** bộ kiểm trước 0.6.0 chỉ đo ở mốc, nên chữ trượt qua mép khung hay thẻ dừng che chữ giữa hai mốc lọt qua. Kit 0.6.0 quét mỗi 3 khung; vẫn xem phim ở tốc độ thật trước khi gửi.
- **Dây đè nhãn lặp lại (F14 bản 2d, F32 bản 2g):** nhãn nằm dưới nút nên dây cắt qua chữ; sửa ở F14 rồi lặp lại ở F32 vì máy chưa đo đường nối đè chữ giữa mốc và không ai rà cả phim. Giờ là mục "Máy chưa đo" có người soát (mục 4) và là yêu cầu `QUET_DAY_DE_CHU` cho kit.
- **Cùng khái niệm khác icon (F20 bản 2f, F31 bản 2g):** sửa F20 xong, F31 vẫn khác kiểu nên AD nói lại. Chưa có phép đo nào; đối chiếu Từ điển hình cho cả phim trước khi gửi, mục 4.
- **Đầu người bị tính là cắt khi chưa cắt (04/11):** trước 0.6.0 bộ kiểm đo đầu từ mép trên của khung ảnh, nên camera lùi qua phần trong suốt phía trên tóc (C7 hướng B) bị báo cắt. Giờ đo từ đỉnh tóc thật.
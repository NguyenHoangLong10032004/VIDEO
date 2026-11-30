# Mascot AI cho CEO · bộ file chuẩn (bản 2, 30/11/2026, AD đã duyệt 15 dáng)

Mascot chốt là `mascot-master.png` (gốc: `mascot-hero-t.png` trong design system "AI for CEO"). Mọi hình mascot mới phải giống ảnh này.

| File | Dùng để |
| --- | --- |
| `mascot-master.png` | Bản chuẩn, nền trong suốt. Image 1 của mọi lần tạo hình |
| `mascot-character-sheet.png` | Tờ nhân vật, nhãn tiếng Anh cho AI đọc. Image 2 của mọi lần tạo hình |
| `so-do-dang/pose-NN-<tên>.png` | Sơ đồ dáng P02–P16. Image 3 khi tạo pose đó |
| `mascot-spec-for-ai.txt` | Character spec, prompt T1, T2, P02–P16 và khối tự chấm, tiếng Anh, dán hoặc đính kèm thẳng vào ChatGPT |
| `mascot-spec.json` | Số đo, mã màu, danh sách pose cho máy dựng và máy chấm |
| `mascot-character-sheet-v2.png` | Tờ nhân vật đầy đủ để xem và gửi người khác: sheet v1, xoay 4 hướng (T1), 5 biểu cảm (T2), 15 dáng đã duyệt. Khi tạo ảnh mới vẫn đính kèm sheet v1 làm Image 2 (gọn, AI đọc nhãn dễ hơn) |

Cách tạo một ảnh:
1. ChatGPT, chat mới, chế độ tạo ảnh. Mỗi ảnh một chat.
2. Đính kèm Image 1, Image 2, và sơ đồ dáng của pose (Image 3).
3. Gửi khối CHARACTER SPEC, rồi gửi prompt của ảnh đó (trong `mascot-spec-for-ai.txt`).
4. Ảnh ra thì gửi khối AUDIT. Có dòng FAIL thì tạo lại trong chat mới; sửa trong cùng chat tối đa 2 lần.
5. Gửi Claude bản PNG lớn nhất, tên `pose-NN-ban-X.png`. Claude chấm, tách nền, chỉnh màu, căn khung 2048 × 2048 (mascot cao 1500 px) rồi đưa AD duyệt.

Không lật ngang ảnh để có chiều ngược: chữ S sẽ ngược. Hướng dẫn đầy đủ: doc "Mascot AI cho CEO · Guideline tạo hình bằng AI".


15 dáng đã duyệt (nền trong suốt, khung 2048 × 2048, bóng đèn 212 px) nằm trong kit: `assets/characters/mascot-pose-NN-<tên>.png`. P07 (khoan đã) AD giữ bản hiện tại; tay giơ cao nên đọc như gọi chú ý.

Trong gói tổng hợp này còn có:
- `pose-duyet/`: 15 dáng đã duyệt (cùng file với kit), `bulbs.json` là tâm bóng đèn theo tỉ lệ khung.
- `xoay-va-bieu-cam/`: T1 xoay 4 hướng, T2 năm biểu cảm (đã duyệt).
- `mascot-duyet-pose-2026-11-30.png`: tờ AD duyệt.
- `anh-goc-chatgpt/`: ảnh gốc đội tạo (`-ban-1` lần đầu, `-ban-2` bản sửa; P06, P07, P10, P11, P15 dùng bản 2).
- `mascot-guideline-tao-hinh-AI.pdf`: bản xuất của guideline.
- `tool/`: script vẽ sơ đồ dáng, character sheet, spec, tách nền và chuẩn hóa (chạy bằng Python 3, cần Pillow, scipy, rembg, playwright).

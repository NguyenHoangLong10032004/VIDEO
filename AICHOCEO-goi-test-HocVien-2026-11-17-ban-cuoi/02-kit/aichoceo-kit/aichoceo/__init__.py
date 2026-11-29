"""Kit dựng phim hoạt hình AI cho CEO (HTML → MP4).

Gom từ mã đã dựng Bài 2 · Bản đồ năng lực AI (bản final 1/11/2026), làm lại thành bộ dùng chung cho mọi bài:
- tokens lấy từ design system "AI for CEO" (aichoceo/tokens.json là bản sao),
- engine: mỗi cảnh là một trang HTML có hàm render(t) thuần, camera 2D, vùng đầu đứng yên,
- thành phần dùng chung (parts.py) vẽ bằng đúng mã của Bài 2,
- dựng phim theo film.json: cảnh nối nhau bằng cú trượt ngang, giọng đọc, hiệu ứng, nhạc, motion blur 60° khi xuất final,
- tự kiểm (check.py) và khớp chữ giọng đọc (align.py).

Đọc README.md trước khi dùng."""
import os

VERSION = '0.7.2+mac1'
DATE = '2026-11-17'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONTS = os.path.join(ROOT, 'assets', 'fonts')
CHARACTERS = os.path.join(ROOT, 'assets', 'characters')
FPS = 24
W, H = 1920, 1080

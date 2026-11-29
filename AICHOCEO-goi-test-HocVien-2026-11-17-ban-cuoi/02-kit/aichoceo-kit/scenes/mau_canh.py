"""C00 · Tên cảnh — MẪU. Chép file này vào <thư mục bài>/scenes/ rồi đổi tên (vd c04_doc_hop_dong.py).

Ghi ở đây, trước khi dựng:
- Dòng storyboard: lời đọc của cảnh, hình, Ý ĐỒ (cảnh này trỏ về trụ cột hay proof point nào), chữ trên hình.
- Thành phần dùng chung sẽ dùng (parts.py). Thiếu thì thêm vào design system và parts.py trước.

Hợp đồng với film.py:
- build(c) trả dict: body (HTML), js (định nghĩa function scene(t){…}), cam (keyframe camera), sfx [(lúc, tên, mức)],
  keys (mốc để chụp ảnh xem trước và tự kiểm), có thể thêm css, preload (ảnh dùng trong <image> của SVG).
- c.word('cụm chữ') trả lúc giọng đọc bắt đầu cụm đó (giây tính từ đầu cảnh); c.word(..., end=True) lúc đọc xong;
  c.words_at('cụm') lúc từng chữ (cho chữ kiểu B); c.dur độ dài cảnh. Gắn mọi sự kiện vào chữ, không vào giây tự đặt.
- Độ dài chuyển động lấy từ thang nhịp trong JS: T_STAGGER, T_MORPH, T_SWAP, T_ENTER, T_CAMERA, T_TEXT_A/B/C, T_HIGHLIGHT.
- Cảnh vào bằng cú trượt ngang 0,6 giây (film.json vao = truot): nội dung đã nằm sẵn khi trượt vào, chuyển động bắt đầu sau.
- Kết bằng khoảnh khắc "xong" rồi dừng ít nhất 1 giây (film.json "giu" thêm thời gian sau lời nếu cần)."""
from aichoceo.parts import *          # P, M, card, chip, dot, title, closing, memo_card, wires, … (xem parts.py)
from aichoceo import tokens as T

NAME = 'Tên cảnh'


def build(c):
    T_IN = c.word('chữ đầu', default=0.8)          # default chỉ để chạy thử; có words.json thì bỏ default
    body = tag('Ví dụ minh họa')
    body += P('the1', 960, 540, card(label('Nội dung thẻ', 34), 640, main=True), z=4)
    body += closing('Câu chốt của khung', y=880)
    js = consts(T_IN=T_IN) + r"""
function scene(t){
  textA('tag',t,0.7);
  // thẻ đã nằm sẵn khi cảnh trượt vào (không để khung trống giữa hai cảnh); câu chốt vào theo chữ
  pop('chot',t,T_IN+1.2);
}"""
    cam = [{'t': 0, 'x': 960, 'y': 540, 's': 1}]
    sfx = [(T_IN, 'vao_khung')]           # tên trong từ điển âm thanh (aichoceo/tieng.py); chữ và nhãn vào im lặng
    return dict(body=body, js=js, cam=cam, sfx=sfx, keys=[T_IN + 0.6, c.dur - 0.05])

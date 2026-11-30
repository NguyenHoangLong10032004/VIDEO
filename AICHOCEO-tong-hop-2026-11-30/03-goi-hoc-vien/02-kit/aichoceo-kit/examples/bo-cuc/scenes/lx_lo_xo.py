"""LX · Ba lò xo chuẩn (kit 0.6.0). Cùng một quãng 760 px, cùng lúc bắt đầu, ba lò xo khác nhau; vạch ở mép thẻ cho thấy độ vượt.

spring(u, 'nhe'|'gon'|'nay') trả 0 → 1 theo thời gian u (giây) từ lúc bắt đầu; springTo(t, lúc, từ, tới, kiểu) là dạng tiện.
  nhe  0,5 s · không vượt   chữ, nhãn, chuyển đổi lặng (mặc định cho phần lớn chuyển động)
  gon  0,42 s · vượt 4%     thẻ, chip, đổi bố cục (flipAt dùng gon)
  nay  0,55 s · vượt 10%    điểm nhấn: dấu tích, pop(), một lần mỗi khung
Lò xo là dao động tắt dần: không có thời lượng cố định như easing, nên đổi hướng giữa chừng vẫn mượt.
Cảnh thật lấy lúc bằng c.word('…'); ví dụ này không có giọng nên đặt lúc trực tiếp."""
from aichoceo.parts import *
from aichoceo import tokens as T

NAME = 'Ba lò xo chuẩn'
ROWS = [('nhe', 'nhẹ · 0,5 s · không vượt'), ('gon', 'gọn · 0,42 s · vượt 4%'), ('nay', 'nảy · 0,55 s · vượt 10%')]
X0, X1, Y0, DY = 760, 1520, 400, 180
DI, VE = 1.0, 3.2          # lúc đi và lúc về
CW = 180                   # rộng thẻ


def build(c):
    body = title(1, 'Ba lò xo chuẩn')
    body += P('khung', 960, Y0 + DY, card('', 1600, 3 * DY + 20), z=1)
    for i, (k, txt) in enumerate(ROWS):
        y = Y0 + DY * i
        body += P('nh%d' % i, 210, y - 22, label(txt), anchor='TL', z=4)
        body += P('ray%d' % i, (X0 + X1) // 2, y, '<div style="width: %dpx; height: 3px; background: %s"></div>' % (X1 - X0, T.LINE), z=2)
        # vạch ở đúng mép thẻ lúc đứng yên (đầu: mép trái, đích: mép phải), nằm trên thẻ: thẻ vượt qua vạch là thấy độ vượt
        for j, x in enumerate((X0 - CW // 2, X1 + CW // 2)):
            body += P('vach%d_%d' % (i, j), x, y, '<div style="width: 6px; height: 160px; border-radius: 3px; background: %s"></div>' % (T.LINE if j == 0 else T.ACCENT), z=6)
        body += P('k%d' % i, X0, y, card(label('Thẻ'), CW), z=5)
    js = consts(KINDS=[k for k, _ in ROWS], D=X1 - X0, DI=DI, VE=VE) + r"""
function scene(t){
  KINDS.forEach((k,i)=>{const x=D*(spring(t-DI,k)-spring(t-VE,k)); $('k'+i).style.transform=`translateX(${x}px)`;});
}"""
    return dict(body=body, js=js, cam=[{'t': 0, 'x': 960, 'y': 540, 's': 1}], sfx=[], keys=[0.6, 2.8, 5.2])

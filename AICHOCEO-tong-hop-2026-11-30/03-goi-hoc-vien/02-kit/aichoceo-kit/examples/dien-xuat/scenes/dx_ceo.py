"""DX · Ví dụ diễn xuất bằng rig lưới (kit 0.5.0). Cần portrait-ceo.svg trong assets/characters (lấy từ design system).

Rig lưới phủ cả chân dung, giống Puppet tool: đầu xoay quanh cổ, nét mặt trượt để giả quay đầu, mắt chớp, mày nhướng.
Luật 8: lúc đứng yên chỉ thở và chớp mắt thưa (tự có); mỗi cảnh tối đa một hai nhịp diễn mỗi người, mỗi nhịp gắn với một chữ.
Cảnh thật lấy lúc bằng c.word('…'); ví dụ này không có giọng nên đặt lúc trực tiếp, kèm tên nhịp ở dưới.

Kiểu nhịp: gat (đồng ý), gat2 (gật hai lần), lac (phủ định), nghieng (câu hỏi; dir, giu), nhin (nhìn sang; dir, giu),
ngac (nhận ra; giu), chop (chớp mắt), nguoi (nghiêng người; dir, giu)."""
from aichoceo.parts import *
from aichoceo import tokens as T

NAME = 'Ví dụ diễn xuất'
BEATS = [['gat', 1.2], ['lac', 2.7], ['nghieng', 4.2, {'giu': 1.0}], ['nhin', 6.2, {'dir': 1, 'giu': 0.9}], ['ngac', 8.2, {'giu': 0.7}]]
CAPS = [(0, 'Thở và chớp mắt'), (1.2, 'gat · đồng ý'), (2.7, 'lac · phủ định'), (4.2, 'nghieng · câu hỏi'), (6.2, 'nhin · nhìn sang'), (8.2, 'ngac · nhận ra')]


def build(c):
    body = P('ceo', 960 - 240, 170, ceo('c', 'ceo', w=480), anchor='TL', z=3)
    for i, (a, txt) in enumerate(CAPS):
        body += P('cap%d' % i, 960, 905, label(txt, 36), z=6)
    js = consts(BEATS=BEATS, CAPS=[a for a, _ in CAPS]) + r"""
function scene(t){
  act('c', t, BEATS);
  for(let i=0;i<CAPS.length;i++){const a=CAPS[i], b=i+1<CAPS.length?CAPS[i+1]:99; $('cap'+i).style.opacity=(t>=a&&t<b)?1:0;}
}"""
    return dict(body=body, js=js, cam=[{'t': 0, 'x': 960, 'y': 540, 's': 1}], sfx=[], keys=[0.6, 1.6, 3.0, 5.0, 7.0, 8.7, 10.9])

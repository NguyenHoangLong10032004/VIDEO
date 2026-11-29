"""TG · Tách và gộp mềm bằng shader (kit 0.7.0, AD chọn 04/11): chấm AI nảy ra ba bước, ba bước bay đi, gom lại sát nhau rồi nở thành
viên thuốc kết quả. goo_gl(u, w, h) là một lớp; mỗi khung shade(u, t, {u_b: [[x, y, r]…4], u_pill: [x, y, nửa đoạn, r], u_k: 44, u_mode}).
Các hình gộp mềm trong khoảng u_k px; u_mode 1 vẽ ruột trắng viền 3 px mực 14% quanh cả khối (luật 20). Nhịp mẫu ở _tg.js."""
import os
from aichoceo.parts import *
from aichoceo.shaders import goo_gl
NAME = 'Tách và gộp'
ROWS = [(200, 230, 0), (200, 590, 1)]


def build(c):
    body = tag('Tách và gộp · shader')
    for j, (x, y, mode) in enumerate(ROWS):
        body += P('gl%d' % j, x, y, goo_gl('gl%d' % j, 1520, 320, mode), anchor='TL', z=4)
        body += P('nh%d' % j, x + 160, y + 160 + 100, label('Tô kín' if mode == 0 else 'Viền 3 px'), z=6)
    js = open(os.path.join(os.path.dirname(__file__), '_tg.js'), encoding='utf-8').read() + r"""
function scene(t){const g=tgAt(t);for(let j=0;j<2;j++)shade('gl'+j,t,{u_b:g.b.slice(0,4),u_pill:g.pill,u_k:44,u_mode:j});}"""
    return dict(body=body, js=js, cam=[{'t': 0, 'x': 960, 'y': 540, 's': 1}], sfx=[], keys=[2.4, 5.4])

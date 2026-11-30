"""CA · Chấm AI bằng shader (kit 0.7.0, AD chọn 04/11). Ba cỡ của luật: 300, 160, 48 px.
dot(pid, x, y, r) như cũ; trong scene(t): breathe(pid, t, lúc phồng) và dotWork(pid, lúc nhận việc, lúc xong).
Từ lúc nhận việc hạt bay ra (trong chấm nhòe, ra ngoài thành màu đặc xanh chính); sau lúc xong không phát hạt mới, hạt đang bay chậm dần
rồi tan trong 0,7 giây. Không gọi dotWork thì chấm chỉ có vệt sáng trôi và thở."""
from aichoceo.parts import *
NAME = 'Chấm AI'
DOTS = [('d1', 640, 500, 150), ('d2', 1150, 500, 80), ('d3', 1440, 500, 24)]


def build(c):
    body = tag('Chấm AI · shader')
    for pid, x, y, r in DOTS:
        body += dot(pid, x, y, r, z=4) + P(pid + 'n', x, 500 + 150 + 80, label('%d px' % (2 * r)), z=6)
    js = r"""
function scene(t){ ['d1','d2','d3'].forEach(id=>{breathe(id,t,1.0);dotWork(id,1.0,4.0);}); }"""
    return dict(body=body, js=js, cam=[{'t': 0, 'x': 960, 'y': 540, 's': 1}], sfx=[], keys=[0.5, 2.5, 6.0])

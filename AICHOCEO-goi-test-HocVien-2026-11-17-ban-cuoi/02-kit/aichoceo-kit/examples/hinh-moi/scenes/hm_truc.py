"""TR · Trục "Từ hiểu đến hành động" (TrucNangLuc, AD duyệt 04/11) — cảnh mẫu của kit 0.7.1, bài 1.2.
Lời (viết lại): "Mười nhóm này đi theo một hướng. Từ những việc AI hiểu, đến những thứ AI tạo ra, rồi đến những việc AI tự làm."
Hình: mười nút năng lực trong ba cụm trên tấm bản đồ; trục dưới bản đồ, chấm dữ liệu chạy trước, nét theo sau; đoạn đang nói tới tô
màu nhấn, cụm của nó có vòng, hai cụm kia mờ lùi. Thành phần: nut, truc (JS trucAt). Tiếng: vao_khung (bản đồ), chuyen_chang (trục)."""
from aichoceo.parts import *
from aichoceo import tokens as T

NAME = 'Trục mười nhóm'
GROUPS = [
    (440, 'Hiểu', [('n1', 'visibility', 'Hiểu', 1), ('n2', 'search', 'Tìm kiếm', 2), ('n3', 'menu_book', 'Tài liệu', 3), ('n7', 'table_chart', 'Dữ liệu', 7)]),
    (960, 'Tạo ra', [('n4', 'image', 'Hình ảnh', 4), ('n5', 'videocam', 'Video', 5), ('n6', 'graphic_eq', 'Âm thanh', 6), ('n8', 'build', 'Xây dựng', 8)]),
    (1470, 'Tự làm', [('n9', 'extension', 'Kết nối', 9), ('n10', 'signpost', 'Hành động', 10)]),
]
SEGS = [(220, 680), (720, 1200), (1240, 1700)]
ROWS, DX = [350, 540], 92


def build(c):
    body = tag('Bài 1.2 · Mười nhóm năng lực')
    body += P('map', 960, 525, card('', 1640, 570, main=True, r=44, pad='0'), z=1)
    order = []
    for cx, lab, nodes in GROUPS:
        pos = ([(cx - DX, ROWS[0]), (cx + DX, ROWS[0]), (cx - DX, ROWS[1]), (cx + DX, ROWS[1])] if len(nodes) == 4
               else [(cx - DX, sum(ROWS) / 2), (cx + DX, sum(ROWS) / 2)])
        for (nid, icon, text, n), (x, y) in zip(nodes, pos):
            body += P(nid, x, y - 24, nut(nid, icon, text, n), z=4)
            order.append(nid)
    body += truc('tr', SEGS, 700, [g[1] for g in GROUPS])
    G = [[n[0] for n in g[2]] for g in GROUPS]
    L = dict(ORDER=order, G=G, T_MAP=0.4, T_N=0.75, T_AX=2.2, T_SEG=[3.4, 4.6, 5.8], T_END=7.2)
    js = consts(**L) + r"""
function scene(t){
  textA('tag',t,0.3);
  wipe('map',t,T_MAP,0.5,24);
  ORDER.forEach((id,i)=>pop(id,t,T_N+i*T_STAGGER));
  trucAt('tr',t,{chay:T_AX,doan:T_SEG,nhom:G,het:T_END});
}"""
    sfx = [(0.4, 'vao_khung'), (2.2, 'chuyen_chang')]
    return dict(body=body, js=js, cam=[{'t': 0, 'x': 960, 'y': 540, 's': 1}], sfx=sfx, keys=[2.0, 3.3, 4.0, 5.2, 6.4, 8.0])

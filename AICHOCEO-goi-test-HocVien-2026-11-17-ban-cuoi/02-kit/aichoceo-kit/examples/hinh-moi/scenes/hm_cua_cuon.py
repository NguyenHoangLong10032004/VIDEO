"""CC · Cổng cửa cuốn (CuaCuon, AD chọn 04/11) — cảnh mẫu của kit 0.7.1, bài 2.4 nhịp 5.
Phương án "Tăng ngân sách bán hàng" đi trên đường qua ba cửa: Giá trị và Giới hạn cuốn lên cho qua; Điều kiện đứng yên, chuyển
nét đứt, phương án dừng trước cửa và lắc nhẹ, pill "Thiếu dữ liệu". Câu chốt ở vùng chốt.
Tiếng (bản trộn đã duyệt): vao_khung, cua_cuon_mo, dau_tich −3 dB, cua_cuon_mo, cua_cuon_ket; tên mục, chữ, câu chốt im lặng."""
from aichoceo.parts import *
from aichoceo import tokens as T

NAME = 'Cửa cuốn'
ITEMS = [('Giá trị', 'Giữ đà tăng 12%', None), ('Giới hạn', 'Biên lợi nhuận<br>đang giảm', None), ('Điều kiện', 'Kiểm soát được<br>chiết khấu?', 'Thiếu dữ liệu')]
GX, GY, BX, OPT_X = [760, 1060, 1360], 470, 1650, 350
TOP = GY - 125
STOP = 77 + 42 + 10          # mép ngoài ray trái + bán kính đồng xu + khe


def build(c):
    body = tag('Bài 2.4 · Phán đoán')
    body += svg_layer(line_path('road', 'M%d %d H%d' % (OPT_X + 216, GY, BX - 66)), 'lines', 1)
    opt = ('<div style="display: flex; align-items: center; gap: 18px">%s<div style="font-size: 34px; font-weight: 700; line-height: 1.25; white-space: nowrap">'
           'Tăng ngân sách<br>bán hàng</div></div>') % ico('coin', 56, 'accent')
    body += P('opt', OPT_X, GY, card(opt, 420, main=True, r=34, pad='30px 32px'), z=4)
    bld = '<div style="display: flex; flex-direction: column; align-items: center; gap: 10px">%s<span style="font-size: 32px; font-weight: 600">Công ty</span></div>' % ico('building', 104, 'accent')
    body += P('bld', BX, GY + 20, '<div style="opacity: 0.45">%s</div>' % bld, z=3)
    tok = ('<div style="width: 84px; height: 84px; box-sizing: border-box; border: 6px solid %s; border-radius: 50%%; background: %s; display: flex; '
           'align-items: center; justify-content: center">%s</div>') % (T.ACCENT, T.CARD, ico('coin', 48, 'accent'))
    body += M('tok', tok, z=7)
    for i, (ten, chu, ly_do) in enumerate(ITEMS):
        body += P('g%d' % i, GX[i] - CC_W // 2, TOP, cua_cuon('g%d' % i, ket=bool(ly_do)), anchor='TL', z=3)
        body += P('gl%d' % i, GX[i], TOP - 48, cong_ten('gl%d' % i, ten, tich=(i == 0)), z=4)
        body += P('gx%d' % i, GX[i] - 140, TOP + CC_H + 16, cong_chu('gx%d' % i, chu, ly_do), anchor='TL', z=4)
    body += closing('Chưa chốt: thiếu dữ liệu chiết khấu')
    L = dict(GX=GX, GY=GY, STOP=STOP, START=OPT_X + 246, T_OPT=0.5, T_ITEMS=[2.0, 3.6, 5.2], T_END=6.7)
    js = consts(**L) + r"""
function scene(t){
  textA('tag',t,0.3);
  wipe('opt',t,T_OPT,0.45,24); draw('road',t,T_OPT+0.5,0.6);
  for(let i=0;i<3;i++){pop('g'+i,t,T_OPT+0.6+i*T_STAGGER); textA('gl'+i,t,T_OPT+0.7+i*T_STAGGER);}
  pop('bld',t,T_OPT+1.0);
  const F=i=>GX[i]-STOP;
  const keys=[[T_OPT+0.9,START],[T_ITEMS[0]-0.25,F(0)],[T_ITEMS[0]+0.45,F(0)],[T_ITEMS[1]-0.25,F(1)],[T_ITEMS[1]+0.45,F(1)],[T_ITEMS[2]-0.25,F(2)],[99,F(2)]];
  place('tok',path(keys,t,io)+lacDung(t,T_ITEMS[2]),GY,1,t>=T_OPT+0.9?1:0);
  for(let i=0;i<3;i++){congTen('gl'+i,t,T_ITEMS[i]); congChu('gx'+i,t,T_ITEMS[i]);}
  cuaCuonMo('g0',t,T_ITEMS[0]); cuaCuonMo('g1',t,T_ITEMS[1]); cuaCuonKet('g2',t,T_ITEMS[2]);
  pop('chot',t,T_END);
}"""
    sfx = [(0.5, 'vao_khung'), (2.05, 'cua_cuon_mo'), (2.33, 'dau_tich', -3), (3.65, 'cua_cuon_mo'), (5.55, 'cua_cuon_ket')]
    return dict(body=body, js=js, cam=[{'t': 0, 'x': 960, 'y': 540, 's': 1}], sfx=sfx, keys=[2.8, 4.4, 6.0, 8.6])

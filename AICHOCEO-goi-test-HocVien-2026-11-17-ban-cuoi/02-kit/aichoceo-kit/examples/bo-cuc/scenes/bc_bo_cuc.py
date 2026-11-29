"""BC · Chuyển bố cục bằng flipAt (kit 0.6.0, luật 13, 19, 21). Năm chip rải rác → hàng → lưới → cột → đống.

Đặt các khối bằng P(id, x, y, …) (anchor C) ở bố cục đầu, rồi mỗi lần đổi:
  flipAt(ids, t, lúc, bố_cục_sau, {tu: bố_cục_trước})       # lần đầu không cần tu (đi từ chỗ đặt)
bố cục: {kieu:'hang'|'cot'|'luoi'|'chong'|'tu_do', cx, cy, gap, cot, o_rong, o_cao, s, dx, dy, xoay, vi_tri}
Mặc định: lò xo gon, lệch nhau t-stagger, đi vòng cung cong lên (6% quãng), lấy đà 10 px trong 3 khung khi quãng dài hơn 200 px.
Thứ tự ids là thứ tự trong bố cục sau: xếp lại = đổi thứ tự ids.
Đống thẻ là che cố ý: gắn cùng một giá trị data-che cho mọi khối trong đống, từ lúc bắt đầu gom, để bộ kiểm không báo chữ bị che."""
from aichoceo.parts import *
from aichoceo import tokens as T

NAME = 'Chuyển bố cục'
CHIPS = [('inventory_2', 'Kho'), ('schedule', 'Xếp ca'), ('calendar_month', 'Lịch họp'), ('mail', 'Thư'), ('table_chart', 'Báo cáo')]
RAI = [(430, 340), (1480, 320), (800, 760), (1290, 700), (330, 830)]
HANG = {'kieu': 'hang', 'cy': 560, 'gap': 40}
LUOI = {'kieu': 'luoi', 'cot': 3, 'cy': 560, 'gap': 48}
COT = {'kieu': 'cot', 'cy': 570, 'gap': 32}
DONG = {'kieu': 'chong', 'cy': 580, 'dx': 22, 'dy': -18}
LUC = [1.0, 2.8, 4.6, 6.4]


def build(c):
    body = title(2, 'Đổi bố cục bằng một hàm')
    for i, ((ic, txt), (x, y)) in enumerate(zip(CHIPS, RAI)):
        o = ('<div style="display: flex; box-sizing: border-box; border: 3px solid %s; border-radius: 24px; background: %s; padding: 14px 30px 14px 18px; '
             'white-space: nowrap">%s</div>') % (T.LINE, T.CARD, chip(ic, txt))
        body += P('ch%d' % i, x, y, o, z=5 + i)
    js = consts(IDS=['ch%d' % i for i in range(len(CHIPS))], HANG=HANG, LUOI=LUOI, COT=COT, DONG=DONG, LUC=LUC) + r"""
function scene(t){
  flipAt(IDS,t,LUC[0],HANG);
  flipAt(IDS,t,LUC[1],LUOI,{tu:HANG});
  flipAt(IDS,t,LUC[2],COT,{tu:LUOI});
  flipAt(IDS,t,LUC[3],DONG,{tu:COT});
  IDS.forEach(id=>{const P=$(id).closest('.P');if(t>=LUC[3])P.dataset.che='dong';else delete P.dataset.che;});
}"""
    return dict(body=body, js=js, cam=[{'t': 0, 'x': 960, 'y': 540, 's': 1}], sfx=[], keys=[0.7, 2.5, 4.3, 6.1, 8.6])

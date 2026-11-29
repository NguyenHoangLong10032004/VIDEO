"""MC · Giả định, Lỗi có thể có, CEO kiểm chứng (GiaDinh, DanhDauLoi, KiemChung, AD duyệt 04/11) — cảnh mẫu của kit 0.7.1, bài 2.4 nhịp 4.
Mạch: dữ liệu bán hàng (mô phỏng) → AI đọc nửa giây → kết quả ba dòng; dòng 3 là giả định (ô nét đứt, nhãn "Giả định"); dòng 2 có thể
sai (vòng mực đậm, icon warning bộ xanh vì lỗi nằm trong sản phẩm của AI, dòng lý do). CEO bước vào, kết quả đứng yên; CEO đọc chậm,
gật, dấu tích đóng lên góc thẻ, rồi dây mới vẽ sang Phán đoán.
Tiếng (bản trộn đã duyệt): ai_lam_viec, ai_xong, loi, dau_tich, chuyen_chang; giả định, chữ, lúc CEO bước vào im lặng."""
from aichoceo.parts import *
from aichoceo import tokens as T

NAME = 'Minh chứng'
IN_X, IN_Y, IN_W, IN_H = 340, 490, 400, 330
AI_X, AI_Y = 640, 490
OC_L, OC_T, OC_W = 740, 262, 640
W2_Y = 330
CEO_L, CEO_T, WALK = 1430, 490, 520


def band(pid, h):
    return ('<div id="%s" style="position: absolute; left: 0; right: 0; height: %dpx; top: -%dpx; opacity: 0; background: linear-gradient(%s, %s, %s)"></div>'
            % (pid, h, h, T.rgba(T.PRIMARY, 0), T.rgba(T.PRIMARY, 0.22), T.rgba(T.PRIMARY, 0)))


def build(c):
    head = ('<div style="display: flex; align-items: center; gap: 18px; margin-bottom: 28px">%s<div style="line-height: 1.2">'
            '<div style="font-size: 32px; font-weight: 600">Bán hàng quý III</div><div style="font-size: 32px; font-weight: 500; color: %s">12.480 dòng</div></div></div>'
            ) % (ico('table_chart', 52, 'accent'), T.INK70)
    inc = ('<div style="position: relative; width: %dpx; height: %dpx; box-sizing: border-box; border: 3px solid %s; border-radius: 30px; background: %s; '
           'overflow: hidden; padding: 30px 32px">%s%s%s</div>') % (IN_W, IN_H, T.LINE, T.CARD, head, bars((92, 80, 86, 64), 16, 22), band('inb_band', IN_H // 3))
    rows = ('<div style="display: flex; flex-direction: column; gap: 30px"><div id="oc_r0" style="font-size: 32px; font-weight: 600; opacity: 0">Doanh thu +12%% nhờ khách mới</div>'
            '%s%s</div>') % (danh_dau_loi('loi1', '14%', 'Có thể sai: 340 dòng bị trùng', nhan='Chiết khấu trung bình'), gia_dinh('gd', 'Giá vốn quý IV giữ nguyên'))
    oc_in = ('<div style="display: flex; align-items: center; gap: 18px; margin-bottom: 30px">%s<span style="font-size: 36px; font-weight: 700">Phân tích của AI</span></div>%s'
             ) % (ico('description', 52, 'blue'), rows)
    oc = ('<div style="position: relative; width: %dpx; box-sizing: border-box; border: 3px solid %s; border-radius: 34px; background: %s; overflow: hidden; '
          'padding: 34px 40px 52px">%s%s</div>') % (OC_W, T.LINE, T.CARD, oc_in, band('oc_band', 150))
    arrow = ('<path id="arr" d="M1746 %d L1764 %d L1746 %d" pathLength="1" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" '
             'style="stroke-dasharray: 1 2; stroke-dashoffset: 1"></path>') % (W2_Y - 14, W2_Y, W2_Y + 14, T.INK45)
    paths = {'w0': 'M%d %d H%d' % (IN_X + IN_W // 2 + 6, AI_Y, AI_X - 42), 'w1': 'M%d %d H%d' % (AI_X + 42, AI_Y, OC_L - 4),
             'w2': 'M%d %d H%d' % (OC_L + OC_W + 4, W2_Y, 1764)}
    body = tag('Bài 2.4 · Minh chứng')
    body += svg_layer(''.join(line_path(k, d) for k, d in paths.items()) + arrow, 'lines', 2)
    body += P('inc', IN_X, IN_Y, inc, z=4)
    body += P('mp', IN_X, IN_Y + IN_H // 2 + 44, pill('Dữ liệu mô phỏng', 32, T.LINE, T.CARD, T.INK70), z=5)
    body += dot('ai', AI_X, AI_Y, 40, z=5)
    body += P('oc', OC_L, OC_T, oc, anchor='TL', z=4)
    body += P('stamp', OC_L + OC_W - 10, OC_T + 8, dau_dong('sttk'), z=6)
    body += P('nx', 1688, W2_Y - 50, '<span style="font-size: 32px; font-weight: 600; color: %s">Phán đoán</span>' % T.INK70, z=5)
    body += P('ceo', CEO_L, CEO_T, '<div id="ceow">%s</div>' % ceo('c', 'ceo', 300), anchor='TL', z=3)
    for k in range(3):
        body += comet('cm%d' % k)
    L = dict(T_IN=0.5, T_MP=0.95, T_C0=1.4, T_AI=1.7, T_READ=1.8, T_AIDONE=3.2, T_C1=3.2, T_OC=3.4, T_ROWS=[3.75, 3.9, 4.05],
             T_GD=4.7, T_ERR=6.0, T_WALK=7.6, T_LOOK=8.6, T_NOD=10.5, WALK=WALK)
    js = consts(**L) + r"""
function scene(t){
  textA('tag',t,0.3);
  wipe('inc',t,T_IN); pop('mp',t,T_MP);
  run('cm0','w0',t,T_C0,0.3);
  pop('ai',t,T_IN+0.25); breathe('ai',t,T_AI); dotWork('ai',T_AI,T_AIDONE);
  readBand('inb_band',t,T_READ,0.5);
  run('cm1','w1',t,T_C1,0.25);
  wipe('oc',t,T_OC,0.42,20);
  ['oc_r0','loi1','gd'].forEach((id,i)=>vin(id,t,T_ROWS[i],T_ENTER,14));
  giaDinh('gd',t,T_GD);
  danhDauLoi('loi1',t,T_ERR);
  const [dx,dy]=walk(t,T_WALK,0.8,WALK); $('ceow').style.transform=`translate(${dx}px,${dy}px)`;
  kiemChung(t,{nguoi:'c',nhin:T_LOOK,gat:T_NOD,doc:1.6,dai:'oc_band',dau:'sttk',cham:'cm2',day:'w2',chop:T_WALK+1});
  draw('arr',t,T_NOD+1.25,0.2); textA('nx',t,T_NOD+1.25);
}"""
    sfx = [(1.7, 'ai_lam_viec'), (3.3, 'ai_xong'), (6.02, 'loi'), (10.76, 'dau_tich'), (11.3, 'chuyen_chang')]
    return dict(body=body, js=js, cam=[{'t': 0, 'x': 960, 'y': 540, 's': 1}], sfx=sfx, keys=[4.4, 5.6, 7.2, 9.6, 11.0, 13.1])

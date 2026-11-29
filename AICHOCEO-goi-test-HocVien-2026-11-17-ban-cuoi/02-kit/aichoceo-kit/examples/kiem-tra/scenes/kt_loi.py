"""KT · Cảnh thử bộ tự kiểm (0.2.0). Mỗi mốc một lỗi cố ý, rút từ lỗi đã gặp khi dựng concept 5, 7, 9 (03/11/2026).
Chạy: python3 -m aichoceo.film film.json check  → phải ra đúng các mã ở cột phải (mốc 6 không có lỗi mới).

1 chip “Nhập hàng · chờ” chồng lên hàng ô ngày (C5 ví dụ, bản đầu)      → CHU_BI_CHE, KHOI_BI_CHE, CHU_DE_CHU
2 câu chốt đè mặt người (C5 ví dụ hệ hình C)                               → MAT_BI_CHE
3 đầu người bị mép trái cắt, camera đứng yên (C7 hệ hình B, bản đầu)        → NGUOI_BI_CAT
4 cụm chính dồn về góc trên trái                                           → LECH_TAM
5 ảnh sai đường dẫn                                                        → ANH_HONG
6 đống thẻ cố ý xếp chồng (data-che), mặt bàn che nửa dưới người, thẻ bay ngang qua chữ → chỉ Gợi ý (CHU_DE_CHU)
7 câu chốt cỡ cũ 52 px, nhãn 30 px (0.3.0, luật xem trên điện thoại)                → CHU_CHINH_NHO, CHU_NHO
  chip rộng cố định 300 px, chữ dài hơn chip (0.7.2, AD 9/11 "text out ra khỏi box")   → CHU_TRAN_THE
8 icon 40 px cạnh nhãn, dấu hỏi 60 px cạnh câu cần nhớ, thẻ Ghi nhớ (ghim 28 px là ký hiệu),
  icon đang phóng to vào khung (0.4.0, cỡ icon hai tầng)                           → ICON_NHO, ICON_CHINH_NHO, Gợi ý ICON_NHO (đang phóng to)
9 giữa mốc 8 và 9 (0.6.0, quét chuyển động): chữ trượt ra mép phải 0,45 giây, thẻ dừng che chữ 0,45 giây,
  rồi cả hai về chỗ đúng trước mốc 9; một thẻ lướt rất nhanh qua dòng chữ khác                → QUET_CHU_CAT, QUET_CHE (thẻ lướt không báo)
Tiếng (0.7.1): 'pop' ở 1,0 s, hai tiếng ở 2,0 và 2,1 s, tên lạ ở 3,0 s → TIENG_CU, TIENG_SAT, TIENG_DAY (Gợi ý), TIENG_LA (Chặn; chỉ để thử check, film sẽ báo lỗi tên).
Ngoài ra luôn có CUM_NHO (Gợi ý) ở mốc 1–5 và 7, LECH_TAM ở mốc 3 và 8 (mốc 7 hết lệch tâm từ 0.7.2 vì có thêm chip) và CHUA_DUNG vì cảnh thử đổi nhóm theo mốc: các mã này không phải lỗi của bộ kiểm."""
from aichoceo.parts import *
from aichoceo import tokens as T

NAME = 'Thử bộ tự kiểm'
# người giả: hình đầu và vai đơn giản, đủ để bộ kiểm nhận ra (data-nguoi)
NGUOI = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='450' viewBox='0 0 300 450'>"
         "<rect x='40' y='250' width='220' height='200' rx='90' fill='%23545863'/><circle cx='150' cy='150' r='95' fill='%23E29E76'/>"
         "<path d='M55 130 Q150 20 245 130 Q240 60 150 50 Q60 60 55 130Z' fill='%23090D19'/><circle cx='118' cy='160' r='9' fill='%23090D19'/>"
         "<circle cx='182' cy='160' r='9' fill='%23090D19'/><path d='M120 200 Q150 225 180 200Z' fill='%23D03A5E'/></svg>")


def days(n=7):
    return ''.join('<div style="width: 60px; height: 110px; box-sizing: border-box; border: 3px solid %s; border-radius: 12px; background: %s; display: flex; '
                   'justify-content: center; padding-top: 8px; font-size: 32px; font-weight: 700">%d</div>' % (T.LINE, T.CARD, k + 1) for k in range(n))


def person(x, y, name, extra=''):
    return ('<div style="position: absolute; left: %dpx; top: %dpx"><img data-nguoi="%s" src="%s" alt="" style="display: block; width: 300px; height: 450px">%s</div>'
            % (x, y, name, NGUOI, extra))


def build(c):
    g = {}
    g[1] = ('<div style="position: absolute; left: 560px; top: 330px; width: 800px; box-sizing: border-box; border: 3px solid %s; border-radius: 36px; background: %s; padding: 32px">'
            '<span style="font-size: 32px; font-weight: 600">Báo cáo doanh thu · đầu tháng</span><div style="display: flex; gap: 10px; margin-top: 18px">%s</div>'
            '<div style="position: relative; height: 40px; margin-top: -70px; display: flex; gap: 16px; padding-left: 20px">%s%s</div></div>') % (
        T.LINE, T.CARD, days(), chip('inventory_2', 'Nhập hàng · chờ'), chip('schedule', 'Xếp ca · chờ'))
    g[2] = person(810, 200, 'Anh Quân') + (
        '<div style="position: absolute; left: 600px; top: 300px; box-sizing: border-box; border: 6px solid %s; border-radius: 40px; background: %s; padding: 18px 48px; '
        'font-size: 52px; font-weight: 600; white-space: nowrap">Vấn đề cụ thể, có con số</div>' % (T.ACCENT, T.CARD))
    g[3] = person(-120, 300, 'Trưởng phòng')
    g[4] = ''.join('<div style="position: absolute; left: %dpx; top: %dpx">%s</div>' % (160 + 260 * (k % 2), 230 + 150 * (k // 2),
                   card(label('Việc %d' % (k + 1)), 230, 120)) for k in range(4))
    g[5] = ('<div style="position: absolute; left: 760px; top: 300px; width: 400px; height: 300px; box-sizing: border-box; border: 3px solid %s; border-radius: 24px; overflow: hidden">'
            '<img src="file:///khong/co/anh-nay.png" alt="" style="display: block; width: 100%%; height: 100%%"></div>') % T.LINE
    pile = ''.join('<div style="position: absolute; left: %dpx; top: %dpx; transform: rotate(%ddeg)">%s</div>' % (220 + 40 * k, 320 + 30 * k, (-6, 4, -2, 7)[k],
                   card(label('Công cụ %d' % (k + 1)), 300, 120)) for k in range(4))
    rest = ('<div data-che="1" style="position: absolute; left: 960px; top: 540px; width: 520px; height: 200px; border-radius: 24px; background: %s"></div>'
            '<div style="position: absolute; left: 1080px; top: 580px; box-sizing: border-box; border: 3px solid %s; border-radius: 14px; background: %s; padding: 4px 18px; '
            'font-size: 32px; font-weight: 600">Anh Quân · Chuỗi 12 cửa hàng</div>'
            '<div id="bay" style="position: absolute; left: 560px; top: 760px">%s</div>'
            '<div style="position: absolute; left: 560px; top: 800px; font-size: 34px; font-weight: 600">Dòng chữ có thẻ bay ngang qua</div>') % (
        T.PRIMARY_TINT, T.LINE, T.CARD, card(label('Thẻ đang bay'), 260, 100))
    g[6] = '<div data-che="1" style="position: absolute; left: 0; top: 0">%s</div>' % pile + person(1060, 240, 'Anh Quân') + rest
    g[7] = ('<div style="position: absolute; left: 700px; top: 420px; width: 300px; box-sizing: border-box; border: 3px solid %s; border-radius: 999px; '
            'background: %s; padding: 10px 24px; font-size: 34px; font-weight: 600; white-space: nowrap">Báo cáo doanh số tuần</div>') % (T.LINE, T.CARD)
    g[8] = ('<div style="position: absolute; left: 300px; top: 300px; display: flex; align-items: center; gap: 16px">%s%s</div>'
            '<div style="position: absolute; left: 300px; top: 480px">%s</div>'
            '<div style="position: absolute; left: 1100px; top: 300px">%s</div>'
            '<div id="lon" style="position: absolute; left: 1100px; top: 640px; transform-origin: 0 0">%s</div>') % (
        ico('inventory_2', 40, 'accent'), label('Nhập hàng'),
        '<div data-icon-chinh="1" style="display: flex; align-items: center; gap: 24px">%s%s</div>' % (ico('help', 60, 'accent'), chu_lon('Việc nào giao cho AI?', 56)),
        memo_card('m8', chu_lon('Câu cần nhớ', 56), width=560),
        ico('search', 48))
    g[9] = ('<div id="k9a" style="position: absolute; left: 1360px; top: 260px; font-size: 34px; font-weight: 600; white-space: nowrap">Chữ trượt qua mép phải</div>'
            '<div style="position: absolute; left: 300px; top: 420px; font-size: 34px; font-weight: 600; white-space: nowrap">Dòng chữ có thẻ lướt rất nhanh</div>'
            '<div style="position: absolute; left: 300px; top: 620px; font-size: 34px; font-weight: 600; white-space: nowrap">Dòng chữ bị thẻ che giữa hai mốc</div>'
            '<div id="k9c" style="position: absolute; left: -300px; top: 400px">%s</div>'
            '<div id="k9b" style="position: absolute; left: 380px; top: 590px">%s</div>') % (card(label('Thẻ lướt'), 260, 100), card(label('Thẻ dừng'), 300, 110))
    body = ''.join(P('g%d' % k, 0, 0, '<div style="position: relative; width: 1920px; height: 1080px">%s</div>' % v, anchor='TL', z=k, efskip=True)
                   for k, v in g.items())
    body += P('g7c', 960, 600, '<div>%s</div>' % label('Nhãn 30 px', 30), z=7) + closing('Câu chốt cỡ cũ', pid='g7chot', size=52)
    js = r"""
function scene(t){for(let k=1;k<=6;k++){const e=$('g'+k); if(e) e.style.opacity=(t>=k-0.5&&t<k+0.5)?1:0;}
  for(const id of ['g7','g7c','g7chot']){const e=$(id); if(e) e.style.opacity=(t>=6.5&&t<7.5)?1:0;}
  $('g8').style.opacity=t>=7.5&&t<8.5?1:0; $('g9').style.opacity=t>=8.5?1:0;
  const sai=t>=8.5&&t<8.95; $('k9a').style.transform=`translateX(${sai?330:0}px)`; $('k9b').style.transform=`translateY(${sai?0:260}px)`;
  $('k9c').style.transform=`translateX(${Math.min(1450,Math.max(0,t-8.5)*3000)}px)`; $('m8_tab').style.transform='none'; $('lon').style.transform=`scale(${Math.min(1,0.5+Math.max(0,t-7.6)*0.8)})`;
  const b=$('bay'); if(b) b.style.transform=`translateX(${(t-6)*900}px)`;}"""
    return dict(body=body, js=js, cam=[{'t': 0, 'x': 960, 'y': 540, 's': 1}], sfx=[(1.0, 'pop'), (2.0, 'vao_khung'), (2.1, 'dau_tich'), (3.0, 'ting')], keys=[1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0])

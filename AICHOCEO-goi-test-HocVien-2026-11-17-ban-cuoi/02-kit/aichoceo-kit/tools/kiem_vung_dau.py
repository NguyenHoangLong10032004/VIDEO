"""Thử bộ kiểm VUNG_DAU_DE (đề xuất cho kit 0.7.3): thứ của thế giới nằm dưới vùng đầu.

Luật bố cục 3: vùng đầu (nhãn cảnh, tiêu đề nhóm, thẻ Câu hỏi thu gọn) đứng yên trên màn hình; thế giới không được trượt xuống
dưới nó. Kit 0.7.2 chỉ bắt chữ bị đè, nên đường kẻ, viền, thẻ đi qua khe giữa các chữ của vùng đầu lọt qua.

Cách đo (theo điểm ảnh, bắt được cả đường kẻ):
  mỗi 3 khung: lấy hộp của từng khối vùng đầu đang hiện (độ mờ ≥ 0,3, không đang phóng to hay bay: scale = 1), nới 10 px;
  ẩn vùng đầu, chụp khung; trong hộp nào có ≥ 30 điểm ảnh khác màu nền thì khung đó "đè".
Báo theo đoạn liền: từ 0,25 giây là Nên sửa; đoạn có lúc camera đứng yên ghi "camera đứng" (lỗi thấy rõ nhất).

    PYTHONPATH=$K python3 $K/tools/kiem_vung_dau.py <thư mục bài>/film.json [C24 …]

Bản thử 17/11/2026 (chưa vào check.py). Ảnh mỗi đoạn bị đè ở <thư mục bài>/out/check/vung-dau/. Cú zoom-through có chủ ý vẫn bị báo:
xem ảnh rồi bỏ qua.
"""
import io, json, os, sys
import numpy as np
from PIL import Image
from aichoceo.film import Film
from aichoceo import render as R, tokens as T, FPS

STEP, PAD, DIFF, MINPX, MIN_RUN = 3, 10, 18, 30, 0.25

BOXES_JS = r"""(()=>{const hud=document.getElementById('hud');if(!hud)return [];const out=[];
for(const P of hud.children){const A=P.querySelector('.A')||P;let op=1,e=A,vis=true;
  while(e&&e!==hud){const cs=getComputedStyle(e);op*=parseFloat(cs.opacity);if(cs.visibility==='hidden'||cs.display==='none')vis=false;e=e.parentElement;}
  if(!vis||op<0.3)continue;
  const m=new DOMMatrixReadOnly(getComputedStyle(A).transform==='none'?undefined:getComputedStyle(A).transform);
  if(Math.abs(Math.hypot(m.a,m.b)-1)>0.01)continue;          // đang phóng to, thu nhỏ hay bay: không tính
  let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  const eff=c=>{let o=1;while(c&&c!==A){const cs=getComputedStyle(c);o*=parseFloat(cs.opacity);if(cs.visibility==='hidden')return 0;c=c.parentElement;}return o;};
  A.querySelectorAll('*').forEach(c=>{const r=c.getBoundingClientRect();if(r.width*r.height>0&&eff(c)>0.3){x0=Math.min(x0,r.left);y0=Math.min(y0,r.top);x1=Math.max(x1,r.right);y1=Math.max(y1,r.bottom);}});
  if(x1>x0)out.push([A.id,x0,y0,x1,y1]);}
const c0=camAt(Math.max(0,window.T_NOW-1/24)),c1=camAt(window.T_NOW);
return [out, Math.abs(c0.x-c1.x)+Math.abs(c0.y-c1.y)+1000*Math.abs(c0.s-c1.s)<0.5];})()"""


def ground():
    h = T.GROUND.lstrip('#')
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.int16)


def main(argv):
    f = Film(argv[0])
    ids = argv[1:]
    G = ground()
    out_dir = os.path.join(f.out, 'check', 'vung-dau')
    os.makedirs(out_dir, exist_ok=True)
    report, total = [], 0
    for r in f.rows:
        if ids and r['id'] not in ids:
            continue
        html, b, c = f.build(r, film_mode=False)
        s = R.Shooter(f.html_path(r, html, 'vungdau'))
        hits = []
        try:
            for k in range(0, r['n'], STEP):
                t = k / FPS
                s.set(t)
                boxes, still = s.eval(BOXES_JS)
                if not boxes:
                    continue
                s.eval("document.getElementById('hud').style.visibility='hidden'")
                img = np.asarray(Image.open(io.BytesIO(s.pg.screenshot(type='png'))).convert('RGB'), np.int16)
                s.eval("document.getElementById('hud').style.visibility='visible'")
                bad = []
                for pid, x0, y0, x1, y1 in boxes:
                    X0, Y0 = max(0, int(x0) - PAD), max(0, int(y0) - PAD)
                    X1, Y1 = min(img.shape[1], int(x1) + PAD), min(img.shape[0], int(y1) + PAD)
                    if X1 <= X0 or Y1 <= Y0:
                        continue
                    n = int((np.abs(img[Y0:Y1, X0:X1] - G).max(axis=2) > DIFF).sum())
                    if n >= MINPX:
                        bad.append((pid, n, (X0, Y0, X1, Y1)))
                if bad:
                    hits.append((t, still, bad))
                    if len([h for h in hits]) == 1 or hits[-1][0] - hits[-2][0] > STEP / FPS + 1e-6:
                        s.set(t)
                        full = Image.open(io.BytesIO(s.pg.screenshot(type='png'))).convert('RGB')
                        X0, Y0, X1, Y1 = bad[0][2]
                        full.crop((max(0, X0 - 40), max(0, Y0 - 40), min(1920, X1 + 40), min(1080, Y1 + 120))).save(
                            os.path.join(out_dir, '%s_%05.2f.png' % (r['id'], t)))
        finally:
            s.close()
        # gom thành đoạn liền
        runs = []
        for t, still, bad in hits:
            if runs and t - runs[-1]['b'] <= STEP / FPS + 1e-6:
                runs[-1]['b'] = t
                runs[-1]['still'] |= still
                runs[-1]['ids'] |= {p for p, _, _ in bad}
            else:
                runs.append({'a': t, 'b': t, 'still': still, 'ids': {p for p, _, _ in bad}})
        for u in runs:
            d = u['b'] - u['a'] + STEP / FPS
            if d < MIN_RUN:
                continue
            total += 1
            report.append('%s  %5.2f–%5.2f s (%.2f s)  dưới %s%s' % (r['id'], u['a'], u['b'] + STEP / FPS, d, ', '.join(sorted(u['ids'])),
                                                                    '  · camera đứng' if u['still'] else '  · lúc camera đi'))
    print('VUNG_DAU_DE: %d đoạn' % total)
    for line in report:
        print('  [Nên sửa] ' + line)
    print('Ảnh: %s' % out_dir)


if __name__ == '__main__':
    main(sys.argv[1:])

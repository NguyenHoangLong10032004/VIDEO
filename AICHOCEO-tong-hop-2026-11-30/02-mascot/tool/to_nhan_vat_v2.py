"""Character sheet v2 (AD duyệt 30/11/2026): sheet v1 + turnaround T1 + biểu cảm T2 + 15 dáng đã chốt.
python3 to_nhan_vat_v2.py <thư mục mascot> <font.ttf> <out.html>"""
import sys, os, io, base64
from PIL import Image

D, font, out = sys.argv[1:4]
W = 2400


def b64(im, fmt='PNG', q=88):
    buf = io.BytesIO()
    if fmt == 'JPEG':
        im.convert('RGB').save(buf, 'JPEG', quality=q)
    else:
        im.save(buf, 'PNG', optimize=True)
    return 'data:image/%s;base64,%s' % (fmt.lower(), base64.b64encode(buf.getvalue()).decode())


def crop_rows(path, y0, y1):
    im = Image.open(path).convert('RGB')
    im = im.crop((0, y0, im.width, y1))
    return im.resize((W - 160, round((W - 160) * im.height / im.width)), Image.LANCZOS)


v1 = Image.open(os.path.join(D, 'mascot-character-sheet.png'))
t1 = crop_rows(os.path.join(D, 'nhan/T1.png'), 110, 1360)
t2 = crop_rows(os.path.join(D, 'nhan/T2.png'), 330, 1010)
names = ['chi-phai', 'chi-trai', 'moi-xem', 'hoi', 'suy-ngam', 'khoan-da', 'y-tuong', 'dua-checklist',
         'tich-checklist', 'giao-nhiem-vu', 'an-mung', 'dong-y', 'lo-ngai', 'bay-len', 'lang-nghe']
en = ['point right', 'point left', 'present', 'ask', 'ponder', 'hold on', 'idea', 'hand checklist',
      'tick checklist', 'assign task', 'celebrate', 'agree', 'concern', 'fly in', 'listen']
cells = ''
for i, (n, e) in enumerate(zip(names, en)):
    nn = '%02d' % (i + 2)
    im = Image.open(os.path.join(D, 'tach/mascot-pose-%s.png' % nn)).convert('RGBA')
    im = im.crop((90, 90, 1958, 1958)).resize((420, 420), Image.LANCZOS)
    cells += ('<div class="c"><img src="%s"><div class="n">P%s · %s</div><div class="e">%s</div></div>'
              % (b64(im), nn, e.upper(), 'mascot-pose-%s-%s.png' % (nn, n)))

lab1 = ''.join('<span>%s</span>' % s for s in ['FRONT', 'THREE-QUARTER', 'SIDE', 'BACK'])
lab2 = ''.join('<span>%s</span>' % s for s in ['NORMAL · BULB ON', 'HAPPY · BULB ON', 'SURPRISED · BULB BRIGHT',
                                                 'THINKING · BULB OFF', 'WORRIED · BULB OFF'])
fb = base64.b64encode(open(font, 'rb').read()).decode()
html = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:W;src:url(data:font/ttf;base64,%s)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:%dpx;background:#fff;font-family:W;color:#1C2740}
.h{padding:56px 80px 24px;display:flex;justify-content:space-between;align-items:flex-end}
.h b{font-size:56px;font-weight:700}.h i{font-style:normal;font-size:30px;color:#6A7793;font-weight:500}
.s{padding:40px 80px 8px;font-size:34px;font-weight:700;color:#1871FE;letter-spacing:.04em;border-top:3px solid #EEF2FA}
.s small{font-size:26px;color:#6A7793;font-weight:500;letter-spacing:0;margin-left:18px}
.im{display:block;margin:0 80px}
.lab{display:flex;margin:0 80px 28px}.lab span{flex:1;text-align:center;font-size:28px;font-weight:600;color:#1B3C8D}
.g{display:grid;grid-template-columns:repeat(5,1fr);gap:16px 0;padding:16px 80px 64px}
.c{text-align:center}.c img{width:420px;height:420px;display:block;margin:0 auto}
.n{font-size:28px;font-weight:700;margin-top:4px}.e{font-size:22px;color:#6A7793;font-weight:500;margin-top:4px}
.f{padding:28px 80px 56px;font-size:26px;color:#6A7793;border-top:3px solid #EEF2FA;line-height:1.5}
</style></head><body>
<div class="h"><b>AI cho CEO · Mascot · Character sheet v2</b><i>Approved by AD · 30 Nov 2026</i></div>
<img class="im" src="%s" style="width:%dpx;margin:0">
<div class="s">TURNAROUND<small>front · three-quarter · side · back · same scale, never mirrored</small></div>
<img class="im" src="%s"><div class="lab">%s</div>
<div class="s">EXPRESSIONS<small>only the eyes and the bulb change · no mouth, nose or eyebrows</small></div>
<img class="im" src="%s"><div class="lab">%s</div>
<div class="s">15 ESSENTIAL POSES<small>all normalized: 2048 px square canvas, bulb diameter 212 px</small></div>
<div class="g">%s</div>
<div class="f">Canon: mascot-master.png (hero-t). Blue #1871FE · white #EEF2FA · bulb yellow #F8B42F · rays #FDAF07 · eyes navy #1B3C8D.
Proportions bulb 18%% / head 45%% / body 37%%, head 1.5 × body width. Four rays when the bulb is on. Never flip horizontally: the S on the chest must read correctly.</div>
</body></html>""" % (fb, W, b64(v1, 'JPEG', 90), W, b64(t1, 'JPEG', 90), lab1, b64(t2, 'JPEG', 90), lab2, cells)
open(out, 'w', encoding='utf-8').write(html)
print(out)

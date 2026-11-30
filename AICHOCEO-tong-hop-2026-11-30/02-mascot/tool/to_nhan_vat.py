"""Character sheet v1 của mascot AI cho CEO (nhãn tiếng Anh vì sheet là Image 2 đưa cho AI).
python3 to_nhan_vat.py <mascot-master.png> <font.ttf> <out.html>"""
import sys, math, base64

master, font, out = sys.argv[1:4]
K = 0.80                     # tỉ lệ ảnh gốc 1254 px -> trên sheet
MX, MY = 70, 150             # góc trái trên của ảnh gốc trên sheet
BLUE, BLUE_D, WHITE, WHITE_S, YEL, NAVY = '#1871FE', '#0A57DB', '#EEF2FA', '#C0D1F1', '#F8B42F', '#1B3C8D'
INK = '#1C2740'; MUTE = '#6A7793'


def P(x, y):
    return MX + x * K, MY + y * K


def face(kind, bulb='on'):
    s = '<svg width="150" height="200" viewBox="-75 -125 150 200">'
    # bóng đèn
    if bulb == 'bright':
        s += '<circle cx="0" cy="-90" r="34" fill="#FFE48A" opacity=".45"/>'
    if bulb != 'off':
        L0, L1 = (26, 38) if bulb == 'on' else (26, 46)
        for a in (-150, -120, -60, -30):
            r = math.radians(a)
            s += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#FDAF07" stroke-width="6" stroke-linecap="round"/>' % (
                L0 * math.cos(r), -90 + L0 * math.sin(r), L1 * math.cos(r), -90 + L1 * math.sin(r))
    bf = {'off': '#FBE7B0', 'on': YEL, 'bright': '#FFD23F'}[bulb]
    s += '<rect x="-4" y="-80" width="8" height="22" rx="4" fill="%s"/>' % BLUE_D
    s += '<circle cx="0" cy="-90" r="18" fill="%s"/>' % bf
    s += '<ellipse cx="0" cy="0" rx="66" ry="58" fill="%s"/>' % BLUE
    s += '<ellipse cx="6" cy="4" rx="50" ry="41" fill="%s"/>' % WHITE
    for sx in (-1, 1):
        x = 6 + sx * 18
        if kind == 'happy':
            s += '<path d="M%.1f 10 Q %.1f -8 %.1f 10" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/>' % (x - 10, x, x + 10, NAVY)
        else:
            w, h, y = 12, 28, 0
            if kind == 'surprised': w, h = 15, 33
            if kind == 'thinking': y = -10
            s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>' % (x - w / 2, y - h / 2, w, h, w / 2, NAVY)
            if kind == 'worried':
                ix, ox = x - sx * w / 2, x + sx * w / 2
                s += '<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="%s"/>' % (ox, y - h / 2 - 2, ix - sx * 1, y - h / 2 - 2, ix - sx * 1, y - h / 2 + 11, WHITE)
            s += '<circle cx="%.1f" cy="%.1f" r="2.6" fill="#fff"/>' % (x - 2, y - h / 2 + 7)
    return s + '</svg>'


b64 = base64.b64encode(open(master, 'rb').read()).decode()
fb64 = base64.b64encode(open(font, 'rb').read()).decode()

# đường tỉ lệ (y trên ảnh gốc): đỉnh bóng đèn 103, đỉnh mũ 262, đáy mũ 656, đáy vòm 965
lines = [(103, 'top of bulb'), (262, 'top of helmet'), (656, 'bottom of helmet'), (965, 'bottom of dome')]
svg = ['<svg class="ov" width="2400" height="1600" viewBox="0 0 2400 1600">']
for y, lab in lines:
    x0, yy = P(150, y)
    x1, _ = P(1060, y)
    svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#9AA6BD" stroke-width="2" stroke-dasharray="8 8"/>' % (x0, yy, x1, yy))
spans = [(103, 262, '18%', 'bulb + antenna'), (262, 656, '45%', 'head'), (656, 965, '37%', 'body')]
for a, b, pct, lab in spans:
    x, ya = P(150, a); _, yb = P(150, b)
    svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3"/>' % (x, ya + 4, x, yb - 4, INK))
    svg.append('<text x="%.1f" y="%.1f" font-size="30" font-weight="700" fill="%s" text-anchor="end">%s</text>' % (x - 14, (ya + yb) / 2 + 4, INK, pct))
    svg.append('<text x="%.1f" y="%.1f" font-size="19" fill="%s" text-anchor="end">%s</text>' % (x - 14, (ya + yb) / 2 + 28, MUTE, lab))
# bề ngang đầu và thân
for (x0, x1, y, lab) in [(333, 862, 245, 'head width'), (437, 790, 985, 'body width')]:
    a, yy = P(x0, y); b, _ = P(x1, y)
    svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (a, yy, b, yy, '#E0A11B'))
    svg.append(('<text x="%.1f" y="%.1f" font-size="19" fill="#B07A00" text-anchor="end">%s</text>' % (b, yy - 12, lab)) if y < 500 else ('<text x="%.1f" y="%.1f" font-size="19" fill="#B07A00" text-anchor="middle">%s</text>' % ((a + b) / 2, yy + 26, lab)))
    for xx in (a, b):
        svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#E0A11B" stroke-width="2"/>' % (xx, yy - 8, xx, yy + 8))
# chú thích bộ phận
callouts = [
    (600, 160, '1  Bulb: one round sphere, 4 rays'),
    (604, 243, '2  Antenna: one short tube'),
    (780, 300, '3  Helmet + white oval visor'),
    (775, 455, '4  Eyes: navy pills, NO mouth'),
    (352, 478, '3  Ear cap (one each side)'),
    (790, 690, '6  Yellow shoulder ball'),
    (675, 745, '5  Bib with upright S'),
    (905, 830, '6  C-claw, blue inside'),
    (620, 950, '5  White dome, NO legs'),
]
CX = 1150
for i, (x, y, lab) in enumerate(callouts):
    px, py = P(x, y)
    ty = 215 + i * 112
    svg.append('<circle cx="%.1f" cy="%.1f" r="7" fill="%s"/>' % (px, py, INK))
    svg.append('<polyline points="%.1f,%.1f %.1f,%.1f %d,%.1f" fill="none" stroke="%s" stroke-width="2"/>' % (px, py, CX - 40, ty, CX - 12, ty, INK))
    svg.append('<text x="%d" y="%.1f" font-size="25" font-weight="600" fill="%s" dominant-baseline="middle">%s</text>' % (CX, ty, INK, lab))
svg.append('</svg>')

swatches = [(BLUE, '#1871FE', 'blue: helmet, body, antenna, arm tube'), (BLUE_D, '#0A57DB', 'blue shade'),
            (WHITE, '#EEF2FA', 'cool white: visor, bib, claws, dome'), (WHITE_S, '#C0D1F1', 'white shade'),
            (YEL, '#F8B42F', 'yellow: bulb, shoulder balls'), (NAVY, '#1B3C8D', 'navy: eyes only')]
sw_html = ''.join('<div class="sw"><i style="background:%s"></i><b>%s</b><span>%s</span></div>' % c for c in swatches)
faces = [('normal', 'on'), ('happy', 'on'), ('surprised', 'bright'), ('thinking', 'off'), ('worried', 'off')]
face_html = ''.join('<div class="fc">%s<b>%s</b></div>' % (face(k, b), k) for k, b in faces)
bulbs = ''.join('<div class="fc">%s<b>bulb %s</b></div>' % (face('normal', b), b) for b in ('off', 'on', 'bright'))
never = ['mouth, nose, eyebrows', 'legs, feet, wheels', 'hands, fingers, elbows', 'long arm tubes', 'flattened dome bulb',
         '3 rays or 5 rays', 'mirrored or slanted S', 'other text or logos', 'clothes, hats, glasses', 'outlines, flat cartoon',
         'standing on the ground', 'blue background']
never_html = ''.join('<li>%s</li>' % n for n in never)

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:W;src:url(data:font/ttf;base64,{fb64})}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:2400px;height:1600px;background:#fff;font-family:W,Arial;color:{INK};position:relative;overflow:hidden}}
.ov{{position:absolute;left:0;top:0}}
h1{{position:absolute;left:70px;top:44px;font-size:46px;font-weight:700;letter-spacing:.5px}}
h1 small{{font-size:24px;font-weight:500;color:{MUTE};margin-left:18px;letter-spacing:0}}
.m{{position:absolute;left:{MX}px;top:{MY}px;width:{1254*K}px}}
.col{{position:absolute;top:150px}}
h2{{font-size:24px;font-weight:700;letter-spacing:2px;color:{MUTE};margin-bottom:16px}}
.sw{{display:flex;align-items:center;gap:14px;margin-bottom:12px;font-size:21px}}
.sw i{{width:54px;height:54px;border-radius:12px;border:2px solid #DDE3EE;flex:none}}
.sw b{{width:110px;font-weight:700}}
.sw span{{color:{MUTE}}}
.row{{display:flex;gap:6px;margin-bottom:26px}}
.fc{{display:flex;flex-direction:column;align-items:center;font-size:20px;width:150px}}
.fc b{{font-weight:600;margin-top:2px}}
ul{{list-style:none;columns:2;column-gap:30px;font-size:21px}}
li{{margin-bottom:12px;break-inside:avoid}}
li:before{{content:"✕";color:#D03A5E;font-weight:700;margin-right:10px}}
.note{{font-size:21px;line-height:1.45;color:{INK}}}
.foot{{position:absolute;left:70px;bottom:36px;font-size:20px;color:{MUTE}}}
</style></head><body>
<h1>MASCOT · CHARACTER SHEET v1<small>AI cho CEO · canonical character = mascot-master.png</small></h1>
<img class="m" src="data:image/png;base64,{b64}">
{''.join(svg)}
<div class="col" style="left:1600px;width:760px">
  <h2>COLORS</h2>{sw_html}
  <h2 style="margin-top:26px">FACE STATES (eyes only, never a mouth)</h2><div class="row">{face_html}</div>
  <h2>BULB STATES</h2><div class="row">{bulbs}</div>
  <h2>NEVER</h2><ul>{never_html}</ul>
</div>
<div class="foot">Proportions: total height ≈ 2.2 heads · bulb Ø ≈ ¼ head width ≈ shoulder ball Ø · each claw ≈ body height · arm tube ≤ 1 shoulder-ball Ø · always floating · default view: three-quarter, turned slightly right, eye level</div>
</body></html>'''
open(out, 'w').write(html)
print('ok')

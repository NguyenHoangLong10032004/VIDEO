"""Sơ đồ dáng (pose sketch) cho mascot AI cho CEO.
Vẽ nhân vật dạng giản lược, nét xám xanh, để làm Image 3 khi tạo pose bằng AI.
Trái/phải tính theo người xem ảnh. Chạy: python3 so_do_dang.py <thư mục ra>
"""
import math, sys, os

LINE = '#5B6B8C'
F_BLUE = '#D6E4FB'
F_WHITE = '#FBFCFE'
F_YEL = '#FFEFC2'
NAVY = '#33456E'
SW = 4


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def claw(x, y, psi, open_deg=80, r=58, w=36, scale=1.0):
    """Càng chữ C: cung dày, miệng mở hướng psi (độ, hệ màn hình)."""
    r *= scale; w *= scale
    a0 = psi + open_deg / 2
    a1 = psi + 360 - open_deg / 2
    ro, ri = r + w / 2, r - w / 2
    p = []
    n = 28
    for i in range(n + 1):
        t = a0 + (a1 - a0) * i / n
        p.append(pol(x, y, ro, t))
    for i in range(n, -1, -1):
        t = a0 + (a1 - a0) * i / n
        p.append(pol(x, y, ri, t))
    d = 'M' + ' L'.join('%.1f %.1f' % q for q in p) + ' Z'
    # đầu càng tròn
    e0 = pol(x, y, r, a0); e1 = pol(x, y, r, a1)
    inner = '<path d="%s" fill="%s" stroke="none"/>' % (
        'M' + ' L'.join('%.1f %.1f' % pol(x, y, ri + 2, a0 + (a1 - a0) * i / n) for i in range(n + 1)), 'none')
    return ('<path d="%s" fill="%s" stroke="%s" stroke-width="%d" stroke-linejoin="round"/>' % (d, F_WHITE, LINE, SW)
            + '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="%s" stroke-width="%d"/>' % (e0[0], e0[1], w / 2, F_WHITE, LINE, SW)
            + '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="%s" stroke-width="%d"/>' % (e1[0], e1[1], w / 2, F_WHITE, LINE, SW)
            + '<path d="M%.1f %.1f A %.1f %.1f 0 1 1 %.1f %.1f" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round" opacity=".55"/>' % (
                *pol(x, y, ri + 5, a0 + 25), ri + 5, ri + 5, *pol(x, y, ri + 5, a1 - 25), F_BLUE, 6 * scale))


def eyes(cx, cy, kind, look=(0, 0), face=0.0):
    lx, ly = look
    ex = 34
    out = []
    for s in (-1, 1):
        x = cx + s * ex + lx * 16 + face * 6
        y = cy + ly * 16
        if kind == 'happy':
            out.append('<path d="M%.1f %.1f Q %.1f %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="11" stroke-linecap="round"/>' % (
                x - 18, y + 8, x, y - 22, x + 18, y + 8, NAVY))
        else:
            w, h = 22, 50
            if kind == 'surprised': w, h = 27, 56
            if kind == 'thinking': y -= 16
            out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>' % (x - w / 2, y - h / 2, w, h, w / 2, NAVY))
            if kind == 'worried':
                # mí sụp xéo vào giữa
                ix = x - s * w / 2
                ox = x + s * w / 2
                out.append('<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="%s"/>' % (
                    ox - s * 6, y - h / 2 - 4, ix + s * 3, y - h / 2 - 4, ix + s * 3, y - h / 2 + 18, F_WHITE))
            out.append('<circle cx="%.1f" cy="%.1f" r="5" fill="#fff"/>' % (x - 4, y - h / 2 + 12))
    return ''.join(out)


def bulb(cx, cy, state):
    fill = {'off': '#FFF6DC', 'on': F_YEL, 'bright': '#FFE48A'}[state]
    s = ''
    if state == 'bright':
        s += '<circle cx="%.1f" cy="%.1f" r="52" fill="#FFE48A" opacity=".35"/>' % (cx, cy)
    if state != 'off':
        L0, L1 = (44, 64) if state == 'on' else (46, 80)
        for a in (-150, -120, -60, -30):
            p0 = pol(cx, cy, L0, a); p1 = pol(cx, cy, L1, a)
            s += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#E0A11B" stroke-width="9" stroke-linecap="round"/>' % (*p0, *p1)
    s += '<circle cx="%.1f" cy="%.1f" r="32" fill="%s" stroke="%s" stroke-width="%d"/>' % (cx, cy, fill, LINE, SW)
    return s


def mascot(p):
    """p: dict tham số. Trả về svg group, gốc = tâm thân."""
    face = p.get('face', 0.25)            # -1 quay hẳn trái … +1 quay hẳn phải
    tilt = p.get('tilt', 0)               # nghiêng đầu (độ, + = theo chiều kim đồng hồ)
    rot = p.get('rot', 0)                 # nghiêng cả người
    sx, sy = p.get('stretch', (1, 1))
    head_dy = p.get('head_dy', 0)
    eye = p.get('eyes', 'normal'); look = p.get('look', (0, 0))
    bstate = p.get('bulb', 'on')

    parts_back, parts_front = [], []

    def arm(side, a):
        # side: -1 trái người xem, +1 phải
        theta = a['theta']; L = a.get('L', 26); psi = a.get('psi', theta)
        sxp, syp = side * 98, 22
        ex, ey = pol(sxp, syp, 30 + L, theta)
        cx, cy = pol(sxp, syp, 30 + L + 54 * a.get('sc', 1), theta)
        g = '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="34" stroke-linecap="round"/>' % (sxp, syp, ex, ey, LINE)
        g += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="26" stroke-linecap="round"/>' % (sxp, syp, ex, ey, F_BLUE)
        g += claw(cx, cy, psi, a.get('open', 80), scale=a.get('sc', 1))
        g += '<circle cx="%.1f" cy="%.1f" r="31" fill="%s" stroke="%s" stroke-width="%d"/>' % (sxp, syp, F_YEL, LINE, SW)
        (parts_front if a.get('front') else parts_back).append(g)

    arm(-1, p['L'])
    arm(1, p['R'])

    # thân
    body = '<ellipse cx="0" cy="138" rx="58" ry="30" fill="%s" stroke="%s" stroke-width="%d"/>' % (F_WHITE, LINE, SW)
    body += '<ellipse cx="0" cy="62" rx="88" ry="84" fill="%s" stroke="%s" stroke-width="%d"/>' % (F_BLUE, LINE, SW)
    bx = face * 14
    body += '<path d="M%.1f 2 L%.1f 2 L%.1f 70 Q %.1f 118 %.1f 118 Q %.1f 118 %.1f 70 Z" fill="%s" stroke="%s" stroke-width="3"/>' % (
        bx - 52, bx + 52, bx + 52, bx + 52, bx, bx - 52, bx - 52, F_WHITE, LINE)
    body += '<text x="%.1f" y="88" font-family="Arial Black,Arial" font-weight="900" font-size="66" text-anchor="middle" fill="%s">S</text>' % (bx, LINE)

    # đầu
    hx, hy = 0, -128 + head_dy
    h = '<g transform="rotate(%.1f %.1f %.1f)">' % (tilt, hx, hy + 60)
    h += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="16" stroke-linecap="round"/>' % (hx, hy - 110, hx, hy - 150, LINE)
    h += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="9" stroke-linecap="round"/>' % (hx, hy - 110, hx, hy - 150, F_BLUE)
    h += bulb(hx, hy - 178, bstate)
    # nắp tai: bên khuất ẩn khi quay nhiều
    for s in (-1, 1):
        if face * s < -0.45:
            continue
        ex = hx + s * (128 - max(0, face * s) * 6)
        h += '<ellipse cx="%.1f" cy="%.1f" rx="22" ry="34" fill="%s" stroke="%s" stroke-width="%d"/>' % (ex, hy + 8, F_BLUE, LINE, SW)
    h += '<ellipse cx="%.1f" cy="%.1f" rx="136" ry="114" fill="%s" stroke="%s" stroke-width="%d"/>' % (hx, hy, F_BLUE, LINE, SW)
    vx = hx + face * 38
    vrx = 98 - abs(face) * 22
    h += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="80" fill="%s" stroke="%s" stroke-width="3"/>' % (vx, hy + 8, vrx, F_WHITE, LINE)
    h += eyes(vx, hy + 4, eye, look, face)
    h += '</g>'

    inner = ''.join(parts_back) + body + h + ''.join(parts_front)
    return '<g transform="rotate(%.1f 0 40) scale(%.3f %.3f)">%s</g>' % (rot, sx, sy, inner)


def prop_svg(kind, x, y, rot=0, k=1.0):
    if kind == 'clipboard':
        s = '<g transform="translate(%.1f %.1f) rotate(%.1f) scale(%.2f)">' % (x, y, rot, k)
        s += '<rect x="-72" y="-92" width="144" height="184" rx="14" fill="#FFFFFF" stroke="%s" stroke-width="%d"/>' % (LINE, SW)
        s += '<rect x="-30" y="-104" width="60" height="26" rx="8" fill="%s" stroke="%s" stroke-width="3"/>' % (F_BLUE, LINE)
        for i in range(3):
            yy = -48 + i * 50
            s += '<rect x="-50" y="%d" width="26" height="26" rx="5" fill="none" stroke="%s" stroke-width="3"/>' % (yy, LINE)
            s += '<line x1="-12" y1="%d" x2="48" y2="%d" stroke="#AAB4C8" stroke-width="7" stroke-linecap="round"/>' % (yy + 13, yy + 13)
        return s + '</g>'
    if kind == 'clipboard_tick':
        s = prop_svg('clipboard', x, y, rot, k)
        s = s[:-4] + '<path d="M-46 -34 L-38 -24 L-22 -46" fill="none" stroke="#1871FE" stroke-width="6" stroke-linecap="round"/></g>'
        return s
    if kind == 'pen':
        s = '<g transform="translate(%.1f %.1f) rotate(%.1f)">' % (x, y, rot)
        s += '<rect x="-9" y="-70" width="18" height="110" rx="8" fill="%s" stroke="%s" stroke-width="3"/>' % (NAVY, LINE)
        s += '<path d="M-9 40 L0 62 L9 40 Z" fill="%s"/>' % LINE
        return s + '</g>'
    if kind == 'card':
        s = '<g transform="translate(%.1f %.1f) rotate(%.1f) scale(%.2f)">' % (x, y, rot, k)
        s += '<rect x="-90" y="-58" width="180" height="116" rx="14" fill="#FFFFFF" stroke="%s" stroke-width="%d"/>' % (LINE, SW)
        s += '<path d="M50 -58 L90 -58 L90 -18 Z" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (F_YEL, LINE)
        return s + '</g>'
    return ''


def arrow(x0, y0, x1, y1):
    a = math.atan2(y1 - y0, x1 - x0)
    h1 = (x1 - 26 * math.cos(a - .45), y1 - 26 * math.sin(a - .45))
    h2 = (x1 - 26 * math.cos(a + .45), y1 - 26 * math.sin(a + .45))
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#E0A11B" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 16"/>' % (x0, y0, x1, y1)
            + '<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f" fill="none" stroke="#E0A11B" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' % (*h1, x1, y1, *h2))


D = lambda th, **k: dict(theta=th, **k)
DOWN_L = D(102, psi=90, open=70)
DOWN_R = D(78, psi=90, open=70)

POSES = [
    ('02', 'chi-phai', 'POINT RIGHT', 'claw on the image right points to the right edge',
     dict(face=.6, look=(1, 0), L=DOWN_L, R=D(-4, L=34, psi=0, open=70)), [], [(850, 450, 975, 450)]),
    ('03', 'chi-trai', 'POINT LEFT', 'claw on the image left points to the left edge; S not mirrored',
     dict(face=-.6, look=(-1, 0), L=D(184, L=34, psi=180, open=70), R=DOWN_R), [], [(174, 450, 49, 450)]),
    ('04', 'moi-xem', 'WELCOME', 'both claws open wide at shoulder height',
     dict(face=0, eyes='happy', L=D(196, L=30, psi=200, open=90), R=D(-16, L=30, psi=-20, open=90), rot=0), [], []),
    ('05', 'hoi', 'ASK', 'head tilts left, left claw scratches the helmet side',
     dict(face=.15, tilt=-15, look=(.5, -.7), L=D(-118, L=24, psi=-30, open=70, front=True), R=DOWN_R), [], []),
    ('06', 'suy-ngam', 'THINK', 'right claw under the visor like a chin rest, other claw relaxed, eyes up, bulb off',
     dict(face=.2, eyes='thinking', bulb='off', tilt=4, L=DOWN_L, R=D(-150, L=0, psi=-100, open=60, front=True, sc=.75)), [], []),
    ('07', 'khoan-da', 'WAIT', 'right claw raised toward the viewer, wide open like a stop sign',
     dict(face=.1, rot=-5, L=DOWN_L, R=D(-62, L=22, psi=-80, open=110, sc=1.25, front=True)), [], []),
    ('08', 'y-tuong', 'IDEA', 'both claws up beside the head, eyes surprised, bulb bright',
     dict(face=0, eyes='surprised', bulb='bright', stretch=(.97, 1.04), L=D(-112, L=26, psi=-100, open=80), R=D(-68, L=26, psi=-80, open=80)), [], []),
    ('09', 'dua-checklist', 'PRESENT CHECKLIST', 'each claw CLAMPS one side edge of the clipboard; board below the bib',
     dict(face=0, eyes='happy', L=D(75, L=54, psi=0, open=70, front=True, sc=.7), R=D(105, L=54, psi=180, open=70, front=True, sc=.7),
          grip=[(-46, 140, 14), (46, 140, 14)]),
     [('clipboard', 0, 190, 0, .72)], []),
    ('10', 'tich-checklist', 'TICK CHECKLIST', 'left claw CLAMPS the clipboard edge, right claw grips a pen and ticks',
     dict(face=.1, look=(0, .8), L=D(75, L=54, psi=0, open=70, front=True, sc=.7), R=D(100, L=30, psi=220, open=30, front=True, sc=.62),
          grip=[(-46, 140, 14)]),
     [('clipboard_tick', 0, 190, -4, .72), ('pen', 36, 168, 24)], []),
    ('11', 'giao-nhiem-vu', 'HAND OVER TASK', 'lean forward, each claw CLAMPS one side edge of the card, held toward the viewer',
     dict(face=0, eyes='happy', stretch=(1.03, 1.03), L=D(75, L=54, psi=0, open=70, front=True, sc=.7), R=D(105, L=54, psi=180, open=70, front=True, sc=.7),
          grip=[(-60, 150, 14), (60, 150, 14)]),
     [('card', 0, 180, 0, .72)], []),
    ('12', 'an-mung', 'CELEBRATE', 'both claws high, body tilts and hops up, bulb bright',
     dict(face=.1, eyes='happy', bulb='bright', rot=10, L=D(-125, L=30, psi=-110, open=90), R=D(-55, L=30, psi=-70, open=90)), [], [(900, 760, 900, 600)]),
    ('13', 'dong-y', 'APPROVE', 'right claw beside the visor with tips pinched like OK, head nods',
     dict(face=.15, eyes='happy', tilt=8, L=DOWN_L, R=D(-58, L=16, psi=-170, open=14, front=True, sc=.85)), [], []),
    ('14', 'lo-ngai', 'CONCERNED', 'claws together below the bib, body small, head low, bulb off',
     dict(face=0, eyes='worried', bulb='off', head_dy=10, stretch=(.95, .95), L=D(65, L=58, psi=30, open=50, front=True, sc=.72), R=D(115, L=58, psi=150, open=50, front=True, sc=.72)), [], []),
    ('15', 'bay-len', 'RISE UP', 'body stretched up 8%, claws trail below, eyes surprised',
     dict(face=0, eyes='surprised', look=(0, -.5), stretch=(.93, 1.08), L=D(110, L=34, psi=90, open=60), R=D(70, L=34, psi=90, open=60)), [], [(900, 760, 900, 600)]),
    ('16', 'lang-nghe', 'LISTEN', 'turned to the left, near claw cupped by the ear cap, bulb off',
     dict(face=-.6, look=(-1, 0), bulb='off', L=D(-124, L=8, psi=-10, open=80, front=True), R=DOWN_R), [], []),
]


def page(code, name, title, note, params, props, arrows, cx=512, cy=632, k=1.25):
    W = 1024
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (W, W, W, W),
         '<rect width="100%" height="100%" fill="#FFFFFF"/>']
    lift = -25 if code in ('12', '15') else (-40 if code in ('09', '10', '11') else 0)
    s.append('<ellipse cx="%d" cy="905" rx="200" ry="24" fill="#E3ECFA"/>' % cx)
    inner = mascot(params) + ''.join(prop_svg(*pr) for pr in props)
    for gx, gy, gr in params.get('grip', []):   # đầu càng nằm TRƯỚC mép đạo cụ: càng kẹp thật
        inner += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="%d"/>' % (gx, gy, gr * .8, gr, F_WHITE, LINE, SW)
    s.append('<g transform="translate(%d %d) scale(%.2f)">%s</g>' % (cx, cy + lift, k, inner))
    for a in arrows:
        s.append(arrow(*a))
    s.append('<text x="40" y="62" font-family="Arial" font-weight="700" font-size="34" fill="%s">P%s %s</text>' % (LINE, code, title))
    s.append('<text x="40" y="100" font-family="Arial" font-size="24" fill="%s">%s</text>' % (LINE, note))
    s.append('<text x="40" y="1000" font-family="Arial" font-size="20" fill="#9AA6BD">POSE SKETCH ONLY. Copy the pose, not this drawing style. Left/right = as seen in the image.</text>')
    s.append('</svg>')
    return '\n'.join(s)


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'so-do'
    os.makedirs(out, exist_ok=True)
    for code, name, title, note, params, props, arrows in POSES:
        open(os.path.join(out, 'pose-%s-%s.svg' % (code, name)), 'w').write(page(code, name, title, note, params, props, arrows))
    print('xong', len(POSES))

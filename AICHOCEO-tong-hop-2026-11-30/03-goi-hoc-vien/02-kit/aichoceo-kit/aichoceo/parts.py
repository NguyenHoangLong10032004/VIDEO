"""Thành phần dùng chung (16 thành phần của design system AI for CEO), vẽ bằng đúng mã của Bài 2.

Dùng lại ở đây trước khi vẽ hình mới (luật 15: ít loại phần tử, lặp lại nhiều; cùng ý thì cùng hình).
Thành phần nào chưa có thì thêm vào design system và vào file này trước, đừng để mỗi cảnh tự chế một kiểu.

Mọi màu đọc từ tokens lúc gọi hàm, nên màu nhấn của bài (tokens.use_accent) áp cho mọi thứ dựng sau đó.
Tên JS đi kèm (tickAt, memoTab, wipe…) nằm trong engine.js."""
import json, math, os
from . import HERE, CHARACTERS
from . import tokens as T
from . import icons
from .page import P, M

_U = [0]


def uid(p='u'):
    _U[0] += 1
    return '%s%d' % (p, _U[0])


def consts(**kw):
    """Hằng số cho SCENE_JS: consts(T_AI=1.25, ROWS=[400, 560]) → 'const T_AI=1.25;const ROWS=[400,560];'"""
    return ''.join('const %s=%s;' % (k, json.dumps(v)) for k, v in kw.items())


def ico(name, size, cs='blue', opacity=1):
    return icons.svg(name, size, cs, opacity)


# ---------------------------------------------------------------- chữ
def chu_lon(text, size, color=None, extra='', weight=600):
    """Chữ chính: câu lớn, câu hỏi, câu chốt, câu cần nhớ (Wix Madefor Display 600); tiêu đề weight=700.
    Một font cho cả video từ 9/11/2026; trước đó là chữ có chân Fraunces 400."""
    return '<span style="font-family: %s; font-weight: %d; font-size: %dpx; line-height: 1.18; color: %s%s">%s</span>' % (T.SANS, weight, size, color or T.INK, extra, text)


serif = chu_lon            # tên cũ, giữ cho cảnh đã viết trước 9/11


def label(text, size=None, color=None, weight=600, icon_caption=False):
    """Nhãn chữ không chân, mặc định token label (32 px). Từ 04/11 nhãn dưới icon cũng tối thiểu 32 px (caption-icon = body-min)."""
    size = size or T.size('label')
    dm = ' data-min="%d"' % T.size('caption-icon') if icon_caption else ''
    return '<span%s style="font-size: %dpx; font-weight: %d; white-space: nowrap; color: %s">%s</span>' % (dm, size, weight, color or T.INK, text)


def hl(text, hid):
    """Chữ sẽ được làm nổi (JS highlight(hid, t, lúc)): đổi từ ink sang primary, không ô màu, không gạch chân."""
    return '<span id="%s" style="color: %s">%s</span>' % (hid, T.INK, text)


def line_c(pid, html):
    """Dòng chữ kiểu C (trồi lên từ mép che): JS textC(pid, t, lúc). Mask có đệm cho dấu tiếng Việt."""
    return ('<span style="display: inline-block; overflow: hidden; padding: 0.3em 0.12em 0.18em; margin: -0.3em -0.12em -0.18em; vertical-align: top">'
            '<span id="%s_i" style="display: inline-block; transform: translateY(115%%)">%s</span></span>') % (pid, html)


def words_b(prefix, text):
    """Câu kiểu B (từng chữ nổi lên theo giọng): mỗi chữ một span prefix0, prefix1… JS textB(prefix, n, t, [lúc từng chữ]).
    Trả về (html, số chữ)."""
    ws = text.split(' ')
    return ' '.join('<span id="%s%d" style="display: inline-block; opacity: 0">%s</span>' % (prefix, i, w) for i, w in enumerate(ws)), len(ws)


def mw(wid, text, extra=''):
    """Một chữ (hay cụm) trong mask riêng: vào từ dưới mép (mup), ra qua mép trên (mout). Dùng cho ghép cụm chữ (luật 10)."""
    return ('<span id="%s" style="display: inline-block; overflow: hidden; vertical-align: top; padding: 0.3em 0.1em 0.16em; margin: -0.3em -0.1em -0.16em;%s">'
            '<span id="%s_i" style="display: inline-block; transform: translateY(130%%)">%s</span></span>') % (wid, extra, wid, text)


def masked_words(prefix, text, start=0):
    return ' '.join(mw('%s%d' % (prefix, start + i), w) for i, w in enumerate(text.split(' ')))


def marker(mid, text, pad=10):
    """Marker xanh nhạt quẹt sau một cụm (JS mark). Chỉ dùng chỗ AD chốt; mặc định làm nổi bằng hl()."""
    return ('<span style="position: relative; z-index: 0; display: inline-block"><span id="%s" style="position: absolute; left: -%dpx; right: -%dpx; top: 38%%; '
            'bottom: 2%%; border-radius: 8px 14px 10px 6px; background: %s; z-index: -1; transform-origin: 0 50%%; transform: rotate(-0.8deg) scaleX(0)"></span>%s</span>'
            ) % (mid, pad, pad, T.rgba(T.PRIMARY, 0.24), text)


def neq(pid, size=96):
    """Dấu ≠ vẽ bằng nét (JS neqAt(pid, t, lúc vẽ, lúc gạch))."""
    sl = math.hypot(78 - 34, 98 - 14)
    bars = ''.join(('<line id="%sb%d" x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="10" stroke-linecap="round" stroke-dasharray="40 40" '
                    'stroke-dashoffset="40" style="opacity: 0"></line>') % (pid, k, x1, y, x2, y, T.INK)
                   for k, (y, x1, x2) in enumerate([(41, 16, 56), (41, 56, 96), (71, 16, 56), (71, 56, 96)]))
    cut = ''.join(('<line id="%s%s" x1="78" y1="14" x2="34" y2="98" stroke="%s" stroke-width="%d" stroke-linecap="round" stroke-dasharray="%.2f %.2f" '
                   'stroke-dashoffset="%.2f" style="opacity: 0"></line>') % (pid, s, c, w, sl, sl, sl)
                  for s, w, c in (('ko', 28, T.GROUND), ('sh', 10, T.PRIMARY)))
    return ('<svg id="%s" width="%d" height="%d" viewBox="0 0 112 112" aria-hidden="true" style="display: inline-block; vertical-align: middle; overflow: visible">%s%s</svg>'
            % (pid, size, size, bars, cut))


# ---------------------------------------------------------------- chấm AI, dấu tích
DOT_GL = True     # chấm AI bằng shader (AD chọn 04/11, kit 0.7.0). Cần bản SVG cũ: import aichoceo.parts as PT; PT.DOT_GL = False


def dot_svg(r, u=None):
    """Chấm AI: tròn primary, ba vệt sáng primary-light quay chậm bên trong. Từ 0.7.0 mặc định vẽ bằng shader (dòng chảy chậm, hạt khi
    dotWork); DOT_GL = False thì về bản SVG (engine dots(t) quay vệt sáng)."""
    if DOT_GL:
        from .shaders import dot_gl
        return dot_gl(r)
    u = u or uid('d')
    k = r / 150.0
    blobs = [((-62, -38), 118, 0.75, 8.0, 1), ((70, 34), 108, 0.6, 12.0, -1), ((-6, 84), 92, 0.5, 10.0, 1)]
    defs = '<clipPath id="%s-c"><circle cx="%g" cy="%g" r="%g"></circle></clipPath>' % (u, r, r, r)
    body = ''
    for i, ((dx, dy), br, op, dur, sense) in enumerate(blobs):
        defs += ('<radialGradient id="%s-g%d"><stop offset="0" stop-color="%s" stop-opacity="%g"></stop>'
                 '<stop offset="1" stop-color="%s" stop-opacity="0"></stop></radialGradient>') % (u, i, T.PRIMARY_LIGHT, op, T.PRIMARY_LIGHT)
        body += ('<g class="blob" data-dur="%g" data-sense="%d" data-c="%g"><circle cx="%g" cy="%g" r="%g" fill="url(#%s-g%d)"></circle></g>'
                 % (dur, sense, r, r + dx * k, r + dy * k, br * k, u, i))
    return ('<svg width="%d" height="%d" viewBox="0 0 %d %d" aria-hidden="true" style="display: block; overflow: visible"><defs>%s</defs>'
            '<circle cx="%g" cy="%g" r="%g" fill="%s"></circle><g clip-path="url(#%s-c)">%s</g></svg>') % (
        2 * r, 2 * r, 2 * r, 2 * r, defs, r, r, r, T.PRIMARY, u, body)


def dot(pid, x, y, r=40, z=4):
    """Chấm AI đặt sẵn tại tâm (x, y). JS: pop(pid,…), breathe(pid, t[, lúc phồng]), dotWork(pid, lúc nhận việc, lúc xong) cho hạt."""
    return P(pid, x, y, '<div id="%s_b">%s</div>' % (pid, dot_svg(r, pid + 'g')), z=z)


def comet(pid, r=9, z=6):
    """Chấm dữ liệu chạy trên dây (JS run / runBack)."""
    return M(pid, '<div style="width: %dpx; height: %dpx; border-radius: 50%%; background: %s"></div>' % (2 * r, 2 * r, T.PRIMARY), z=z)


def tick(size=56):
    """Dấu tích tự vẽ: đĩa màu nhấn, nét mực (JS tickAt(id, t, lúc)). Bọc trong phần tử có id."""
    c = size * 0.58
    return ('<span style="position: relative; display: block; width: %dpx; height: %dpx"><span class="tkc" style="position: absolute; inset: 0; border-radius: 50%%; '
            'background: %s; transform: scale(0)"></span><svg width="%g" height="%g" viewBox="0 0 24 24" aria-hidden="true" style="position: absolute; left: %gpx; top: %gpx">'
            '<path class="tkp" d="M5 12.5 L10 17.5 L19 7.5" pathLength="1" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" '
            'style="stroke-dasharray: 1 2; stroke-dashoffset: 1"></path></svg></span>') % (size, size, T.ACCENT, c, c, (size - c) / 2, (size - c) / 2, T.INK)


def tick_static(size=56, done=True):
    c = size * 0.58
    chk = ('<svg width="%g" height="%g" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5 L10 17.5 L19 7.5" fill="none" stroke="%s" stroke-width="3" '
           'stroke-linecap="round" stroke-linejoin="round"></path></svg>') % (c, c, T.INK)
    if done:
        return ('<span style="display: inline-flex; width: %dpx; height: %dpx; border-radius: 50%%; background: %s; align-items: center; justify-content: center; '
                'flex-shrink: 0">%s</span>') % (size, size, T.ACCENT, chk)
    return '<span style="display: inline-flex; width: %dpx; height: %dpx; box-sizing: border-box; border-radius: 50%%; border: 3px solid %s; flex-shrink: 0"></span>' % (size, size, T.LINE)


# ---------------------------------------------------------------- thẻ, chip, nhãn
def card(inner, w, h=None, main=False, r=None, pad='40px 46px', dashed=False, extra='', cid=None):
    """Thẻ: nền card, không bóng. main=True: viền 6 px màu nhấn (mỗi khung một thẻ chính). dashed: chưa tới."""
    bd = '6px solid %s' % T.ACCENT if main else ('3px dashed %s' % T.LINE if dashed else '3px solid %s' % T.LINE)
    hh = 'height: %dpx; ' % h if h else ''
    i = ' id="%s"' % cid if cid else ''
    return ('<div%s style="position: relative; width: %dpx; %sbox-sizing: border-box; border: %s; border-radius: %dpx; background: %s; padding: %s%s">%s</div>'
            % (i, w, hh, bd, r or T.RADIUS['radius-card'], T.CARD, pad, extra, inner))


def bars(widths=(92, 80, 86, 64, 74), h=16, gap=18):
    """Thanh mực 14% thay dòng chữ trong thẻ minh họa (chỉ khi chữ không mang thông tin)."""
    return ('<div style="display: flex; flex-direction: column; gap: %dpx">%s</div>'
            % (gap, ''.join('<span style="display: block; height: %dpx; width: %d%%; border-radius: 999px; background: %s"></span>' % (h, w, T.INK14) for w in widths)))


def doc_card(w, h, icon=None, cs='accent', title=None, lines=(92, 80, 86, 64, 74)):
    head = ('<div style="display: flex; align-items: center; gap: 16px">%s%s</div>'
            % (ico(icon, 52, cs) if icon else '', '<span style="font-size: %dpx; font-weight: 600">%s</span>' % (T.size('body-min'), title) if title else ''))
    return card('<div style="display: flex; flex-direction: column; gap: 26px">%s%s</div>' % (head, bars(lines)), w, h, False, 30, '32px 34px')


def pill(text, size=32, border=None, bg=None, color=None, weight=600, pad='12px 30px'):
    return ('<span style="display: inline-flex; align-items: center; box-sizing: border-box; border: 3px solid %s; border-radius: 999px; padding: %s; '
            'font-size: %dpx; font-weight: %d; white-space: nowrap; background: %s; color: %s">%s</span>') % (
        border or T.LINE, pad, size, weight, bg or T.CARD, color or T.INK, text)


def chip(icon, text, size=1.0, cs='blue', dim=False):
    """Chip có icon: icon icon-min (48 px; trước 04/11 là 44) trong ô 64 px không viền, nhãn token label (32 px) 600. dim: icon và chữ 45%.
    size < 1 làm chữ dưới 32 px và icon dưới 48 px: bộ kiểm sẽ báo; muốn chip nhỏ thì rút chữ, đừng thu cỡ."""
    t, isz, fs = int(64 * size), int(T.ICON_MIN * size), int(T.size('label') * size)
    op = T.OPACITY['opacity-dim'] if dim else 1
    lab = '<span style="font-size: %dpx; font-weight: 600; white-space: nowrap; color: %s">%s</span>' % (fs, T.INK45 if dim else T.INK, text)
    return ('<span style="display: inline-flex; align-items: center; gap: %dpx; box-sizing: border-box; border: 3px solid %s; border-radius: 999px; '
            'padding: %dpx %dpx %dpx %dpx; background: %s"><span style="display: flex; width: %dpx; height: %dpx; align-items: center; justify-content: center">%s</span>%s</span>') % (
        int(14 * size), T.LINE, int(8 * size), int(30 * size), int(8 * size), int(8 * size), T.CARD, t, t, ico(icon, isz, cs, op), lab)


def text_chip(text, size=40, dim=False):
    return ('<span style="display: inline-flex; align-items: center; box-sizing: border-box; border: 3px solid %s; border-radius: 999px; padding: 12px 36px 16px; '
            'background: %s; font-size: %dpx; font-weight: 600; white-space: nowrap; color: %s">%s</span>') % (T.LINE, T.CARD, size, T.INK45 if dim else T.INK, text)


def box_label(text, size=32):
    """Cụm chữ nhấc riêng ra: ô tô kín màu nhấn, chữ mực (vd nhãn khung Phạm vi)."""
    return ('<span style="display: inline-flex; font-size: %dpx; font-weight: 600; background: %s; border-radius: 18px; padding: 6px 26px 12px; white-space: nowrap">%s</span>'
            % (size, T.ACCENT, text))


def tag(text='Ví dụ minh họa', pid='tag'):
    """Nhãn cảnh ở vùng đầu (x 140, y 110), đứng yên không theo camera. JS: textA('tag', t, lúc)."""
    return P(pid, 140, 110, pill(text, T.size('label')), anchor='TL', z=6, hud=True)


def num(n, size=72, state='current', font=None):
    """Ô số: current = tô màu nhấn; done = viền line; future = nét đứt, chữ ink-45."""
    font = font or int(size * 0.42)
    st = {'current': 'background: %s' % T.ACCENT, 'done': 'border: 3px solid %s; background: %s' % (T.LINE, T.CARD),
          'future': 'border: 3px dashed %s; background: %s; color: %s' % (T.LINE, T.CARD, T.INK45)}[state]
    return ('<span style="display: inline-flex; width: %dpx; height: %dpx; box-sizing: border-box; border-radius: 50%%; %s; align-items: center; justify-content: center; '
            'font-size: %dpx; font-weight: 700; flex-shrink: 0">%s</span>') % (size, size, st, font, n)


def title(n, html, pid='title', size=60):
    """Tiêu đề nhóm ở vùng đầu (x 140, y 100): ô số màu nhấn 84 px + tiêu đề 60 px đậm 700.
    Chữ cần làm nổi bọc bằng hl(); JS: textA('title', t, lúc) rồi highlight(hid, t, lúc)."""
    inner = ('<div style="display: flex; align-items: center; gap: 26px">%s<div style="white-space: nowrap">%s</div></div>'
             % (num(n, 84, 'current', 40) if n is not None else '', '<span data-chinh="1">%s</span>' % chu_lon(html, size, weight=700)))
    return P(pid, 140, 100, inner, anchor='TL', z=6, hud=True)


def closing(html, pid='chot', x=960, y=876, size=None, z=6):
    """Câu chốt (luật bố cục 7): thẻ trắng viền 6 px màu nhấn, chữ token closing (56 px đậm 600; chữ chính, từ key-min 54 px), ở vùng chốt.
    Thẻ co theo chữ (không đặt bề rộng cố định)."""
    size = size or T.size('closing')
    inner = '<div data-chinh="1" style="%s; font-size: %dpx; line-height: 1.2; white-space: nowrap; text-align: center">%s</div>' % (T.DISPLAY, size, html)
    return P(pid, x, y, '<div style="box-sizing: border-box; border: 6px solid %s; border-radius: 40px; background: %s; padding: 20px 48px 24px">%s</div>'
             % (T.ACCENT, T.CARD, inner), z=z)


# ---------------------------------------------------------------- thẻ ghi nhớ, bong bóng
def memo_card(pid, inner, width=None, pad='86px 56px 52px', tab_text='Ghi nhớ'):
    """Thẻ ghi nhớ: viền 6 px màu nhấn, góc 44, dải "Ghi nhớ" treo ở mép trên (JS memoTab(pid, t, lúc))."""
    cell = ('<span style="display: flex; width: 38px; height: 38px; border-radius: 50%%; background: %s; align-items: center; justify-content: center">%s</span>'
            % (T.CARD, '<span data-ky-hieu="1" style="display: block">%s</span>' % ico('push_pin', 28, 'accent')))
    tab = ('<div data-chinh="0" style="position: absolute; left: 40px; top: -6px; overflow: hidden; padding: 0 6px 8px"><div id="%s_tab" style="display: flex; align-items: center; '
           'gap: 10px; height: 60px; box-sizing: border-box; padding: 0 24px 0 10px; border-radius: 0 0 18px 18px; background: %s; color: %s; font-size: %dpx; '
           'font-weight: 600; white-space: nowrap; transform: translateY(-110%%)">%s%s</div></div>') % (pid, T.ACCENT, T.INK, T.size('tab'), cell, tab_text)
    w = 'width: %dpx; ' % width if width else ''
    return ('<div data-chinh="1" style="position: relative; %sbox-sizing: border-box; border: 6px solid %s; border-radius: %dpx; background: %s; padding: %s">%s%s</div>'
            % (w, T.ACCENT, T.RADIUS['radius-memo'], T.CARD, pad, tab, inner))


def memo_q(pid, html, size=92, gap=34):
    """Câu hỏi cần nhớ: icon dấu hỏi lớn bên trái (JS memoQ(pid, t, lúc)). Icon chính: từ icon-key-min (88 px)."""
    q = '<span id="%s_q" data-icon-chinh="1" style="display: block; flex: none; transform: scale(0)">%s</span>' % (pid, ico('help', size, 'accent'))
    return '<div style="display: flex; align-items: center; gap: %dpx">%s<div style="min-width: 0">%s</div></div>' % (gap, q, html)


def thought(html, size=60):
    """Bong bóng suy nghĩ của CEO (câu hỏi CEO tự đặt ra): viền 3 px line, góc 46. Đặt bằng P; ba chấm đuôi: thought_dots."""
    return ('<div data-chinh="1" style="box-sizing: border-box; border: 3px solid %s; border-radius: %dpx; background: %s; padding: 30px 44px 34px; %s; font-size: %dpx; '
            'line-height: 1.2; white-space: nowrap">%s</div>') % (T.LINE, T.RADIUS['radius-thought'], T.CARD, T.DISPLAY, size, html)


def thought_dots(pid, head, corner, z=5):
    """Ba chấm nhỏ dần từ góc bong bóng (corner) về đầu CEO (head). JS: pop(pid+'0'…'2') lần lượt."""
    out = ''
    for k, (f, r) in enumerate([(0.25, 7), (0.5, 10), (0.78, 14)]):
        x = head[0] + (corner[0] - head[0]) * f
        y = head[1] + (corner[1] - head[1]) * f
        out += P('%s%d' % (pid, k), x, y, '<div style="width: %dpx; height: %dpx; box-sizing: border-box; border-radius: 50%%; border: 3px solid %s; background: %s"></div>'
                 % (2 * r, 2 * r, T.LINE, T.CARD), z=z)
    return out


def speech(html, w, size=34):
    """Bong bóng thoại (khung chat), đuôi nhọn xuống phải."""
    return ('<div style="position: relative; width: %dpx; box-sizing: border-box; border: 3px solid %s; border-radius: %dpx; background: %s; padding: 28px 36px; '
            'font-size: %dpx; font-weight: 500; line-height: 1.35">%s'
            '<svg width="40" height="34" viewBox="0 0 40 34" style="position: absolute; right: 60px; bottom: -31px; overflow: visible" aria-hidden="true">'
            '<path d="M2 1.5 L38 1.5 L30 32 Z" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"></path>'
            '<path d="M0 1.5 H40" stroke="%s" stroke-width="4"></path></svg></div>') % (w, T.LINE, T.RADIUS['radius-speech'], T.CARD, size, html, T.CARD, T.LINE, T.CARD)


def answer(pid, lines, w=600, size=32):
    """AI trả lời: bong bóng có ba chấm 'đang trả lời' (JS typingDots(pid+'t', t, a, b)) rồi các dòng (JS wipe(pid+'l0', …))."""
    dots3 = ''.join('<span id="%st%d" style="display: block; width: 18px; height: 18px; border-radius: 50%%; background: %s; opacity: 0"></span>' % (pid, k, T.PRIMARY)
                    for k in range(3))
    rows = ''.join('<div id="%sl%d" style="opacity: 0">%s</div>' % (pid, i, l) for i, l in enumerate(lines))
    return ('<div style="position: relative; width: %dpx; box-sizing: border-box; border: 3px solid %s; border-radius: %dpx; background: %s; padding: 30px 36px">'
            '<div style="position: absolute; left: 36px; top: 34px; display: flex; gap: 14px">%s</div>'
            '<div style="display: flex; flex-direction: column; gap: 10px; font-size: %dpx; font-weight: 500; line-height: 1.3">%s</div></div>') % (
        w, T.LINE, T.RADIUS['radius-speech'], T.CARD, dots3, size, rows)


# ---------------------------------------------------------------- luồng việc
def svg_layer(inner, pid='lines', z=2):
    return P(pid, 0, 0, '<svg width="1920" height="1080" viewBox="0 0 1920 1080" aria-hidden="true" style="position: absolute; left: 0; top: 0; overflow: visible">%s</svg>'
             % inner, anchor='TL', z=z)


def line_path(pid, d, color=None, w=3):
    """Đường tự vẽ (JS draw / run). Dash 1 gap 2: với 1 1, đầu tròn để lại một đốm ở đầu kia."""
    return ('<path id="%s" d="%s" pathLength="1" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round" style="stroke-dasharray: 1 2; stroke-dashoffset: 1">'
            '</path>') % (pid, d, color or T.INK45, w)


def wires(paths, pid='lines', z=2):
    """Dây nối 3 px ink-45: {'w0': 'M.. H..', …} → một lớp SVG; mỗi dây JS draw(id…) hoặc run(comet, id…)."""
    return svg_layer(''.join(line_path(k, d) for k, d in paths.items()), pid, z)


def particles(prefix, n, r=7):
    """Hạt dữ liệu cho stream() (đặt trong svg_layer)."""
    return ''.join('<circle id="%s%d" r="%g" fill="%s" style="opacity: 0"></circle>' % (prefix, k, r, T.PRIMARY) for k in range(n))


def scope(pid, x, y, w, h, text='Phạm vi được cho phép', z=1, label_size=None):
    """Khung Phạm vi: 6 px màu nhấn, góc 48, tự vẽ (JS draw(pid…)); nhãn ô màu nhấn trên cạnh trên (JS pop(pid+'l'…))."""
    s = ('<svg width="1920" height="1080" viewBox="0 0 1920 1080" aria-hidden="true" style="position: absolute; left: 0; top: 0; overflow: visible">'
         '<rect id="%s" x="%g" y="%g" width="%g" height="%g" rx="%g" pathLength="1" fill="none" stroke="%s" stroke-width="6" '
         'style="stroke-dasharray: 1 2; stroke-dashoffset: 1"></rect></svg>') % (pid, x, y, w, h, T.RADIUS['radius-scope'], T.ACCENT)
    out = P(pid + 'w', 0, 0, s, anchor='TL', z=z)
    if text:
        out += P(pid + 'l', x + 60, y - 31, '<span data-onstroke="1" style="display: block">%s</span>' % box_label(text, label_size or T.size('body-min')), anchor='TL', z=7)
    return out


def goal_card(text_html, head='Mục tiêu', icon='flag', size=None):
    """Thẻ mục tiêu (thứ của doanh nghiệp): viền 6 px màu nhấn, góc 32, icon bộ màu nhấn, nhãn ink-45.
    size: cỡ chữ cả nhãn lẫn câu (mặc định nhãn body-min 32, câu card-text 34); tăng khi camera sẽ lùi ra."""
    hs, ts = (size, size) if size else (T.size('body-min'), T.size('card-text'))
    return ('<div style="display: flex; align-items: center; gap: 22px; box-sizing: border-box; border: 6px solid %s; border-radius: %dpx; background: %s; '
            'padding: 22px 32px 24px 26px">%s<div><div style="font-size: %dpx; font-weight: 600; color: %s">%s</div>'
            '<div style="font-size: %dpx; font-weight: 600; line-height: 1.2; white-space: nowrap">%s</div></div></div>') % (
        T.ACCENT, T.RADIUS['radius-goal'], T.CARD, ico(icon, 72, 'accent'), hs, T.INK45, head, ts, text_html)


def status(i, pre='s', dot_r=16, size=44):
    """Đầu phải thẻ bước: chấm AI nhỏ khi đang làm, dấu tích khi xong (JS doneAt(pre, i, t, lúc))."""
    return ('<span style="position: relative; display: block; width: %dpx; height: %dpx; flex: none">'
            '<span id="%sd%d" style="position: absolute; left: %gpx; top: %gpx"><span id="%sd%d_b" style="display: block">%s</span></span>'
            '<span id="%stk%d" style="position: absolute; left: 0; top: 0">%s</span></span>') % (
        size, size, pre, i, (size - 2 * dot_r) / 2, (size - 2 * dot_r) / 2, pre, i, dot_svg(dot_r, '%sd%dg' % (pre, i)), pre, i, tick(size))


def two_words(pid, a, b, extra=''):
    """Hai trạng thái của một dòng chữ ở cùng chỗ (JS swapWords(pid, t, lúc)): 'Soạn 12 email' → 'Đã soạn 12 email'."""
    return ('<span style="position: relative; display: block; height: 1.25em%s">'
            '<span id="%sa" style="position: absolute; left: 0; top: 0; white-space: nowrap">%s</span>'
            '<span id="%sb" style="position: absolute; left: 0; top: 0; white-space: nowrap; opacity: 0">%s</span></span>') % (extra, pid, a, pid, b)


def step_card(i, icon, doing, done, w=500, pre='s', size=None):
    """Thẻ bước trong luồng việc: 500 × 112, góc 28, icon bộ xanh 56, chữ body-min (32 px) 600; size khi camera sẽ lùi ra.
    JS: wipe(pre+'c'+i, …) vào; $(pre+'ac'+i).style.opacity viền đang làm; swapWords(pre+'w'+i, …); doneAt(pre, i, …)."""
    return ('<div id="%sc%d" style="position: relative; width: %dpx; height: 112px; box-sizing: border-box; border: 3px solid %s; border-radius: %dpx; background: %s; '
            'display: flex; align-items: center; gap: 20px; padding: 0 26px; font-size: %dpx; font-weight: 600">'
            '<span id="%sti%d" style="display: block; flex: none">%s</span><span style="flex: 1">%s</span>%s'
            '<span id="%sac%d" style="position: absolute; inset: -3px; border: 3px solid %s; border-radius: %dpx; pointer-events: none; opacity: 0"></span></div>') % (
        pre, i, w, T.LINE, T.RADIUS['radius-step'], T.CARD, size or T.size('body-min'), pre, i, ico(icon, 56, 'blue'), two_words('%sw%d' % (pre, i), doing, done),
        status(i, pre), pre, i, T.ACCENT, T.RADIUS['radius-step'])


def result_node(pid, text, grown_w, size=None):
    """Kết quả: nút tròn có chấm AI → dấu tích → nở thành viên thuốc (JS resultAt(pid, t, lúc, grown_w) trong scene)."""
    return ('<div id="%sw" style="position: relative; width: 84px; height: 84px; box-sizing: border-box; border: 3px solid %s; border-radius: 42px; background: %s; overflow: hidden">'
            '<span id="%sd" style="position: absolute; left: 21px; top: 21px"><span id="%sd_b" style="display: block">%s</span></span>'
            '<span id="%stk" style="position: absolute; left: 18px; top: 18px">%s</span>'
            '<span id="%st" style="position: absolute; left: 82px; top: %dpx; font-size: %dpx; font-weight: 600; white-space: nowrap; opacity: 0">%s</span>'
            '<span id="%sac" style="position: absolute; inset: -3px; border: 6px solid %s; border-radius: 42px; opacity: 0"></span></div>') % (
        pid, T.LINE, T.CARD, pid, pid, dot_svg(18, pid + 'dg'), pid, tick(42), pid, 19 - ((size or T.size('body-min')) - 32) // 2, size or T.size('body-min'), text, pid, T.ACCENT)


RESULT_JS = r"""
// kết quả của luồng việc: chấm → dấu tích → nút nở thành viên thuốc → chữ quét vào → viền màu nhấn
function resultAt(pid,t,a,w){const d=$(pid+'d');d.style.opacity=1-io(pr(t,a,0.15));breathe(pid+'d',t);tickAt(pid+'tk',t,a+0.04);
  $(pid+'w').style.width=lerp(84,w,eo(pr(t,a+0.07,0.35)))+'px';wipe(pid+'t',t,a+0.21,0.3,10);$(pid+'ac').style.opacity=io(pr(t,a+0.25,0.3));}
"""


# ---------------------------------------------------------------- nút, hình, khung
def node(icon, text=None, size=112, state='normal', n=None, cs='blue'):
    """Nút năng lực: vòng trắng, icon bộ xanh bằng nửa nút (không dưới icon-min 48 px), tên dưới nút, số ở góc. state: normal, current, dim, future.
    Nút là vật chính của khung (đứng một mình) thì icon từ icon-key-min: nút từ 176 px, bọc data-icon-chinh="1"."""
    bd = {'normal': '3px solid %s' % T.LINE, 'current': '6px solid %s' % T.ACCENT, 'dim': '3px solid %s' % T.LINE, 'future': '3px dashed %s' % T.LINE}[state]
    op = T.OPACITY['opacity-dim'] if state in ('dim', 'future') else 1
    badge = ('<span style="position: absolute; left: -6px; top: -6px">%s</span>' % num(n, int(size * 0.34), 'done', int(size * 0.17))) if n is not None else ''
    lab = ('<div style="position: absolute; left: 50%%; top: %dpx; transform: translateX(-50%%); font-size: %dpx; font-weight: 600; white-space: nowrap; color: %s">%s</div>'
           % (size + 10, max(T.size('caption-icon'), int(size * 0.24)), T.INK45 if op < 1 else T.INK, text)) if text else ''
    return ('<div style="position: relative; width: %dpx; height: %dpx; box-sizing: border-box; border: %s; border-radius: 50%%; background: %s; display: flex; '
            'align-items: center; justify-content: center">%s%s%s</div>') % (size, size, bd, T.CARD, ico(icon, max(T.ICON_MIN, int(size * 0.5)), cs, op), badge, lab)


SHAPES = json.load(open(os.path.join(HERE, 'shapes.json'), encoding='utf-8'))


def m3(kind, w, h, fill=None, stroke=None, sw=0, dash=False, extra=''):
    """Hình M3: circle, pill, cookie4, cookie8, flower. Đang tới tô màu nhấn; đã qua viền line; chưa tới nét đứt."""
    st = 'fill="%s"' % (fill or T.ACCENT)
    if stroke:
        st += ' stroke="%s" stroke-width="%s" vector-effect="non-scaling-stroke" stroke-linejoin="round"' % (stroke, sw)
        if dash:
            st += ' stroke-dasharray="16 11" stroke-linecap="round"'
    if kind == 'pill':
        return ('<svg width="%d" height="%d" viewBox="-2 -2 %d %d" aria-hidden="true" style="display: block; overflow: visible%s">'
                '<rect x="0" y="0" width="%d" height="%d" rx="%d" %s></rect></svg>') % (w, h, w + 4, h + 4, extra, w, h, h // 2, st)
    return ('<svg width="%d" height="%d" viewBox="-1 -1 102 102" preserveAspectRatio="none" aria-hidden="true" style="display: block; overflow: visible%s">'
            '<path d="%s" %s></path></svg>') % (w, h, extra, SHAPES[kind], st)


def section(n, name, shape='cookie8'):
    """Khung chuyển mục: nền màu nhấn cả khung, hình M3 trắng có số phần, nhãn "Phần N", tên phần 84 px đậm 700.
    JS gợi ý: pop('scshape', t, 0.2); textA('scpill', t, 0.45); textC('sctitle', t, 0.6)."""
    out = P('scbg', 0, 0, '<div style="width: 1920px; height: 1080px; background: %s"></div>' % T.ACCENT, anchor='TL', z=0)
    shp = ('<div style="position: relative; width: 380px; height: 380px">%s<div style="position: absolute; inset: 0; display: flex; align-items: center; '
           'justify-content: center; %s; font-size: 220px; padding-bottom: 20px">%d</div></div>') % (m3(shape, 380, 380, T.CARD), T.TITLE, n)
    out += P('scshape', 430, 540, shp, z=2)
    out += P('scpill', 720, 400, pill('Phần %d' % n, T.size('label'), T.ACCENT_STRONG, 'transparent'), anchor='TL', z=2)
    out += P('sctitle', 720, 480, '<div data-chinh="1" style="width: 1000px">%s</div>' % chu_lon(line_c('sctitle', name), 84, weight=700), anchor='TL', z=2)
    return out


def code_window(fname, lines, w=820, lid='cl'):
    """Cửa sổ code: nền mực, ba chấm và tên file, số dòng mờ, JetBrains Mono token code (32 px, dòng 54 px), tắt ký tự ghép.
    lines: danh sách html mỗi dòng (dùng kw/st/cm/fn/tx). Dòng i có id lid+i: JS wipe hoặc vin theo dòng (không gõ từng ký tự)."""
    LH = int(round(float(T.TYPE['code']['lineHeight'].replace('px', ''))))
    ll = ''.join(('<div id="%s%d" style="display: flex; height: %dpx; align-items: center"><span style="width: 60px; text-align: right; color: rgba(254, 255, 254, 0.35); '
                  'flex: none; margin-right: 22px">%d</span><span style="display: block; white-space: pre">%s</span></div>') % (lid, n, LH, n + 1, l) for n, l in enumerate(lines))
    bar = ('<div style="height: 64px; display: flex; align-items: center; gap: 8px; padding-left: 22px; border-bottom: 3px solid rgba(254, 255, 254, 0.12)">%s'
           '<span style="margin-left: 12px; font-size: %dpx; color: rgba(254, 255, 254, 0.7)">%s</span></div>') % (
        ''.join('<span style="width: 12px; height: 12px; border-radius: 50%; background: rgba(254, 255, 254, 0.3); display: block"></span>' for _ in range(3)), T.size('body-min'), fname)
    return ('<div style="width: %dpx; box-sizing: border-box; border-radius: %dpx; background: %s; overflow: hidden">%s'
            '<div style="padding: 18px 0 22px; font-family: %s; font-weight: 500; font-size: %dpx; font-variant-ligatures: none; font-feature-settings: \'liga\' 0, \'calt\' 0">%s</div></div>'
            ) % (w, T.RADIUS['radius-step'], T.C['code-bg'], bar, T.MONO, T.size('code'), ll)


def _span(c, x, w=500):
    return '<span style="color: %s; font-weight: %d">%s</span>' % (c, w, x)


kw = lambda x: _span(T.PRIMARY_LIGHT, x)            # từ khóa
st = lambda x: _span(T.C['green'], x)              # chuỗi
cm = lambda x: _span('rgba(254, 255, 254, 0.45)', x)   # chú thích
fn = lambda x: _span(T.CARD, x, 700)               # tên hàm
tx = lambda x: _span('rgba(254, 255, 254, 0.92)', x)   # chữ thường


def reading_page(pid, w=420, h=330, rows=(92, 80, 86, 64, 88, 72)):
    """Trang có dòng chữ + dải đọc (hiệu ứng đọc dùng chung): JS readBand(pid+'_band', t, lúc, dài, tới)."""
    rr = ''.join('<span style="display: block; height: 16px; width: %d%%; border-radius: 999px; background: %s"></span>' % (x, T.INK14) for x in rows)
    band = ('<div id="%s_band" style="position: absolute; left: 0; right: 0; height: %dpx; top: -%dpx; opacity: 0; '
            'background: linear-gradient(%s, %s, %s)"></div>') % (pid, h // 3, h // 3, T.rgba(T.PRIMARY, 0), T.rgba(T.PRIMARY, 0.22), T.rgba(T.PRIMARY, 0))
    return ('<div style="position: relative; width: %dpx; height: %dpx; box-sizing: border-box; border: 3px solid %s; border-radius: 30px; background: %s; overflow: hidden; '
            'padding: 40px 38px"><div style="display: flex; flex-direction: column; gap: 26px">%s</div>%s</div>') % (w, h, T.LINE, T.CARD, rr, band)


def img_card(src, w, h, cid=None):
    """Ảnh minh họa kiểu A trong thẻ: viền line 3 px, bo theo thẻ, ảnh tràn hết phần dành cho nó. src: đường dẫn file."""
    i = ' id="%s"' % cid if cid else ''
    return ('<div%s style="width: %dpx; height: %dpx; box-sizing: border-box; border: 3px solid %s; border-radius: 30px; overflow: hidden; background: %s">'
            '<img src="file://%s" alt="" style="display: block; width: 100%%; height: 100%%; object-fit: cover"></div>') % (i, w, h, T.LINE, T.CARD, os.path.abspath(src))


# ---------------------------------------------------------------- nhân vật (file lấy từ design system, xem assets/characters/README.md)
BULBS = {'F01b': (0.595, 0.129), 'F37b': (0.371, 0.121), 'F01a': (0.5, 0.129), 'F52a_alt': (0.466, 0.127), 'F52b': (0.53, 0.128),
         'F54': (0.645, 0.146), 'F37a': (0.39, 0.115), 'F52a': (0.466, 0.124), 'F05': (0.612, 0.125), 'hero-t': (0.478, 0.112),
         # 15 dáng chốt 30/11 (AD duyệt), khung 2048 vuông, bóng đèn 212 px: cùng w thì to hơn hero-t khoảng 7%.
         'pose-02-chi-phai': (0.423, 0.166),
         'pose-03-chi-trai': (0.56, 0.182),
         'pose-04-moi-xem': (0.501, 0.21),
         'pose-05-hoi': (0.498, 0.188),
         'pose-06-suy-ngam': (0.491, 0.141),
         'pose-07-khoan-da': (0.457, 0.171),
         'pose-08-y-tuong': (0.487, 0.225),
         'pose-09-dua-checklist': (0.47, 0.164),
         'pose-10-tich-checklist': (0.441, 0.169),
         'pose-11-giao-nhiem-vu': (0.448, 0.207),
         'pose-12-an-mung': (0.46, 0.228),
         'pose-13-dong-y': (0.459, 0.165),
         'pose-14-lo-ngai': (0.479, 0.163),
         'pose-15-bay-len': (0.481, 0.171),
         'pose-16-lang-nghe': (0.522, 0.157)}


def character(fname):
    p = os.path.join(CHARACTERS, fname)
    if not os.path.exists(p):
        raise FileNotFoundError('Chưa có %s trong assets/characters. Lấy từ design system theo assets/characters/README.md.' % fname)
    return p


def mascot(mid, pose_a='hero-t', pose_b=None, w=420, z=6):
    """Mascot (robot bay có bóng đèn): một phần tử di chuyển, tư thế b chồng lên (đổi ở swap), quầng sáng bóng đèn theo lời nói.
    JS: mascotAt(mid, t, x, y, {a: lúc chui lên, speak: [[a, b]…], swap, nod, sink, dir}). Không đặt mascot trên nền xanh dương."""
    sa = character('mascot-%s.png' % pose_a)
    sb = character('mascot-%s.png' % pose_b) if pose_b else sa
    bx, by = BULBS.get(pose_a, BULBS['hero-t'])
    bx2, by2 = BULBS.get(pose_b, (bx, by)) if pose_b else (bx, by)
    # data-che: quầng sáng cố ý đè lên đầu mascot. data-dx/dy: quầng dời sang bóng đèn của dáng b lúc swap.
    glow = ('<div id="%sg" data-che="1" data-dx="%g" data-dy="%g" style="pointer-events: none; position: absolute; left: %gpx; top: %gpx; width: %gpx; height: %gpx; margin: -%gpx 0 0 -%gpx; border-radius: 50%%; '
            'background: radial-gradient(rgba(255,214,77,0.85), rgba(255,214,77,0) 68%%); opacity: 0"></div>') % (
        mid, (bx2 - bx) * w, (by2 - by) * w, bx * w, by * w, w * 0.34, w * 0.34, w * 0.17, w * 0.17)
    html = ('<div data-tran="1" style="position: relative; width: %dpx; height: %dpx">'
            '<img id="%sa" src="file://%s" alt="" style="position: absolute; left: 0; top: 0; width: %dpx">'
            '<img id="%sb" src="file://%s" alt="" style="position: absolute; left: 0; top: 0; width: %dpx; opacity: 0">%s</div>') % (w, w, mid, sa, w, mid, sb, w, glow)
    return M(mid, html, z=z)


# Rig lưới cho chân dung style B: mốc mặt trong khung 1024 × 1536 (năm chân dung style B chung một khuôn mặt nên chung mốc).
# Bộ chân dung khác (vd chân dung tạo bằng AI) thì đo mốc một lần rồi truyền rig=… cho nguoi().
RIG_B = {'W': 1024, 'H': 1536, 'cx': 512, 'pivot': [512, 990], 'neck': [930, 1060], 'face': [504, 690, 330, 330],
         'eyes': [[392, 620], [616, 621]], 're': 30, 'brows': [[385, 507], [618, 507]], 'bw': 80, 'bh': 46,
         'yawPx': 40, 'pitchPx': 26, 'browPx': 20, 'headYaw': 7}


def nguoi(u, src, w=300, rig=RIG_B, pad=(0.14, 0.08), name=None):
    """Người diễn được bằng rig lưới (giống Puppet tool): ảnh src (SVG hay PNG) rộng w px, cao theo tỉ lệ rig.
    Canvas rộng hơn ảnh (pad) để đầu nghiêng không bị cắt; phần tử cỡ w × h như một <img>, gốc ở góc trên trái của ảnh.
    JS: act(u, t, [[kiểu, lúc, {dir, giu}]…], {ph, blink}); kiểu: gat, gat2, lac, nghieng, nhin, ngac, chop, nguoi.
    Lúc đứng yên tự thở và chớp mắt thưa. Ảnh nhúng thẳng vào trang nên không cần preload."""
    import base64
    mime = 'image/svg+xml' if src.endswith('.svg') else 'image/png'
    data = 'data:%s;base64,%s' % (mime, base64.b64encode(open(src, 'rb').read()).decode())
    h = w * rig['H'] / rig['W']
    px, pt = pad
    cw, ch = w * (1 + 2 * px), h * (1 + pt)
    box = [-px * rig['W'], -pt * rig['H'], rig['W'] * (1 + 2 * px), rig['H'] * (1 + pt)]
    return ('<div data-nguoi="%s" data-tran="1" style="position: relative; width: %gpx; height: %gpx">'
            '<img id="%s_tx" src="%s" alt="" style="position: absolute; width: 1px; height: 1px; opacity: 0">'
            '<canvas id="%s_cv" width="%d" height="%d" data-rig=\'%s\' style="position: absolute; left: %gpx; top: %gpx; width: %gpx; height: %gpx"></canvas></div>'
            ) % (name or u, w, h, u, data, u, round(cw * 2), round(ch * 2), json.dumps(dict(rig, box=box)), -px * w, -pt * h, cw, ch)


def ceo(u, name='ceo', w=300):
    """CEO hoặc người trong thẻ chân dung (style B), diễn bằng rig lưới (kit 0.5.0, thay rig cắt ở cằm).
    Đặt bằng P(...). JS: act(u, t, beats) cho nhịp diễn; rig(u, t, {tilt, nod, shake, lean}) vẫn chạy cho cảnh dựng trước 0.5.0."""
    return nguoi(u, character('portrait-%s.svg' % name), w, RIG_B, name=name)


# ---------------------------------------------------------------- năm hình AD duyệt 04/11 trên prototype (design system: GiaDinh,
# DanhDauLoi, KiemChung, TrucNangLuc, CuaCuon). Cảnh mẫu: examples/hinh-moi.
def gia_dinh(pid, html, size=32):
    """Ô giả định (GiaDinh, nhịp 4): dòng chữ trong ô viền nét đứt ink-45, nhãn "Giả định" nằm trên cạnh trên, nền card cắt nét viền.
    Đặt trong thẻ nền card. JS: giaDinh(pid, t, lúc) (viền quét vào, nhãn nảy). Im lặng (từ điển âm thanh)."""
    return ('<div id="%s" style="position: relative; margin-top: 44px">'
            '<div id="%s_box" style="position: absolute; inset: -16px -20px; border: 3px dashed %s; border-radius: 20px; opacity: 0"></div>'
            '<div id="%s_l" style="position: absolute; left: 0; top: -42px; background: %s; padding: 0 10px; font-size: 32px; font-weight: 600; '
            'color: %s; white-space: nowrap; opacity: 0">Giả định</div>'
            '<div style="position: relative; font-size: %dpx; font-weight: 600">%s</div></div>') % (pid, pid, T.INK45, pid, T.CARD, T.INK70, size, html)


def danh_dau_loi(pid, gia_tri, ly_do, nhan=None, w=120, h=66, cs='blue'):
    """Chỗ AI có thể sai (DanhDauLoi, nhịp 4): vòng mực đậm 4 px tự vẽ quanh `gia_tri`, icon warning 48 px nảy bên cạnh, dòng lý do
    32 px ink-70 bên dưới. `nhan`: chữ đứng trước giá trị trên cùng dòng. w, h: cỡ vòng. cs: bộ màu icon (blue khi lỗi nằm trong sản
    phẩm của AI, 'accent' khi nằm trong tài liệu của doanh nghiệp). Không màu riêng cho lỗi.
    JS: danhDauLoi(pid, t, lúc); tiếng 'loi' cùng lúc."""
    ring = ('<svg width="%d" height="%d" viewBox="0 0 120 66" preserveAspectRatio="none" aria-hidden="true" style="position: absolute; left: 50%%; top: 50%%; '
            'margin: %gpx 0 0 %gpx; overflow: visible"><path id="%s_v" d="M60 4 C97 3 117 15 116 33 C115 52 93 63 60 62 C26 61 4 52 4 33 C4 15 26 5 66 6" '
            'pathLength="1" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round" vector-effect="non-scaling-stroke" '
            'style="stroke-dasharray: 1 2; stroke-dashoffset: 1"></path></svg>') % (w, h, -h / 2, -w / 2, pid, T.INK)
    lead = '<span style="white-space: nowrap">%s</span>' % nhan if nhan else ''
    return ('<div id="%s"><div style="display: flex; align-items: center; gap: 14px; font-size: 32px; font-weight: 600">%s'
            '<span style="position: relative; display: inline-block; padding: 0 12px; margin-left: %dpx; white-space: nowrap">%s%s</span>'
            '<span id="%s_i" style="display: block; margin-left: 18px; opacity: 0">%s</span></div>'
            '<div id="%s_ly" style="font-size: 32px; font-weight: 500; color: %s; margin-top: 6px; white-space: nowrap; opacity: 0">%s</div></div>') % (
        pid, lead, 10 if nhan else 0, gia_tri, ring, pid, ico('warning', T.ICON_MIN, cs), pid, T.INK70, ly_do)


def dau_dong(pid, size=76):
    """Dấu tích đóng lên góc thẻ khi người kiểm chứng xong (KiemChung, nhịp 4). Đặt bằng P ở góc trên phải của thẻ kết quả.
    JS: kiemChung(t, {…, dau: pid}) hoặc tickAt(pid, t, lúc); tiếng 'dau_tich'."""
    return '<span id="%s" style="display: block; opacity: 0">%s</span>' % (pid, tick(size))


CC_W, CC_BOX, CC_H = 170, 40, 200          # khung cửa cuốn: rộng, hộp cuốn, cao (tấm cửa cao CC_H − CC_BOX)


def cua_cuon(pid, ket=False):
    """Khung cửa cuốn (CuaCuon, nhịp phán đoán) 170 × 200: hộp cuốn ink-45, hai ray, tấm cửa card có nan line, thanh đáy ink-45.
    ket=True: thêm lớp nét đứt để chuyển sang khi cửa kẹt. Đặt bằng P(pid, x − 85, y_trên, …, anchor='TL').
    JS: cuaCuonMo(pid, t, lúc) (tiếng 'cua_cuon_mo'), cuaCuonKet(pid, t, lúc) (tiếng 'cua_cuon_ket')."""
    rail = '<div style="position: absolute; left: %dpx; top: %dpx; width: 10px; height: %dpx; border-radius: 5px; background: %s"></div>'
    rails = rail % (8, CC_BOX - 6, CC_H - CC_BOX + 6, T.INK45) + rail % (CC_W - 18, CC_BOX - 6, CC_H - CC_BOX + 6, T.INK45)
    sh = ('<div id="%s_s" style="position: absolute; inset: 0; box-sizing: border-box; border-bottom: 10px solid %s; border-radius: 0 0 6px 6px; '
          'background: repeating-linear-gradient(180deg, %s 0 17px, %s 17px 20px)"></div>') % (pid, T.INK45, T.CARD, T.LINE)
    dash = ('<div id="%s_d" style="position: absolute; inset: 0; box-sizing: border-box; border: 3px dashed %s; border-radius: 0 0 8px 8px; background: %s; '
            'opacity: 0"></div>' % (pid, T.INK45, T.CARD)) if ket else ''
    clip = ('<div id="%s_c" style="position: absolute; left: 18px; top: %dpx; width: %dpx; height: %dpx; overflow: hidden">%s%s</div>'
            % (pid, CC_BOX, CC_W - 36, CC_H - CC_BOX, sh, dash))
    box = '<div style="position: absolute; left: 0; top: 0; width: %dpx; height: %dpx; border-radius: 12px; background: %s; z-index: 2"></div>' % (CC_W, CC_BOX, T.INK45)
    return '<div style="position: relative; width: %dpx; height: %dpx">%s%s%s</div>' % (CC_W, CC_H, rails, clip, box)


def cong_ten(pid, ten, tich=False):
    """Tên mục trên hộp cuốn: 34 px 700, ink-45, sang ink khi giọng đọc tới (JS congTen(pid, t, lúc)); tich=True thêm dấu tích 44 px
    cạnh tên khi qua được (tiếng 'dau_tich' −3 dB nếu là CEO xác nhận). Đặt bằng P ở (x cửa, mép trên cửa − 48)."""
    tk = '<span id="%s_tk" style="display: block; opacity: 0">%s</span>' % (pid, tick(44)) if tich else ''
    return ('<div style="display: flex; align-items: center; gap: 12px"><span id="%s_t" style="font-size: 34px; font-weight: 700; color: %s; white-space: nowrap">%s</span>%s</div>'
            % (pid, T.INK45, ten, tk))


def pill_dut(text, pid=None):
    """Pill nét đứt ink-45 nói lý do chưa qua ("Thiếu dữ liệu")."""
    i = ' id="%s"' % pid if pid else ''
    return ('<span%s style="display: inline-flex; box-sizing: border-box; border: 3px dashed %s; border-radius: 999px; padding: 8px 24px 10px; '
            'font-size: 32px; font-weight: 600; color: %s; white-space: nowrap; background: %s">%s</span>') % (i, T.INK45, T.INK70, T.CARD, text)


def cong_chu(pid, html, ly_do=None):
    """Chữ của mục dưới chân cửa (từ khóa, 32 px 600 ink-70, rộng tối đa 280 px); ly_do: pill nét đứt khi cửa kẹt.
    Đặt bằng P(pid, x cửa − 140, mép dưới cửa + 16, …, anchor='TL'). JS: congChu(pid, t, lúc)."""
    extra = '<div id="%s_ly" style="margin-top: 14px; opacity: 0">%s</div>' % (pid, pill_dut(ly_do)) if ly_do else ''
    return ('<div style="width: 280px; text-align: center; display: flex; flex-direction: column; align-items: center">'
            '<div id="%s_x" style="font-size: 32px; font-weight: 600; line-height: 1.3; color: %s; opacity: 0">%s</div>%s</div>') % (pid, T.INK70, html, extra)


def nut(pid, icon, ten, so, size=104):
    """Nút năng lực có id để đổi trạng thái: vòng màu nhấn pid_r (đang được nói tới), phần mờ lùi pid_f (icon, số, chữ; viền giữ).
    Số trong ô là ký hiệu (data-ky-hieu, không tính cỡ chữ). Dùng với truc()/trucAt."""
    d = int(size * 0.34)
    badge = ('<svg data-ky-hieu="1" width="%d" height="%d" viewBox="0 0 %d %d" aria-hidden="true" style="position: absolute; left: -6px; top: -6px; overflow: visible">'
             '<circle cx="%g" cy="%g" r="%g" fill="%s" stroke="%s" stroke-width="3"></circle><text x="%g" y="%g" text-anchor="middle" dominant-baseline="central" '
             'font-size="%d" font-weight="700" fill="%s" font-family="Wix Madefor Display">%d</text></svg>') % (
        d, d, d, d, d / 2, d / 2, d / 2 - 1.5, T.CARD, T.LINE, d / 2, d / 2 + 1, int(size * 0.17), T.INK, so)
    lab = ('<div style="position: absolute; left: 50%%; top: %dpx; transform: translateX(-50%%); font-size: %dpx; font-weight: 600; white-space: nowrap">%s</div>'
           % (size + 10, T.size('caption-icon'), ten))
    ring = '<span id="%s_r" style="position: absolute; inset: -3px; border: 6px solid %s; border-radius: 50%%; opacity: 0"></span>' % (pid, T.ACCENT)
    return ('<div style="position: relative; width: %dpx; height: %dpx; box-sizing: border-box; border: 3px solid %s; border-radius: 50%%; background: %s">'
            '%s<div id="%s_f" style="position: absolute; inset: 0"><div style="position: absolute; inset: 0; display: flex; align-items: center; '
            'justify-content: center">%s</div>%s%s</div></div>') % (size, size, T.LINE, T.CARD, ring, pid, ico(icon, max(T.ICON_MIN, int(size * 0.5)), 'blue'), badge, lab)


def truc(pid, doan, y, nhan, z=3):
    """Trục "Từ hiểu đến hành động" (TrucNangLuc, nhịp 3): nét 8 px line qua các đoạn doan=[(x0, x1)…], mũi tên ở cuối, nhãn đoạn
    36 px dưới trục (ink-45 → ink khi giọng tới), đoạn đang nói tới vẽ lại bằng màu nhấn. Gồm cả chấm dữ liệu pid_cm.
    JS: trucAt(pid, t, {chay: lúc chấm chạy, doan: [lúc từng đoạn], nhom: [[id nút của đoạn]…], het: lúc thôi tô}); tiếng 'chuyen_chang'
    lúc chấm chạy; đoạn, nhãn và vòng đổi im lặng."""
    x0, x1 = doan[0][0], doan[-1][1]
    segs = ''.join('<path id="%s_sg%d" d="M%d %d H%d" pathLength="1" fill="none" stroke="%s" stroke-width="8" stroke-linecap="round" '
                   'style="stroke-dasharray: 1 2; stroke-dashoffset: 1"></path>' % (pid, i, a, y, b, T.ACCENT) for i, (a, b) in enumerate(doan))
    axis = ('<path id="%s_ax" d="M%d %d H%d" pathLength="1" fill="none" stroke="%s" stroke-width="8" stroke-linecap="round" style="stroke-dasharray: 1 2; '
            'stroke-dashoffset: 1"></path><path id="%s_ah" d="M%d %d L%d %d L%d %d" pathLength="1" fill="none" stroke="%s" stroke-width="8" stroke-linecap="round" '
            'stroke-linejoin="round" style="stroke-dasharray: 1 2; stroke-dashoffset: 1"></path>') % (
        pid, x0, y, x1 + 22, T.LINE, pid, x1 + 4, y - 22, x1 + 30, y, x1 + 4, y + 22, T.LINE)
    out = svg_layer(axis + segs, pid + '_svg', z)
    for i, ((a, b), lab) in enumerate(zip(doan, nhan)):
        out += P(pid + '_l%d' % i, (a + b) / 2, y + 50, '<span id="%s_lt%d" style="font-size: 36px; font-weight: 700; color: %s; white-space: nowrap">%s</span>'
                 % (pid, i, T.INK45, lab), z=z + 1)
    return out + comet(pid + '_cm', 11, z=z + 3)

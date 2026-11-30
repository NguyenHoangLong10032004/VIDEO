"""Tokens của design system "AI for CEO" (bản sao ở tokens.json; bản chính: https://claude.ai/artifact/34T9ZxUf3dyARfMqakJZhL).

Đọc giá trị ở đây, không gõ mã màu hay cỡ chữ vào cảnh. Màu nhấn của bài đặt một lần cho cả phim: use_accent('green')."""
import json, os, re
from . import HERE, FONTS

_D = json.load(open(os.path.join(HERE, 'tokens.json'), encoding='utf-8'))


def _resolve(tokens):
    raw = {t['name']: t['value'] for t in tokens}
    out = {}
    for k, v in raw.items():
        seen = 0
        while isinstance(v, str) and v.startswith('{') and v.endswith('}') and seen < 5:
            v = raw[v[1:-1]]
            seen += 1
        out[k] = v
    return out


C = _resolve(_D['color']['tokens'])                      # màu: C['ground'], C['ink-45'] …
TYPE = {s['name']: s for g in _D['type']['groups'] for s in g['styles']}
FAMILY = _D['type']['families']


def _px(v):
    m = re.match(r'^\s*(-?[\d.]+)\s*(px|s)?\s*$', str(v))
    return float(m.group(1)) if m else v


SPACE = {t['name']: _px(t['value']) for t in _D['spacing']['tokens']}
RADIUS = {t['name']: _px(t['value']) for t in _D['radius']['tokens']}
STROKE = {t['name']: _px(t['value']) for t in _D['stroke']['tokens']}
LAYOUT = {t['name']: _px(t['value']) for t in _D['layout']['tokens']}
TIME = {t['name']: _px(t['value']) for t in _D['timing']['tokens']}
EASE = {t['name']: tuple(float(x) for x in re.findall(r'[\d.]+', t['value'])) for t in _D['easing']['tokens']}
OPACITY = {t['name']: float(t['value']) for t in _D['opacity']['tokens']}
# lò xo chuẩn (04/11): tên → (chu kỳ giây, mức quá đà 0–1)
SPRING = {t['name'].replace('spring-', ''): (float(re.findall(r'[\d.]+', t['value'])[0]), float(re.findall(r'[\d.]+', t['value'])[1]) / 100)
          for t in _D.get('spring', {}).get('tokens', [])}
ICON_MIN, ICON_KEY_MIN = int(LAYOUT['icon-min']), int(LAYOUT['icon-key-min'])     # cỡ icon hai tầng (04/11): mọi icon mang thông tin / icon chính

GROUND, CARD, INK, INK70, INK45, INK14, LINE = (C[k] for k in ('ground', 'card', 'ink', 'ink-70', 'ink-45', 'ink-14', 'line'))
PRIMARY, PRIMARY_LIGHT, PRIMARY_MID, PRIMARY_TINT = (C[k] for k in ('primary', 'primary-light', 'primary-mid', 'primary-tint'))
HIGHLIGHT = PRIMARY            # chữ được làm nổi luôn là primary (style guide 31/10; còn mở cho bài dùng màu nhấn khác)
SANS = "'Wix Madefor Display', 'Segoe UI', sans-serif"
# Một font cho cả video (luật brand 9/11/2026, AD: "dùng 1 font chữ cho toàn bộ Video"): chữ chính cũng là Wix Madefor Display.
# Độ đậm: tiêu đề 700; câu lớn, câu hỏi, câu chốt, câu ghi nhớ 600; nhãn và chip 600; chữ thường 500.
TITLE = "font-family: %s; font-weight: 700" % SANS          # tiêu đề nhóm, tên phần, số phần
DISPLAY = "font-family: %s; font-weight: 600" % SANS        # câu lớn, câu hỏi (bong bóng), câu chốt, câu cần nhớ
SERIF = DISPLAY            # tên cũ (trước 9/11 là Fraunces 400): cảnh cũ dùng T.SERIF vẫn chạy, giờ ra Wix Madefor Display 600
MONO = "'JetBrains Mono', ui-monospace, monospace"

# Màu nhấn theo bài: (bước sáng dùng tô, bước đậm dùng viền nhãn trên nền màu, bộ icon)
ACCENTS = {
    'blue': (C['primary-light'], C['primary'], 'blue'),
    'green': (C['green'], C['green-strong'], 'green'),
    'pink': (C['pink'], C['pink-strong'], 'pink'),
    'yellow': (C['yellow'], C['yellow-strong'], 'yellow'),
    'orange': (C['orange'], C['orange-strong'], 'orange'),
}
ACCENT_NAME = 'blue'
ACCENT, ACCENT_STRONG, ACCENT_ICONS = ACCENTS['blue']


def use_accent(name):
    """Đặt màu nhấn cho cả phim: blue (bài mẫu), green, pink, yellow, orange."""
    global ACCENT_NAME, ACCENT, ACCENT_STRONG, ACCENT_ICONS
    if name not in ACCENTS:
        raise ValueError('màu nhấn %r không có; chọn một trong %s' % (name, ', '.join(ACCENTS)))
    ACCENT_NAME = name
    ACCENT, ACCENT_STRONG, ACCENT_ICONS = ACCENTS[name]


def rgba(hex_, a):
    h = hex_.lstrip('#')
    return 'rgba(%d, %d, %d, %g)' % (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def css_vars():
    """Biến CSS cho trang cảnh: --ground, --ink-45 … và --accent theo bài."""
    v = dict(C)
    v['accent'], v['accent-strong'] = ACCENT, ACCENT_STRONG
    out = ''.join('--%s:%s;' % (k, val) for k, val in v.items())
    out += ''.join('--%s:%gpx;' % (k, val) for d in (SPACE, RADIUS, STROKE) for k, val in d.items())
    out += ''.join('--%s:%s;' % (k, _D_EASE[k]) for k in _D_EASE)
    return ':root{%s}' % out


_D_EASE = {t['name']: t['value'] for t in _D['easing']['tokens']}

_VI = 'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'
_EXT = ('U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,'
        'U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF')
_LAT = 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'


def fonts_css():
    """@font-face trỏ tới file font trong kit (trang cảnh mở bằng file://)."""
    u = lambda f: 'file://' + os.path.join(FONTS, f)
    out = "@font-face{font-family:'Wix Madefor Display';src:url('%s');font-weight:400 800}" % u('WixMadeforDisplay.ttf')
    for rng, tag in ((_VI, 'vietnamese'), (_EXT, 'latin-ext'), (_LAT, 'latin')):
        out += ("@font-face{font-family:'JetBrains Mono';font-style:normal;font-weight:500;src:url('%s') format('woff2');unicode-range:%s}"
                % (u('jetbrains-mono-%s-500-normal.woff2' % tag), rng))
    return out


def size(style):
    """Cỡ chữ (px) của một kiểu chữ trong design system: size('body-min') → 28."""
    return _px(TYPE[style]['fontSize'])

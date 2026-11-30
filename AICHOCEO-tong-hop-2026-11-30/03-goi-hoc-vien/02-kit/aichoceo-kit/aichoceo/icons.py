"""Bộ 43 icon hai tông (warning thêm 04/11) của khóa (lưới 48, thân tông sáng, chi tiết tông đậm của cùng một màu, không viền).

svg('flag', 72)            bộ xanh chính (thứ của AI)
svg('flag', 72, 'accent')  bộ màu nhấn của bài (thứ của doanh nghiệp)
svg('flag', 72, 'green')   một bộ cụ thể: blue, green, pink, yellow, orange
Danh sách tên: NAMES. Cả phim chỉ một đồng hồ ('schedule') và một lịch ('calendar_month')."""
import json, os
from . import HERE
from . import tokens as T

I = {k: [tuple(e) for e in v] for k, v in json.load(open(os.path.join(HERE, 'icons.json'), encoding='utf-8')).items()}
NAMES = sorted(I)
_uid = [0]


def colours(cs='blue'):
    if cs == 'accent':
        cs = T.ACCENT_ICONS
    if cs == 'white':                      # icon trắng trên nền màu nhấn (khung chuyển mục)
        return T.CARD, T.ACCENT_STRONG
    light, strong, _ = T.ACCENTS[cs]
    return light, strong


def _el(e, fill):
    k = e[0]
    if k == 'rect':
        x, y, w, h, r = e[2:7]
        t = ' transform="rotate(%g %g %g)"' % (e[7], e[8], e[9]) if len(e) > 7 else ''
        return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"%s></rect>' % (x, y, w, h, r, fill, t)
    if k == 'circle':
        return '<circle cx="%g" cy="%g" r="%g" fill="%s"></circle>' % (e[2], e[3], e[4], fill)
    if k == 'ellipse':
        return '<ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="%s"></ellipse>' % (e[2], e[3], e[4], e[5], fill)
    if k == 'path':
        return '<path d="%s" fill="%s"></path>' % (e[2], fill)
    if k == 'line':
        return '<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round" stroke-linejoin="round"></path>' % (e[2], fill, e[3])
    if k == 'round':
        return '<path d="%s" fill="%s" stroke="%s" stroke-width="%g" stroke-linejoin="round"></path>' % (e[2], fill, fill, e[3])
    raise ValueError(k)


def svg(name, size, cs='blue', opacity=1):
    if name not in I:
        raise KeyError('icon %r không có trong bộ; có: %s' % (name, ', '.join(NAMES)))
    L, S = colours(cs)
    pal = {'L': L, 'S': S}
    _uid[0] += 1
    body, cuts = '', ''
    for e in I[name]:
        if e[1] == 'X':
            cuts += _el(e, '#000')
        else:
            body += _el(e, pal[e[1]])
    if cuts:
        mid = 'ic%s%d' % (name[:3], _uid[0])
        body = ('<mask id="%s" maskUnits="userSpaceOnUse" x="0" y="0" width="48" height="48"><rect width="48" height="48" fill="#fff"></rect>%s</mask>'
                '<g mask="url(#%s)">%s</g>') % (mid, cuts, mid, body)
    op = '; opacity: %g' % opacity if opacity != 1 else ''
    return ('<svg data-icon="%s" width="%d" height="%d" viewBox="0 0 48 48" aria-hidden="true" style="display: block; flex-shrink: 0%s">%s</svg>'
            % (name, size, size, op, body))


def clock(pid, size, cs='accent'):
    """Đồng hồ chạy được: đúng hình icon 'schedule', hai kim tách nhóm (JS clockRun(pid, vòng))."""
    L, S = colours(cs)
    hand = '<path d="%s" fill="none" stroke="' + S + '" stroke-width="4.5" stroke-linecap="round"></path>'
    return ('<svg data-icon="schedule" width="%d" height="%d" viewBox="0 0 48 48" aria-hidden="true" style="display: block; flex-shrink: 0">'
            '<rect x="20" y="3" width="8" height="5" rx="2.5" fill="%s"></rect><rect x="22.5" y="6" width="3" height="4" rx="1" fill="%s"></rect>'
            '<circle cx="24" cy="27" r="17.5" fill="%s"></circle><g id="%s_m">%s</g><g id="%s_h">%s</g>'
            '<circle cx="24" cy="27" r="3" fill="%s"></circle></svg>') % (size, size, S, S, L, pid, hand % 'M24 27 V18', pid, hand % 'M24 27 L30.5 31.5', S)

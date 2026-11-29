"""Trang HTML của một cảnh: 1920 × 1080, lớp #world dưới camera, lớp #hud (vùng đầu) đứng yên, engine.js ở cuối.

P(...)  đặt một phần tử theo tâm (hoặc góc trên trái) trong toạ độ world; hud=True để nó thuộc vùng đầu.
M(...)  phần tử di chuyển: JS place(id, x, y, s, o) đặt tâm của nó.
page(body, js, cam, sl)  ghép thành trang hoàn chỉnh."""
import json, os
from . import HERE
from . import tokens as T

_ENGINE = None


def engine_js():
    global _ENGINE
    if _ENGINE is None:
        _ENGINE = open(os.path.join(HERE, 'engine.js'), encoding='utf-8').read()
    return _ENGINE


def P(pid, x, y, inner, cls='', anchor='C', z=None, hud=False, efskip=False):
    """Phần tử đặt sẵn. Hộp ngoài nhận mờ theo mép khung, hộp trong (id) nhận chuyển động.
    anchor 'C': (x, y) là tâm; 'TL': (x, y) là góc trên trái."""
    zz = ' z-index: %d;' % z if z is not None else ''
    ef = 'hud' if hud else 'ef'
    sk = ' efskip' if efskip else ''
    if anchor == 'C':
        return ('<div class="P %s%s" data-ef="%s" style="left: %spx; top: %spx;%s"><div class="C"><div id="%s" class="A %s">%s</div></div></div>'
                % (ef, sk, pid, x, y, zz, pid, cls, inner))
    return ('<div class="P %s%s" data-ef="%s" style="left: %spx; top: %spx;%s"><div id="%s" class="A %s" style="position: absolute; left: 0; top: 0">%s</div></div>'
            % (ef, sk, pid, x, y, zz, pid, cls, inner))


def M(pid, inner, z=None):
    """Phần tử di chuyển (không mờ theo mép): JS place() đặt tâm."""
    zz = ' z-index: %d;' % z if z is not None else ''
    return ('<div id="%s" class="P" style="left: 0; top: 0;%s"><div class="C"><div id="%s_i" class="A" style="opacity: 0">%s</div></div></div>'
            % (pid, zz, pid, inner))


def css(extra=''):
    return (T.fonts_css() + T.css_vars() +
            "html,body{margin:0;background:%s}"
            "#st{position:relative;width:1920px;height:1080px;overflow:hidden;background:%s;color:%s;font-family:%s;font-weight:500}"
            "#world{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0}"
            ".P{position:absolute;width:0;height:0}.C{position:absolute;left:0;top:0;transform:translate(-50%%,-50%%);width:max-content}"
            ".A{transform-origin:50%% 50%%}%s") % (T.GROUND, T.GROUND, T.INK, T.SANS, extra)


def tk_js():
    def rgb(h):
        h = h.lstrip('#')
        return [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    tk = {'ease': T.EASE, 'time': T.TIME, 'spring': T.SPRING, 'dim': T.OPACITY['opacity-dim'], 'accent': T.ACCENT, 'ink': T.INK, 'ink45': T.INK45,
          'rgb': {'ink': rgb(T.INK), 'primary': rgb(T.PRIMARY), 'ground': rgb(T.GROUND)}}
    return 'const TK=%s;' % json.dumps(tk)


def page(body, scene_js, cam, sl=None, extra_css='', preload=()):
    """cam: [{'t':0,'x':960,'y':540,'s':1}, {'t':2.1,'d':0.83,'x':..,'y':..,'s':..,'e':'a'}, …]
    sl: {'in': bool, 'out': bool, 'dur': giây} (do film.py đặt; None khi xem riêng cảnh).
    preload: đường dẫn ảnh dùng trong <image> của SVG, để engine chờ ảnh tải xong."""
    pre = ''.join('<img src="file://%s" alt="" style="position:absolute;width:1px;height:1px;opacity:0">' % p for p in preload)
    if 'class="gldot"' in body:
        from .shaders import dot_script
        pre += dot_script()
    js = '%s\nconst CAM=%s;\nconst SL=%s;\n%s\n%s' % (tk_js(), json.dumps(cam), json.dumps(sl), scene_js, engine_js())
    return ('<!doctype html><html lang="vi"><head><meta charset="utf-8"><style>%s</style></head><body><div id="st">%s<div id="world">%s</div></div>'
            '<script>%s</script></body></html>') % (css(extra_css), pre, body, js)

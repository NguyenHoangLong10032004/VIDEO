"""Chụp trang cảnh thành khung hình (Playwright + Chromium có sẵn), mã hóa H.264 bằng ffmpeg.

Motion blur (chỉ khi xuất final): góc màn trập 60°, 12 mẫu quanh t, trung bình; khung không có gì chuyển động thì giữ nguyên.
Máy thiếu RAM: chạy các tiến trình lần lượt, đừng chạy song song (Chromium crash khi ba tiến trình blur chạy cùng lúc).

Chế độ phần cứng (0.7.2+mac1, để thử trên Mac Apple Silicon). Không đặt biến nào thì kit chạy y như 0.7.2.
  AICHOCEO_GL        ''           Chromium tự chọn (mặc định; ở chế độ headless thường là vẽ bằng phần mềm)
                     metal        ANGLE trên Metal: vẽ và shader chạy trên GPU của Mac
                     angle        ANGLE, để Chromium tự chọn backend
                     swiftshader  ép vẽ bằng phần mềm (để so)
  AICHOCEO_HEADLESS  shell        trình headless gọn của Playwright (mặc định)
                     new          Chromium đầy đủ ở chế độ headless mới (channel="chromium")
  AICHOCEO_CAP       jpeg         chụp JPEG chất lượng 95 (mặc định)
                     png-fast     chụp PNG qua CDP với optimizeForSpeed (không mất chất lượng, mã hóa ảnh nhanh hơn)
                     jpeg-fast    chụp JPEG 95 qua CDP với optimizeForSpeed
  AICHOCEO_MB_BACKEND numpy       cộng 12 mẫu blur bằng numpy trên CPU (mặc định)
                     mlx          cộng trên GPU bằng MLX (pip install mlx; chỉ Apple Silicon)
  AICHOCEO_ENC       x264         libx264 trên CPU (mặc định)
                     vt           h264_videotoolbox: Media Engine của Apple Silicon (không cho rơi về phần mềm)
  AICHOCEO_VTQ       75           chất lượng VideoToolbox 1–100 cho clip và bản ghép (bản xem 720p dùng VTQ − 15)
  AICHOCEO_MASTER    prores       khi ghép phim, ghi thêm master ProRes 422 HQ (.mov, không tiếng) cạnh bản MP4
  AICHOCEO_DO_THOI_GIAN <file>    ghi thời gian vẽ, chụp, cộng blur của mỗi clip vào file (một dòng JSON mỗi clip)
"""
import base64, io, json, os, subprocess, time
import numpy as np
from . import FPS, W, H

MB_N = 12

MODE = {
    'gl': os.environ.get('AICHOCEO_GL', '').strip().lower(),
    'headless': os.environ.get('AICHOCEO_HEADLESS', 'shell').strip().lower(),
    'cap': os.environ.get('AICHOCEO_CAP', 'jpeg').strip().lower(),
    'mb': os.environ.get('AICHOCEO_MB_BACKEND', 'numpy').strip().lower(),
    'enc': os.environ.get('AICHOCEO_ENC', 'x264').strip().lower(),
    'vtq': int(os.environ.get('AICHOCEO_VTQ', '75')),
    'master': os.environ.get('AICHOCEO_MASTER', '').strip().lower(),
}
_DEFAULT = {'gl': '', 'headless': 'shell', 'cap': 'jpeg', 'mb': 'numpy', 'enc': 'x264'}


def mode_tag():
    """Đuôi tên thư mục cache clip khi chạy chế độ khác mặc định, để hai chế độ không dùng chung clip."""
    parts = []
    for k in ('gl', 'headless', 'cap', 'mb', 'enc'):
        if MODE[k] != _DEFAULT[k]:
            parts.append('%s-%s' % (k, MODE[k]))
    if MODE['enc'] == 'vt':
        parts.append('q%d' % MODE['vtq'])
    return ('_' + '_'.join(parts)) if parts else ''


def chromium_args():
    gl = MODE['gl']
    if gl == 'metal':
        return ['--use-gl=angle', '--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist', '--enable-gpu-rasterization']
    if gl == 'angle':
        return ['--use-gl=angle', '--ignore-gpu-blocklist']
    if gl == 'swiftshader':
        return ['--use-gl=angle', '--use-angle=swiftshader']
    return []


def launch(pw):
    kw = {'args': chromium_args()}
    if MODE['headless'] == 'new':
        kw['channel'] = 'chromium'
    return pw.chromium.launch(**kw)


def video_args(crf, preset='veryfast'):
    """Tham số mã hóa video cho ffmpeg. crf ≤ 18: clip và bản ghép; crf lớn hơn: bản xem nhỏ."""
    if MODE['enc'] == 'vt':
        q = MODE['vtq'] if crf <= 18 else max(1, MODE['vtq'] - 15)
        return ['-c:v', 'h264_videotoolbox', '-allow_sw', '0', '-q:v', str(q), '-pix_fmt', 'yuv420p']
    return ['-c:v', 'libx264', '-preset', preset, '-crf', str(crf), '-pix_fmt', 'yuv420p']


def master_args():
    if MODE['enc'] == 'vt':
        return ['-c:v', 'prores_videotoolbox', '-profile:v', '3', '-pix_fmt', 'p210le']
    return ['-c:v', 'prores_ks', '-profile:v', '3', '-pix_fmt', 'yuv422p10le']


class Shooter:
    """Một trình duyệt mở một trang cảnh; render(t) rồi chụp."""

    def __init__(self, html_path):
        from playwright.sync_api import sync_playwright
        self._pw = sync_playwright().start()
        self.b = launch(self._pw)
        self.pg = self.b.new_page(viewport={'width': W, 'height': H})
        self.cdp = None
        self.tm = {'ve': 0.0, 'chup': 0.0, 'cong': 0.0, 'khung': 0, 'mau': 0}
        self.name = os.path.basename(html_path)
        self.errors = []
        self.pg.on('pageerror', lambda e: self.errors.append(str(e)))
        self.pg.on('console', lambda m: print('console:', m.text) if m.type in ('error', 'warning') and 'GL Driver Message' not in m.text else None)   # bỏ tin hiệu năng của WebGL (rig lưới)
        self.pg.goto('file://' + os.path.abspath(html_path))
        for _ in range(600):
            if self.errors:
                self.close()
                raise RuntimeError('Lỗi JS trong %s: %s' % (os.path.basename(html_path), self.errors[0]))
            if self.pg.evaluate('window.READY === true'):
                break
            self.pg.wait_for_timeout(100)
        else:
            self.close()
            raise RuntimeError('Trang %s không báo READY sau 60 giây (font hay ảnh không tải được?)' % html_path)
        self.pg.wait_for_timeout(200)

    def set(self, t):
        t0 = time.perf_counter()
        self.pg.evaluate('render(%f)' % max(0.0, t))
        self.tm['ve'] += time.perf_counter() - t0
        if self.errors:
            raise RuntimeError('Lỗi JS ở t=%.2f: %s' % (t, self.errors[0]))

    def _shot(self):
        t0 = time.perf_counter()
        cap = MODE['cap']
        if cap in ('png-fast', 'jpeg-fast'):
            if self.cdp is None:
                self.cdp = self.pg.context.new_cdp_session(self.pg)
            p = {'format': 'png' if cap == 'png-fast' else 'jpeg', 'optimizeForSpeed': True}
            if cap == 'jpeg-fast':
                p['quality'] = 95
            raw = base64.b64decode(self.cdp.send('Page.captureScreenshot', p)['data'])
        else:
            raw = self.pg.screenshot(type='jpeg', quality=95)
        self.tm['chup'] += time.perf_counter() - t0
        self.tm['mau'] += 1
        return raw

    def jpeg(self, t):
        """Một khung đã chụp (JPEG, hoặc PNG khi AICHOCEO_CAP=png-fast). Tên giữ như cũ cho mã đang gọi."""
        self.set(t)
        return self._shot()

    def png(self, t, path):
        self.set(t)
        self.pg.screenshot(path=path)
        return path

    def blurred(self, t, mb=60):
        e = mb / 360.0 / FPS
        offs = [(j + 0.5) / MB_N * e - e / 2 for j in range(MB_N)]
        a, b = self.jpeg(t + offs[0]), self.jpeg(t + offs[-1])
        if a == b:
            return self.jpeg(t)
        from PIL import Image
        raws = [a if j == 0 else (b if j == MB_N - 1 else self.jpeg(t + o)) for j, o in enumerate(offs)]
        t0 = time.perf_counter()
        ims = [np.asarray(Image.open(io.BytesIO(r)).convert('RGB')) for r in raws]
        if MODE['mb'] == 'mlx':
            import mlx.core as mx
            acc = mx.zeros(ims[0].shape, dtype=mx.float32)
            for im in ims:
                acc = acc + mx.array(im).astype(mx.float32)
            arr = np.array(mx.clip(acc / MB_N + 0.5, 0, 255).astype(mx.uint8))
        else:
            acc = None
            for im in ims:
                im = im.astype(np.float32)
                acc = im if acc is None else acc + im
            arr = np.clip(acc / MB_N + 0.5, 0, 255).astype(np.uint8)
        out = io.BytesIO()
        if MODE['cap'] == 'png-fast':
            Image.fromarray(arr).save(out, format='PNG', compress_level=1)
        else:
            Image.fromarray(arr).save(out, format='JPEG', quality=95)
        self.tm['cong'] += time.perf_counter() - t0
        return out.getvalue()

    def eval(self, js):
        return self.pg.evaluate(js)

    def close(self):
        log = os.environ.get('AICHOCEO_DO_THOI_GIAN')
        if log and self.tm['mau']:
            try:
                with open(log, 'a', encoding='utf-8') as f:
                    f.write(json.dumps(dict(trang=self.name, che_do=mode_tag() or 'mac-dinh', **{k: round(v, 4) if isinstance(v, float) else v
                                                                                                for k, v in self.tm.items()})) + '\n')
            except OSError:
                pass
        try:
            self.b.close()
        finally:
            self._pw.stop()


def encode(frames_iter, out_mp4, crf=16, preset='veryfast', on_frame=None):
    """frames_iter: các ảnh JPEG/PNG (bytes) theo thứ tự."""
    tmp = out_mp4 + '.tmp.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-i', '-'] + video_args(crf, preset) + [tmp],
                          stdin=subprocess.PIPE)
    for fr in frames_iter:
        ff.stdin.write(fr)
        if on_frame:
            on_frame()
    ff.stdin.close()
    if ff.wait() != 0:
        raise RuntimeError('ffmpeg lỗi khi mã hóa %s (chế độ %s)' % (out_mp4, mode_tag() or 'mặc định'))
    os.replace(tmp, out_mp4)


def clip(html_path, out_mp4, n, mb=0):
    """n khung từ t = 0, mỗi khung 1/24 giây."""
    s = Shooter(html_path)

    def dem():
        s.tm['khung'] += 1
    try:
        encode(((s.blurred(i / FPS, mb) if mb else s.jpeg(i / FPS)) for i in range(n)), out_mp4, on_frame=dem)
    finally:
        s.close()


def stills(html_path, times, out_dir, tag):
    os.makedirs(out_dir, exist_ok=True)
    s = Shooter(html_path)
    try:
        return [s.png(t, os.path.join(out_dir, '%s_%05.2f.png' % (tag, t))) for t in times]
    finally:
        s.close()


class Reader:
    """Đọc từng khung RGB của một mp4 (đọc tuần tự, nhảy về trước thì mở lại)."""

    def __init__(self, path):
        self.path, self.p, self.i = path, None, 0

    def _open(self, start=0):
        if self.p:
            self.p.kill()
        args = ['ffmpeg', '-loglevel', 'error']
        if start:
            args += ['-ss', '%.4f' % (start / FPS)]
        args += ['-i', self.path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
        self.p = subprocess.Popen(args, stdout=subprocess.PIPE)
        self.i = start

    def get(self, k):
        if self.p is None or k < self.i:
            self._open(k)
        n = W * H * 3
        while True:
            buf = self.p.stdout.read(n)
            if len(buf) < n:
                raise IndexError('%s: hết khung ở %d' % (self.path, self.i))
            self.i += 1
            if self.i - 1 == k:
                return np.frombuffer(buf, np.uint8).reshape(H, W, 3)

    def close(self):
        if self.p:
            self.p.kill()

"""Dựng phim theo film.json.

    PYTHONPATH=$K python3 -m aichoceo.film <thư mục bài>/film.json <lệnh> [...]

Lệnh
  plan                         bảng cảnh: mốc giọng đọc, độ dài, số khung, chữ đầu cảnh
  stills <cảnh> [t …] [--luoi] ảnh tĩnh một cảnh ở cỡ thật (mặc định: các mốc 'keys' của cảnh); --luoi chồng lưới 12 cột,
                               lề, ba vùng, đường tỉ lệ vàng
  check [cảnh …] [--mp4 phim]  tự kiểm bằng máy (check.py): cỡ chữ hai tầng, lề, chữ đè, chữ tràn thẻ, che khuất, người, bố cục, phụ đề,
                               khớp chữ, dừng cuối; --mp4 gộp thêm phép đo hình đứng và camera trên phim đó (dung.py)
  dung [phim.mp4] [cảnh …]     hình đứng quá 4 giây khi có lời (luật 23), cảnh trên 8 giây không có cú camera (luật 24);
                               không ghi phim thì lấy bản dựng mới nhất trong out/
  dt <cảnh> [t …]              ảnh xem như trên điện thoại: xoay ngang máy nhỏ, luồng 360p, để dọc (out/dt/); mở ở 100%
  render [cảnh …]              dựng clip còn thiếu (cache theo nội dung cảnh)
  film [--ban 2] [--mb 60] [--720]
                               ghép phim + giọng + hiệu ứng + nhạc; --mb 60 chỉ dùng khi xuất final; --720 thêm bản xem điện thoại
  sheet [--ban 2]              ảnh ghép các khoảnh khắc chính của mọi cảnh (gửi kèm lô duyệt)

film.json (đặt cùng thư mục bài, đường dẫn tương đối với nó):
{
  "ten": "Bai3-ten-bai",
  "mau_nhan": "blue",                        cả khóa một màu nhấn (19/11: không xoay màu theo bài); bỏ trống cũng là blue
  "giong": "giong-doc.wav",                  bản thu đã khóa (cổng giọng đọc); bỏ trống khi chưa có
  "chu": "words.json",                       mốc từng chữ (align.py)
  "nhac": "nhac.wav",                        nhạc (bản C 04/11: mở bài, chuyển mục, kết bài + nền rất nhỏ); "nhac_db" −8, "ne_giong_db" −10
  "phu_de": "cc",                            cc (bật tắt được) | cung (in cứng) | khong; chưa khai báo thì check không kiểm dải phụ đề
  "canh": [
    {"id": "C01", "tep": "c01_mo_dau", "tu": "Anh chị có bao giờ"},
    {"id": "C02", "tep": "c02_luong_viec", "tu": "Ở mức cao nhất", "vao": "truot", "giu": 0.5},
    {"id": "C03", "tep": "c03_chuyen_muc", "khong_giong": true, "dai": 2.5, "vao": "cat"}
  ]
}
Mỗi cảnh: tu (chữ đầu tiên của cảnh trong lời đọc) hoặc bat_dau (giây); vao = truot (trượt ngang, mặc định) | cat | noi
(nối liền: cảnh tự bắt đầu từ khung cuối của cảnh trước); giu = giây dừng thêm sau lời; khong_giong + dai cho khung không có lời."""
import hashlib, importlib.util, json, os, re, sys, unicodedata
import numpy as np
from . import FPS, W, H, VERSION, HERE
from . import tokens as T
from . import page as PG
from . import audio as A
from . import render as R

SL_N = int(round(0.6 * FPS)) + 1          # 15 khung trượt (0,6 giây làm tròn lên)


# ---------------------------------------------------------------- chữ của lời đọc
def norm(w):
    w = unicodedata.normalize('NFC', w).lower()
    return re.sub(r'[^\w]+', '', w)


class Ctx:
    """Ngữ cảnh truyền vào build(c) của mỗi cảnh."""

    def __init__(self, sid, dur, words, accent, v0, film_dir):
        self.id, self.dur, self.n, self.fps = sid, dur, int(round(dur * FPS)), FPS
        self.words, self.accent, self.v0, self.dir = words, accent, v0, film_dir
        self.missing = []
        self.used = []

    def word(self, phrase, n=1, end=False, default=None, after=0.0):
        """Lúc (giây, tính từ đầu cảnh) giọng đọc bắt đầu cụm `phrase` (lần thứ n, sau `after`); end=True: lúc cụm đọc xong.
        Không tìm thấy: trả `default` và ghi vào danh sách thiếu (check báo), không có default thì báo lỗi."""
        toks = [norm(x) for x in phrase.split() if norm(x)]
        ws = self.words
        hit = 0
        for i in range(len(ws) - len(toks) + 1):
            if ws[i]['s'] < after - 1e-6:
                continue
            if all(norm(ws[i + j]['w']) == toks[j] for j in range(len(toks))):
                hit += 1
                if hit == n:
                    t = ws[i + len(toks) - 1]['e'] if end else ws[i]['s']
                    self.used.append((phrase, round(t, 2)))
                    return round(t, 3)
        if default is None:
            near = ' '.join(w['w'] for w in ws[:40])
            raise KeyError('%s: không thấy "%s" trong lời đọc của cảnh. Lời đọc cảnh này: %s…' % (self.id, phrase, near))
        self.missing.append(phrase)
        return default

    def words_at(self, phrase, after=0.0):
        """Lúc bắt đầu từng chữ của cụm (cho chữ kiểu B)."""
        t0 = self.word(phrase, after=after, default=None)
        toks = [x for x in phrase.split() if norm(x)]
        out, i = [], next(k for k, w in enumerate(self.words) if abs(w['s'] - t0) < 1e-3)
        for j in range(len(toks)):
            out.append(round(self.words[i + j]['s'], 3))
        return out


# ---------------------------------------------------------------- film.json
class Film:
    def __init__(self, path):
        self.path = os.path.abspath(path)
        self.dir = os.path.dirname(self.path)
        self.cfg = json.load(open(self.path, encoding='utf-8'))
        self.name = self.cfg.get('ten', 'phim')
        self.accent = self.cfg.get('mau_nhan', 'blue')
        if self.accent != 'blue':   # 19/11: cả khóa dùng một màu nhấn, không xoay theo bài
            print('Lưu ý: mau_nhan "%s" bị đổi về "blue" (cả khóa một màu nhấn từ 19/11)' % self.accent)
            self.accent = 'blue'
        T.use_accent(self.accent)
        self.scenes_dir = os.path.join(self.dir, self.cfg.get('thu_muc_canh', 'scenes'))
        self.out = os.path.join(self.dir, 'out')
        os.makedirs(self.out, exist_ok=True)
        self.voice = None
        if self.cfg.get('giong'):
            self.voice = A.load(self._p(self.cfg['giong']))
        self.words = []
        if self.cfg.get('chu'):
            d = json.load(open(self._p(self.cfg['chu']), encoding='utf-8'))
            self.words = d['words'] if isinstance(d, dict) else d
        self._plan()

    def _p(self, rel):
        return rel if os.path.isabs(rel) else os.path.join(self.dir, rel)

    def _find(self, phrase, after):
        toks = [norm(x) for x in phrase.split() if norm(x)]
        ws = self.words
        for i in range(len(ws) - len(toks) + 1):
            if ws[i]['s'] >= after - 0.05 and all(norm(ws[i + j]['w']) == toks[j] for j in range(len(toks))):
                return ws[i]['s']
        raise KeyError('film.json: không thấy "%s" trong words.json sau %.2f s' % (phrase, after))

    def _plan(self):
        rows = []
        prev = 0.0
        env = A.level_db(self.voice) if self.voice is not None else None
        vdur = len(self.voice) / A.SR if self.voice is not None else (self.words[-1]['e'] + 0.6 if self.words else 0.0)
        for k, c in enumerate(self.cfg['canh']):
            r = dict(c)
            r.setdefault('vao', 'truot' if k else 'cat')
            if r.get('khong_giong'):
                r['v0'] = r['v1'] = None
            else:
                if 'bat_dau' in r:
                    r['v0'] = float(r['bat_dau'])
                elif 'tu' in r:
                    r['v0'] = self._find(r['tu'], prev) - 0.05
                else:
                    r['v0'] = prev
                prev = r['v0'] + 0.1
            rows.append(r)
        voiced = [r for r in rows if r['v0'] is not None]
        if voiced:
            voiced[0]['v0'] = 0.0 if voiced[0].get('bat_dau') is None and voiced[0].get('tu') is None else voiced[0]['v0']
            for i, r in enumerate(voiced):
                if i + 1 < len(voiced):
                    b = voiced[i + 1]['v0']
                    if env is not None:
                        b = A.snap_to_silence(env, b, lo=max(r['v0'] + 0.3, b - 1.2))
                        voiced[i + 1]['v0'] = b
                    r['v1'] = b
                else:
                    r['v1'] = float(r.get('ket_thuc', vdur))
        off = 0
        for r in rows:
            d = (r['v1'] - r['v0'] if r['v0'] is not None else float(r.get('dai', 2.0))) + float(r.get('giu', 0))
            r['n'] = int(round(d * FPS))
            r['dur'] = r['n'] / FPS
            r['off'] = off
            off += r['n']
        for i, r in enumerate(rows):
            nx = rows[i + 1] if i + 1 < len(rows) else None
            r['sin'] = r['vao'] == 'truot' and i > 0
            r['sout'] = bool(nx and nx['vao'] == 'truot')
            r['tail'] = SL_N if r['sout'] else 0
        self.rows, self.total = rows, off
        self.by_id = {r['id']: r for r in rows}

    # ------------------------------------------------------------ cảnh → trang
    def module(self, r):
        p = os.path.join(self.scenes_dir, r['tep'] + '.py')
        if not os.path.exists(p):
            raise FileNotFoundError('Không có file cảnh %s' % p)
        spec = importlib.util.spec_from_file_location('canh_' + r['id'], p)
        m = importlib.util.module_from_spec(spec)
        sys.path.insert(0, self.scenes_dir)
        try:
            spec.loader.exec_module(m)
        finally:
            sys.path.remove(self.scenes_dir)
        return m

    def ctx(self, r):
        if r['v0'] is None:
            ws = []
        else:
            ws = [dict(w=w['w'], s=round(w['s'] - r['v0'], 3), e=round(w['e'] - r['v0'], 3)) for w in self.words if r['v0'] - 0.05 <= w['s'] < r['v1']]
        return Ctx(r['id'], r['dur'], ws, self.accent, r['v0'], self.dir)

    def build(self, r, film_mode=True):
        """Dựng trang HTML của cảnh. Trả (html, kết quả build, ctx)."""
        T.use_accent(self.accent)
        m = self.module(r)
        c = self.ctx(r)
        b = m.build(c)
        sl = {'in': r['sin'], 'out': r['sout'], 'dur': r['dur']} if film_mode else None
        cam = b.get('cam') or [{'t': 0, 'x': 960, 'y': 540, 's': 1}]
        js = b.get('js', '')
        html = PG.page(b['body'], js, cam, sl, b.get('css', ''), b.get('preload', ()))
        b.setdefault('keys', [])
        b['name'] = getattr(m, 'NAME', r['id'])
        return html, b, c

    def html_path(self, r, html, tag='page'):
        d = os.path.join(self.out, 'pages')
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, '%s_%s.html' % (r['id'], tag))
        open(p, 'w', encoding='utf-8').write(html)
        return p

    def key(self, r, html):
        s = html + '|%s|%d|%d' % (VERSION, r['n'], r['tail'])
        for f in sorted(set(re.findall(r'file://([^"\')]+\.(?:jpg|jpeg|png|svg|webp))', html))):
            s += '|%s:%s' % (f, os.path.getmtime(f) if os.path.exists(f) else 0)
        return hashlib.md5(s.encode()).hexdigest()[:10]

    def clip_path(self, r, html, mb=0):
        d = os.path.join(self.dir, ('clips' if not mb else 'clips_mb%d' % mb) + R.mode_tag())
        os.makedirs(d, exist_ok=True)
        return os.path.join(d, '%s-%s.mp4' % (r['id'], self.key(r, html)))

    # ------------------------------------------------------------ lệnh
    def plan(self):
        print('%s · màu nhấn %s · %d cảnh · %d khung · %.2f giây' % (self.name, self.accent, len(self.rows), self.total, self.total / FPS))
        print('%-5s %-6s %9s %9s %7s %6s  %s' % ('cảnh', 'vào', 'giọng từ', 'tới', 'dài', 'khung', 'mở đầu'))
        for r in self.rows:
            first = ''
            if r['v0'] is not None:
                ws = [w['w'] for w in self.words if r['v0'] - 0.05 <= w['s'] < r['v1']][:8]
                first = ' '.join(ws)
            v0 = '%.2f' % r['v0'] if r['v0'] is not None else '–'
            v1 = '%.2f' % r['v1'] if r['v1'] is not None else '–'
            print('%-5s %-6s %9s %9s %7.2f %6d  %s' % (r['id'], r['vao'], v0, v1, r['dur'], r['n'], first))

    def stills(self, sid, times=None, grid=False):
        from . import check as CK
        r = self.by_id[sid]
        html, b, c = self.build(r, film_mode=False)
        times = times or b['keys'] or [round(r['dur'] * f, 2) for f in (0.25, 0.5, 0.75)] + [round(r['dur'] - 0.05, 2)]
        hp = self.html_path(r, html, 'xem')
        out = os.path.join(self.out, 'stills')
        os.makedirs(out, exist_ok=True)
        s = R.Shooter(hp)
        paths = []
        try:
            for t in times:
                s.set(t)
                if grid:
                    s.eval(CK.GRID_JS)
                p = os.path.join(out, '%s_%05.2f%s.png' % (sid, t, '_luoi' if grid else ''))
                s.pg.screenshot(path=p)
                if grid:
                    s.eval("document.getElementById('kitgrid')&&document.getElementById('kitgrid').remove()")
                paths.append(p)
        finally:
            s.close()
        for p in paths:
            print(p)
        return paths

    def dt(self, sid, times=None):
        """Ảnh xem như trên điện thoại cho từng mốc: xoay ngang máy nhỏ (667 × 375 pt), luồng 360p qua mạng di động,
        để dọc (video rộng 375 pt trong khung máy). 1 điểm ảnh = 1 pt; mở ảnh ở 100% để xem gần đúng cỡ thật."""
        import subprocess, tempfile
        from PIL import Image, ImageDraw, ImageFont
        paths = self.stills(sid, times)
        out = os.path.join(self.out, 'dt')
        os.makedirs(out, exist_ok=True)
        try:
            fnt = ImageFont.truetype(os.path.join(HERE, '..', 'assets', 'fonts', 'WixMadeforDisplay.ttf'), 18)
        except Exception:
            fnt = ImageFont.load_default()
        res = []
        for p in paths:
            src = Image.open(p).convert('RGB')
            ngang = src.resize((667, 375), Image.LANCZOS)
            with tempfile.TemporaryDirectory() as td:
                mp4, png = os.path.join(td, 'a.mp4'), os.path.join(td, 'b.png')
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-t', '1', '-i', p, '-vf', 'scale=640:360', '-c:v', 'libx264',
                                '-preset', 'veryfast', '-crf', '26', '-pix_fmt', 'yuv420p', mp4], check=True)
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '0.5', '-i', mp4, '-frames:v', '1', png], check=True)
                s360 = Image.open(png).convert('RGB').resize((667, 375), Image.BICUBIC)
            doc = Image.new('RGB', (375, 812), (24, 26, 32))
            doc.paste(src.resize((375, 211), Image.LANCZOS), (0, 96))
            d0 = ImageDraw.Draw(doc)
            for k in range(5):                                   # giả lập phần còn lại của ứng dụng học
                d0.rounded_rectangle([16, 340 + 80 * k, 359, 396 + 80 * k], 12, fill=(46, 49, 58))
            sheet = Image.new('RGB', (667 * 2 + 375 + 80, 812 + 50), (241, 243, 246))
            d = ImageDraw.Draw(sheet)
            for x, im, cap in [(20, ngang, 'Xoay ngang, máy nhỏ (667 × 375 pt)'), (707, s360, 'Luồng 360p, xem ngang'), (1394, doc, 'Để dọc (video rộng 375 pt)')]:
                sheet.paste(im, (x, 40))
                d.rectangle([x - 1, 39, x + im.width, 40 + im.height], outline=(150, 154, 162), width=1)
                d.text((x, 10), cap, fill=(9, 13, 25), font=fnt)
            q = os.path.join(out, os.path.basename(p).replace('.png', '_dt.png'))
            sheet.save(q)
            res.append(q)
            print(q)
        return res

    def render(self, ids=None, mb=0):
        done = []
        for r in self.rows:
            if ids and r['id'] not in ids:
                continue
            html, b, c = self.build(r)
            cp = self.clip_path(r, html, mb)
            if not os.path.exists(cp):
                print('dựng %s (%d khung%s)…' % (r['id'], r['n'] + r['tail'], ', blur %d°' % mb if mb else ''), flush=True)
                R.clip(self.html_path(r, html), cp, r['n'] + r['tail'], mb)
            r['clip'], r['sfx'] = cp, b.get('sfx', [])
            done.append(r)
        return done

    def compose(self, out_mp4):
        import subprocess
        ground = np.array([int(T.GROUND[i:i + 2], 16) for i in (1, 3, 5)], np.int16)
        readers = {r['id']: R.Reader(r['clip']) for r in self.rows}
        raw_in = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-']
        enc = subprocess.Popen(raw_in + R.video_args(18) + [out_mp4], stdin=subprocess.PIPE)
        master = None
        if R.MODE['master'] == 'prores':                  # 0.7.2+mac1: master ProRes 422 HQ, không tiếng; chỉ cần khi ghép trong phần mềm dựng khác (luồng Học Viện không dùng)
            self.master_path = out_mp4.replace('_hinh.mp4', '') + '-master.mov'
            master = subprocess.Popen(raw_in + R.master_args() + [self.master_path], stdin=subprocess.PIPE)
        blank = []
        for i, r in enumerate(self.rows):
            pv = self.rows[i - 1] if i else None
            for k in range(r['n']):
                a = readers[r['id']].get(k)
                if k < SL_N and r['sin'] and pv:
                    b = readers[pv['id']].get(pv['n'] + k)
                    # hai cảnh của cú trượt, mỗi cảnh trên nền ground: mỗi điểm ảnh lấy khung khác nền hơn
                    # (lấy min sẽ làm thẻ trắng xám đi trên nền ground)
                    da = np.abs(a.astype(np.int16) - ground).sum(axis=2)
                    db = np.abs(b.astype(np.int16) - ground).sum(axis=2)
                    fr = np.where((da >= db)[..., None], a, b)
                else:
                    fr = a
                if k < SL_N + 2 or k >= r['n'] - 2:
                    nb = (np.abs(fr.astype(np.int16) - ground).sum(axis=2) > 24).mean()
                    if nb < 0.002 and r.get('vao') != 'cat':
                        blank.append((r['id'], k))
                buf = np.ascontiguousarray(fr).tobytes()
                enc.stdin.write(buf)
                if master:
                    master.stdin.write(buf)
        enc.stdin.close()
        if enc.wait() != 0:
            raise RuntimeError('ffmpeg lỗi khi ghép phim (chế độ %s)' % (R.mode_tag() or 'mặc định'))
        if master:
            master.stdin.close()
            if master.wait() != 0:
                raise RuntimeError('ffmpeg lỗi khi ghi master ProRes')
            print(self.master_path)
        for rd in readers.values():
            rd.close()
        return blank

    def mix(self, path):
        """Trộn theo chốt 04/11: giọng −16 LUFS; tiếng theo từ điển âm thanh ở đúng mức đã duyệt (tieng.GAIN, độ to "Vừa");
        nhạc (film.json "nhac") thấp hơn giọng nhac_db (mặc định −8 dB) và né giọng thêm ne_giong_db (mặc định −10 dB);
        tổng −16 LUFS, đỉnh −1,5 dBFS. Stem giữ cùng hệ số với bản trộn."""
        from . import tieng
        n = int((self.total / FPS + 1.0) * A.SR)
        voice, fx = np.zeros(n), np.zeros(n)
        for r in self.rows:
            at = r['off'] / FPS
            if self.voice is not None and r['v0'] is not None:
                seg = A.fade(self.voice[int(r['v0'] * A.SR):int(r['v1'] * A.SR)].copy())
                A.place(voice, seg, at)
            for ev in r.get('sfx', []):
                ev = list(ev)
                t, name = ev[0], ev[1]
                db = ev[2] if len(ev) > 2 and ev[2] <= 0 else 0.0      # mức kiểu cũ 0..1 bỏ qua: dùng mức đã duyệt
                clip = tieng.clip(name, db) if isinstance(name, str) else np.asarray(name)
                A.place(fx, clip, at + t)
        lv = A.lufs(voice) if np.abs(voice).max() > 0 else float('-inf')
        if np.isfinite(lv):
            voice *= 10 ** ((-16 - lv) / 20)
        mixed = voice + fx
        stems = {'giong': voice, 'hieu-ung': fx}
        if self.cfg.get('nhac'):
            mus = A.load(self._p(self.cfg['nhac']))
            mus = np.pad(mus, (0, max(0, n - len(mus))))[:n]
            lm = A.lufs(mus)
            if np.isfinite(lm):
                mus *= 10 ** ((-16 + float(self.cfg.get('nhac_db', -8)) - lm) / 20)
            mus = A.duck(mus, voice, db=float(self.cfg.get('ne_giong_db', -10)))
            k = int(1.5 * A.SR)
            mus[-k:] *= np.linspace(1, 0, k)
            mixed = mixed + mus
            stems['nhac'] = mus
        n_end = int(self.total / FPS * A.SR)
        lt = A.lufs(mixed[:n_end])
        g = 10 ** ((-16 - lt) / 20) if (np.isfinite(lt) and np.isfinite(lv)) else 1.0     # phim không lời: giữ mức tiếng như khi có giọng −16 LUFS
        A.write_wav(path, A.limit(mixed[:n_end] * g, -1.5))
        for k, x in stems.items():
            A.write_wav(path.replace('.wav', '-%s.wav' % k), x[:n_end] * g)
        return path

    def film(self, tag='1', mb=0, small=False):
        import subprocess
        self.render(mb=mb)
        base = os.path.join(self.out, '%s-ban-%s%s' % (self.name, tag, '-mb%d' % mb if mb else ''))
        print('ghép hình…', flush=True)
        blank = self.compose(base + '_hinh.mp4')
        print('trộn tiếng…', flush=True)
        self.mix(base + '.wav')
        out = base + '.mp4'
        A.mux(base + '_hinh.mp4', base + '.wav', out)
        os.remove(base + '_hinh.mp4')
        print(out)
        if small:
            s = base + '-720.mp4'
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out, '-vf', 'scale=1280:720'] + R.video_args(26) +
                           ['-c:a', 'aac', '-b:a', '128k', s], check=True)
            print(s)
        if blank:
            print('[Chặn] khung trống ở chỗ chuyển cảnh: %s' % ', '.join('%s khung %d' % b for b in blank[:12]))
        else:
            print('Tự kiểm phim: không có khung trống ở chỗ chuyển cảnh.')
        self.timecodes(base + '-moc.txt')
        try:                                   # 0.7.2: đo hình đứng và camera ngay trên bản vừa dựng (luật 23, 24)
            from . import dung as DG
            DG.run(self, out)
        except Exception as e:
            print('[Gợi ý] chưa đo được hình đứng và camera: %s' % e)
        return out

    def timecodes(self, path):
        lines = []
        for r in self.rows:
            s = r['off'] / FPS
            lines.append('%02d:%05.2f  %s' % (int(s // 60), s % 60, r['id']))
        open(path, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

    def sheet(self, tag='1'):
        from PIL import Image, ImageDraw, ImageFont
        tiles = []
        for r in self.rows:
            html, b, c = self.build(r, film_mode=False)
            times = b['keys'][:4] or [round(r['dur'] * f, 2) for f in (0.33, 0.66)] + [round(r['dur'] - 0.05, 2)]
            hp = self.html_path(r, html, 'xem')
            s = R.Shooter(hp)
            try:
                for t in times:
                    p = os.path.join(self.out, 'stills', '%s_%05.2f.png' % (r['id'], t))
                    os.makedirs(os.path.dirname(p), exist_ok=True)
                    s.png(t, p)
                    tiles.append(('%s · %.2f s' % (r['id'], t), p))
            finally:
                s.close()
        cols, tw, th, pad = 4, 480, 270, 36
        rows = (len(tiles) + cols - 1) // cols
        im = Image.new('RGB', (cols * tw + (cols + 1) * 12, rows * (th + pad) + 12), (255, 255, 255))
        dr = ImageDraw.Draw(im)
        try:
            font = ImageFont.truetype(os.path.join(HERE, '..', 'assets', 'fonts', 'WixMadeforDisplay.ttf'), 20)
        except Exception:
            font = None
        for i, (lab, p) in enumerate(tiles):
            x, y = 12 + (i % cols) * (tw + 12), 12 + (i // cols) * (th + pad)
            im.paste(Image.open(p).convert('RGB').resize((tw, th)), (x, y + pad - 8))
            dr.text((x, y), lab, fill=(9, 13, 25), font=font)
        out = os.path.join(self.out, '%s-ban-%s-anh-ghep.png' % (self.name, tag))
        im.save(out)
        print(out)
        return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    f = Film(argv[0])
    cmd, rest = argv[1], argv[2:]
    opt = lambda k, d=None: rest[rest.index(k) + 1] if k in rest else d
    if cmd == 'plan':
        f.plan()
    elif cmd == 'stills':
        sid = rest[0]
        times = [float(x) for x in rest[1:] if re.match(r'^[\d.]+$', x)]
        f.stills(sid, times or None, '--luoi' in rest)
    elif cmd == 'dt':
        sid = rest[0]
        times = [float(x) for x in rest[1:] if re.match(r'^[\d.]+$', x)]
        f.dt(sid, times or None)
    elif cmd == 'check':
        from . import check as CK
        mp4 = opt('--mp4')
        ids = [x for x in rest if not x.startswith('--') and x != mp4]
        return CK.run_film(f, ids or None, scan='--nhanh' not in rest, mp4=mp4)
    elif cmd == 'dung':
        from . import dung as DG
        mp4 = next((x for x in rest if x.endswith('.mp4')), None)
        return DG.run(f, mp4, [x for x in rest if not x.endswith('.mp4') and not x.startswith('--')] or None)
    elif cmd == 'render':
        f.render([x for x in rest if not x.startswith('--')] or None, int(opt('--mb', 0)))
    elif cmd == 'film':
        f.film(opt('--ban', '1'), int(opt('--mb', 0)), '--720' in rest)
    elif cmd == 'sheet':
        f.sheet(opt('--ban', '1'))
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]) or 0)

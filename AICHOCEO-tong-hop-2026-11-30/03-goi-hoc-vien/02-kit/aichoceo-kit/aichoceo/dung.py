"""Đo hình đứng và camera trên phim đã dựng (luật 23, 24 của luật brand, chốt 7/11/2026; đưa vào kit 0.7.2).

    python3 -m aichoceo.film film.json dung [phim.mp4] [C02 …]      # không ghi phim thì lấy bản dựng mới nhất trong out/
    python3 -m aichoceo.film film.json check --mp4 phim.mp4          # gộp vào báo cáo tự kiểm
Lệnh film cũng tự chạy phép đo này sau khi dựng xong.

Đo khác biệt giữa hai khung liền nhau ở 8 hình/giây, cỡ 192 × 108, thang xám; khung "đứng" khi trung bình |Δ| < 0,06 (thang 0–255;
0,06 bắt được một dòng chữ 32 px hiện lên). Thở, vệt sáng trong chấm AI, chớp mắt quá nhỏ ở cỡ này nên tự nhiên tính là đứng.
Báo:
  DUNG_LAU (Nên sửa)  đứng liền từ 4 giây trong lúc có lời (luật 23), trừ khung đọc: cảnh khai báo "doc": [(từ, tới), …]
                      (giây trong cảnh) trong dict trả về của build(); khung đọc được đứng theo 17 ký tự/giây + 1 giây.
  CAMERA  (Gợi ý)     cảnh dài hơn 8 giây không có cú camera nào (luật 24; keyframe camera đổi x, y hay s).
Và mỗi cảnh: % đứng khi có lời, đoạn đứng dài nhất, số cú camera; cả phim: % đứng, cú camera mỗi phút.
Luật 25 (mỗi nhịp một cú máy liền mạch) tính ở cấp nhịp, máy không đo; cảm giác nhịp vẫn phải xem bằng mắt."""
import glob, os, subprocess
import numpy as np
from . import FPS

THR, RATE, GAP, STILL_MAX, CAM_MIN = 0.06, 8, 0.7, 4.0, 8.0


def frames(mp4):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', mp4, '-vf', 'fps=%d,scale=192:108,format=gray' % RATE, '-f', 'rawvideo', '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 108, 192).astype(np.float32)
    d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
    return np.concatenate([[99.0], d])


def latest_mp4(f):
    """Bản dựng mới nhất của phim trong out/ (bỏ bản -720 và stem)."""
    c = [p for p in glob.glob(os.path.join(f.out, '%s-ban-*.mp4' % f.name)) if not p.endswith('-720.mp4')]
    return max(c, key=os.path.getmtime) if c else None


def cam_moves(cam):
    return sum(1 for p, q in zip(cam, cam[1:]) if any(abs(q.get(k, p.get(k, 0)) - p.get(k, 0)) > (0.004 if k == 's' else 2) for k in ('x', 'y', 's')))


def measure(f, mp4, ids=None):
    """Trả (issues theo cảnh {id: [(mức, mã, lúc, mô tả, None)]}, các dòng báo cáo)."""
    d = frames(mp4)
    tt = np.arange(len(d)) / RATE
    still = d < THR
    voiced = np.zeros(len(d), bool)
    reading = np.zeros(len(d), bool)
    issues, lines, tot_v, tot_s, moves_all = {}, [], 0, 0, 0
    lines.append('%-5s %6s %7s %8s %6s  %s' % ('cảnh', 'dài', 'đứng%', 'dài nhất', 'camera', 'ghi chú'))
    for r in f.rows:
        a0 = r['off'] / FPS
        a1 = a0 + r['dur']
        html, b, c = f.build(r)
        if r['v0'] is not None:
            spans = []
            for w in c.words:
                s, e = a0 + w['s'], a0 + w['e']
                if spans and s - spans[-1][1] < GAP:
                    spans[-1][1] = e
                else:
                    spans.append([s, e])
            for s, e in spans:
                voiced[(tt >= s) & (tt < e)] = True
        for s, e in b.get('doc', []):
            reading[(tt >= a0 + s) & (tt < a0 + e)] = True
        mv = cam_moves(b.get('cam') or [])
        moves_all += mv
        m = (tt >= a0) & (tt < a1)
        mv_ = m & voiced & ~reading
        st = still & mv_
        pct = 100.0 * st.sum() / max(1, mv_.sum())
        tot_v += mv_.sum()
        tot_s += st.sum()
        runs, cur = [], None
        for i in np.where(m)[0]:
            if still[i] and voiced[i] and not reading[i]:
                cur = [i, i] if cur is None else [cur[0], i]
            else:
                if cur:
                    runs.append(cur)
                cur = None
        if cur:
            runs.append(cur)
        longest = max([(q - p + 1) / RATE for p, q in runs], default=0)
        mine, notes = [], []
        for p, q in runs:
            ln = (q - p + 1) / RATE
            if ln >= STILL_MAX:
                msg = 'Hình đứng %.1f giây (%.1f–%.1f s) trong lúc có lời: quá khoảng 4 giây (luật 23)' % (ln, tt[p] - a0, tt[q] - a0)
                mine.append(('Nên sửa', 'DUNG_LAU', round(float(tt[p] - a0), 2), msg, None))
                notes.append('DUNG_LAU %.1f–%.1f s (%.1f s)' % (tt[p] - a0, tt[q] - a0, ln))
        if r['dur'] > CAM_MIN and mv == 0:
            mine.append(('Gợi ý', 'CAMERA', 0.0, 'Cảnh dài %.1f giây không có cú camera nào (luật 24: cảnh trên 8 giây có cú camera)' % r['dur'], None))
            notes.append('CAMERA: %.1f s không có cú camera' % r['dur'])
        if ids and r['id'] not in ids:
            continue
        issues[r['id']] = mine
        lines.append('%-5s %6.1f %6.0f%% %7.1fs %6d  %s' % (r['id'], r['dur'], pct, longest, mv, '; '.join(notes)))
    mins = max(1e-6, f.total / FPS / 60)
    lines.append('cả phim: đứng %.0f%% thời gian có lời; %d cú camera, %.1f cú mỗi phút' % (100.0 * tot_s / max(1, tot_v), moves_all, moves_all / mins))
    return issues, lines


def run(f, mp4=None, ids=None):
    mp4 = mp4 or latest_mp4(f)
    if not mp4 or not os.path.exists(mp4):
        print('dung: chưa có phim đã dựng trong %s; chạy lệnh film trước hoặc ghi đường dẫn phim' % f.out)
        return 1
    issues, lines = measure(f, mp4, ids)
    text = 'Hình đứng và camera · %s\n%s\n' % (os.path.basename(mp4), '\n'.join(lines))
    for sid, l in issues.items():
        for lv, code, t, msg, _ in l:
            text += '  [%s] %s · %s · %.2f s · %s\n' % (lv, code, sid, t, msg)
    d = os.path.join(f.out, 'check')
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'dung-%s.txt' % os.path.splitext(os.path.basename(mp4))[0]), 'w', encoding='utf-8').write(text)
    print(text)
    return 0

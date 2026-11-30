"""T7 · Khi chạy nền (LaunchAgent, SSH, màn hình khóa), Chromium còn dùng được GPU và ffmpeg còn dùng được Media Engine không.

Không gọi trực tiếp: t7_chay_nen.sh gọi file này trong từng ngữ cảnh.
    python3 t7_kiem_nen.py <tuong-tac|launchagent|ssh|khoa-man-hinh>
    python3 t7_kiem_nen.py --tong-hop
"""
import glob, json, os, subprocess, sys, time
import chung as C


def kiem(ngu_canh):
    os.environ.update({'AICHOCEO_GL': 'metal', 'AICHOCEO_CAP': 'png-fast'})
    from aichoceo import render as R
    from aichoceo.film import Film
    kq = {'ngu_canh': ngu_canh, 'luc': time.strftime('%Y-%m-%d %H:%M:%S')}
    try:
        from playwright.sync_api import sync_playwright
        from t2_gpu import JS_GPU
        with sync_playwright() as pw:
            b = R.launch(pw)
            kq['bo_ve'] = b.new_page().evaluate(JS_GPU)
            b.close()
    except Exception as e:
        kq['bo_ve'] = 'lỗi: %s' % str(e).splitlines()[0]
    try:
        d = C.chep_bai(C.VIDU, 't7_' + ngu_canh)
        f = Film(os.path.join(d, 'film.json'))
        r = f.by_id['C02']
        html, b_, c_ = f.build(r)
        s = R.Shooter(f.html_path(r, html))
        s.jpeg(0)
        t0 = time.perf_counter()
        for i in range(24):
            s.jpeg(i / 24.0)
        kq['ms_khung'] = round((time.perf_counter() - t0) / 24 * 1000, 1)
        s.close()
    except Exception as e:
        kq['ms_khung'] = 'lỗi: %s' % str(e).splitlines()[0]
    out = os.path.join(C.NHAP, 't7_vt_%s.mp4' % ngu_canh)
    p = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'testsrc2=size=1920x1080:rate=24', '-t', '4',
                        '-c:v', 'h264_videotoolbox', '-allow_sw', '0', '-q:v', '65', out], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    kq['media_engine'] = 'OK' if p.returncode == 0 else 'lỗi: %s' % (p.stdout.strip().splitlines() or ['?'])[-1][:160]
    with open(os.path.join(C.KQ, 't7_%s.json' % ngu_canh), 'w', encoding='utf-8') as fo:
        json.dump(kq, fo, ensure_ascii=False, indent=1)
    print(json.dumps(kq, ensure_ascii=False))


def tong_hop():
    hang, data = [], {}
    for p in sorted(glob.glob(os.path.join(C.KQ, 't7_*.json'))):
        if p.endswith('t7_chay_nen.json'):
            continue
        k = json.load(open(p, encoding='utf-8'))
        data[k['ngu_canh']] = k
        bv = k.get('bo_ve', '')
        hang.append((k['ngu_canh'], bv, 'GPU' if 'Apple' in bv and 'SwiftShader' not in bv else 'KHÔNG', k.get('ms_khung'), k.get('media_engine'), k.get('luc')))
    md = '## T7 · Chạy nền\n\n' + C.bang(['Ngữ cảnh', 'Bộ vẽ WebGL', 'GPU', 'ms/khung C02', 'Media Engine', 'Lúc'], hang)
    md += ('\nĐạt khi: ngữ cảnh launchagent (và khoa-man-hinh nếu có) cho GPU, Media Engine OK, ms/khung gần bằng tuong-tac. '
           'Nếu launchagent hay ssh mất GPU: worker phải chạy trong phiên đăng nhập của một tài khoản render luôn đăng nhập.\n')
    C.ghi('t7_chay_nen', data, md)


if __name__ == '__main__':
    if '--tong-hop' in sys.argv:
        tong_hop()
    else:
        kiem(sys.argv[1] if len(sys.argv) > 1 else 'tuong-tac')

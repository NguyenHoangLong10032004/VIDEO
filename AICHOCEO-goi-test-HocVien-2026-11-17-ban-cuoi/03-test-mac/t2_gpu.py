"""T2 · Chromium headless có dùng GPU của Mac không, và mỗi khung mất bao lâu.

Với mỗi chế độ: mở Chromium như kit mở, đọc tên bộ vẽ WebGL (Apple M… là GPU thật; SwiftShader là vẽ bằng phần mềm),
rồi vẽ và chụp 48 khung của hai cảnh mẫu: C02 (luồng việc, nhiều thẻ và chữ) và CA1 (chấm AI bằng shader).

    python3 t2_gpu.py            # mọi chế độ
    python3 t2_gpu.py --nhanh    # 12 khung mỗi cảnh
"""
import json, os, sys, time
import chung as C

JS_GPU = """(() => {
  const c = document.createElement('canvas');
  const gl = c.getContext('webgl2') || c.getContext('webgl');
  if (!gl) return 'không có WebGL';
  const e = gl.getExtension('WEBGL_debug_renderer_info');
  return e ? gl.getParameter(e.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER);
})()"""


def mot_che_do():
    """Chạy trong tiến trình con, với biến môi trường của chế độ đã đặt."""
    from aichoceo import render as R
    from aichoceo.film import Film
    n = 12 if C.NHANH else 48
    kq = {'che_do': R.mode_tag() or 'mac-dinh'}
    from playwright.sync_api import sync_playwright
    try:
        with sync_playwright() as pw:
            b = R.launch(pw)
            pg = b.new_page()
            kq['bo_ve'] = pg.evaluate(JS_GPU)
            b.close()
    except Exception as e:
        kq['bo_ve'] = 'lỗi: %s' % str(e).splitlines()[0]
        print(json.dumps(kq, ensure_ascii=False))
        return
    for ten, src, sid in [('C02 luồng việc', C.VIDU, 'C02'), ('CA1 shader', C.SHADER, 'CA1')]:
        d = C.chep_bai(src, 't2_%s_%s' % (sid, os.getpid()))
        f = Film(os.path.join(d, 'film.json'))
        r = f.by_id[sid]
        html, b_, c_ = f.build(r)
        hp = f.html_path(r, html)
        s = R.Shooter(hp)
        try:
            s.jpeg(0.0)                                # khởi động, không tính
            t0 = time.perf_counter()
            step = max(1, r['n'] // n)
            for i in range(n):
                s.jpeg((i * step) / 24.0)
            dt = time.perf_counter() - t0
        finally:
            s.close()
        kq[ten] = round(dt / n * 1000, 1)
    print(json.dumps(kq, ensure_ascii=False))


def main():
    hang, data = [], {}
    for ten, extra in C.CHE_DO.items():
        if extra.get('AICHOCEO_ENC') == 'vt':
            continue                                  # mã hóa không ảnh hưởng phép đo này
        rc, dt, out = C.chay([sys.executable, __file__, '--mot'] + (['--nhanh'] if C.NHANH else []), env=C.env_che_do(extra), cwd=C.HERE, timeout=900)
        line = next((ln for ln in reversed(out.splitlines()) if ln.startswith('{')), '')
        try:
            kq = json.loads(line)
        except ValueError:
            kq = {'bo_ve': 'lỗi (mã %d): %s' % (rc, out.strip().splitlines()[-1] if out.strip() else '')}
        data[ten] = kq
        bv = kq.get('bo_ve', '')
        gpu = 'GPU' if ('Apple' in bv and 'SwiftShader' not in bv) else ('phần mềm' if ('SwiftShader' in bv or 'llvmpipe' in bv) else '?')
        hang.append((ten, bv, gpu, kq.get('C02 luồng việc', '–'), kq.get('CA1 shader', '–')))
    md = '## T2 · Chromium có dùng GPU không\n\nms mỗi khung = vẽ + chụp một khung 1920 × 1080 (trung bình %d khung).\n\n' % (12 if C.NHANH else 48)
    md += C.bang(['Chế độ', 'Bộ vẽ WebGL', 'Loại', 'C02 ms/khung', 'CA1 shader ms/khung'], hang)
    md += '\nĐạt khi: ít nhất một chế độ có bộ vẽ "Apple M…" (GPU thật) và nhanh hơn chế độ A ở cảnh shader.\n'
    C.ghi('t2_gpu', data, md)


if __name__ == '__main__':
    if '--mot' in sys.argv:
        mot_che_do()
    else:
        main()

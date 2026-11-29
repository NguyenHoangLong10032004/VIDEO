"""T4 · Mã hóa: libx264 (CPU, kit đang dùng) so với Media Engine (h264/hevc/prores_videotoolbox).

Dựng 10 giây cảnh C02 thành một bản gốc không mất dữ liệu (FFV1), rồi mã hóa lại bằng từng bộ, đo thời gian, dung lượng,
SSIM và PSNR so với bản gốc, và ghép ảnh cắt vùng nhiều chữ nhất ở cỡ thật để xem bằng mắt (ket-qua/t4_so_sanh_chu.png).

    python3 t4_ma_hoa.py            # 240 khung
    python3 t4_ma_hoa.py --nhanh    # 48 khung
"""
import os, re, subprocess, sys, time
import numpy as np
import chung as C

BO = [
    ('x264 crf16 (clip của kit)', 'mp4', ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p'], False),
    ('x264 crf18 (bản ghép của kit)', 'mp4', ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p'], False),
    ('VT h264 q55', 'mp4', ['-c:v', 'h264_videotoolbox', '-allow_sw', '0', '-q:v', '55', '-pix_fmt', 'yuv420p'], True),
    ('VT h264 q65', 'mp4', ['-c:v', 'h264_videotoolbox', '-allow_sw', '0', '-q:v', '65', '-pix_fmt', 'yuv420p'], True),
    ('VT h264 q75', 'mp4', ['-c:v', 'h264_videotoolbox', '-allow_sw', '0', '-q:v', '75', '-pix_fmt', 'yuv420p'], True),
    ('VT h264 q85', 'mp4', ['-c:v', 'h264_videotoolbox', '-allow_sw', '0', '-q:v', '85', '-pix_fmt', 'yuv420p'], True),
    ('VT hevc q65', 'mp4', ['-c:v', 'hevc_videotoolbox', '-allow_sw', '0', '-q:v', '65', '-tag:v', 'hvc1', '-pix_fmt', 'yuv420p'], True),
    ('VT ProRes 422 HQ', 'mov', ['-c:v', 'prores_videotoolbox', '-profile:v', '3', '-pix_fmt', 'p210le'], True),
    ('ProRes 422 HQ phần mềm (prores_ks)', 'mov', ['-c:v', 'prores_ks', '-profile:v', '3', '-pix_fmt', 'yuv422p10le'], False),
]


def ban_goc(n):
    from aichoceo import render as R
    from aichoceo.film import Film
    d = C.chep_bai(C.VIDU, 't4')
    f = Film(os.path.join(d, 'film.json'))
    r = f.by_id['C02']
    html, b, c = f.build(r)
    s = R.Shooter(f.html_path(r, html))
    ref = os.path.join(d, 'goc.mkv')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '24', '-i', '-', '-c:v', 'ffv1', '-pix_fmt', 'bgr0', ref],
                          stdin=subprocess.PIPE)
    try:
        for i in range(n):
            s.set(min(i, r['n'] - 1) / 24.0)
            ff.stdin.write(s.pg.screenshot(type='png'))
    finally:
        s.close()
        ff.stdin.close()
        ff.wait()
    return d, ref


def do(enc, ref):
    p = subprocess.run(['ffmpeg', '-hide_banner', '-i', enc, '-i', ref, '-filter_complex',
                        '[0:v]split=2[a0][a1];[1:v]split=2[b0][b1];[a0][b0]ssim;[a1][b1]psnr', '-f', 'null', '-'],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    ssim = re.search(r'SSIM .*All:([\d.]+)', p.stdout)
    psnr = re.search(r'PSNR .*average:([\d.inf]+)', p.stdout)
    return (float(ssim.group(1)) if ssim else None), (psnr.group(1) if psnr else None)


def khung(path, k):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vf', 'select=eq(n\\,%d)' % k, '-vframes', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, np.uint8).reshape(1080, 1920, 3) if len(raw) == 1920 * 1080 * 3 else None


def vung_nhieu_chu(img, w=480, h=270):
    g = np.abs(np.diff(img.mean(axis=2), axis=1)).astype(np.float32)
    best, at = -1, (0, 0)
    for y in range(0, 1080 - h, 45):
        for x in range(0, 1920 - w - 1, 60):
            s = g[y:y + h, x:x + w].sum()
            if s > best:
                best, at = s, (x, y)
    return at


def main():
    n = 48 if C.NHANH else 240
    enc_co = C.ffmpeg_encoders()
    d, ref = ban_goc(n)
    hang, data, ra = [], {}, []
    for ten, ext, args, hw in BO:
        codec = args[1]
        if codec not in enc_co:
            hang.append((ten, 'có' if hw else 'không', 'bỏ qua: ffmpeg không có ' + codec, '', '', '', '', ''))
            continue
        out = os.path.join(d, re.sub(r'[^a-z0-9]+', '_', ten.lower()) + '.' + ext)
        t0 = time.perf_counter()
        p = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', ref] + args + [out], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        dt = time.perf_counter() - t0
        if p.returncode != 0:
            hang.append((ten, 'có' if hw else 'không', 'LỖI: ' + p.stdout.strip().splitlines()[-1][:120] if p.stdout.strip() else 'LỖI', '', '', '', '', ''))
            continue
        mb = os.path.getsize(out) / 1e6
        ssim, psnr = do(out, ref)
        data[ten] = dict(giay=round(dt, 2), fps=round(n / dt, 1), mb=round(mb, 2), mbps=round(mb * 8 / (n / 24.0), 1), ssim=ssim, psnr=psnr)
        hang.append((ten, 'có' if hw else 'không', 'OK', round(dt, 2), round(n / dt, 1), round(mb, 2), round(mb * 8 / (n / 24.0), 1),
                     '%s / %s' % ('%.4f' % ssim if ssim else '?', psnr)))
        ra.append((ten, out))

    # ảnh cắt vùng nhiều chữ, cỡ thật
    k = int(n * 0.7)
    g = khung(ref, k)
    if g is not None and ra:
        from PIL import Image, ImageDraw
        x, y = vung_nhieu_chu(g)
        tiles = [('Bản gốc', g)] + [(t, khung(p, k)) for t, p in ra]
        tiles = [(t, im) for t, im in tiles if im is not None]
        cols = 3
        rows = (len(tiles) + cols - 1) // cols
        sheet = Image.new('RGB', (cols * 490, rows * 300), (255, 255, 255))
        dr = ImageDraw.Draw(sheet)
        for i, (t, im) in enumerate(tiles):
            cx, cy = (i % cols) * 490, (i // cols) * 300
            sheet.paste(Image.fromarray(im[y:y + 270, x:x + 480]), (cx + 5, cy + 26))
            dr.text((cx + 6, cy + 6), t, fill=(0, 0, 0))
        sheet.save(os.path.join(C.KQ, 't4_so_sanh_chu.png'))

    md = '## T4 · Mã hóa: CPU so với Media Engine\n\n%d khung cảnh C02, 1920 × 1080, so với bản gốc không mất dữ liệu.\n\n' % n
    md += C.bang(['Bộ mã hóa', 'Phần cứng', 'Kết quả', 'Giây', 'Khung/giây', 'MB', 'Mbps', 'SSIM / PSNR'], hang)
    md += ('\nXem `t4_so_sanh_chu.png` (vùng nhiều chữ nhất, cỡ thật) để soi viền chữ và mảng màu phẳng.\n'
           'Đạt khi: có một mức VT h264 cho SSIM không thấp hơn x264 crf18 quá 0,002 và nhìn ảnh cắt không thấy viền chữ nhòe hay mảng màu vỡ. '
           'Ghi mức q thấp nhất đạt điều đó vào báo cáo; đó là giá trị đề xuất cho AICHOCEO_VTQ.\n')
    C.ghi('t4_ma_hoa', data, md)


if __name__ == '__main__':
    main()

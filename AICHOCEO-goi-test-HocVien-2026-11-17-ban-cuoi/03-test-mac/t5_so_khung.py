"""T5 · So từng khung phim dựng bằng GPU với phim dựng như hiện tại (chế độ A).

Lấy các phim T3 đã chép vào ket-qua/ (phim_<chế độ>.mp4). Với mỗi phim khác A: SSIM từng khung, khung lệch nhiều nhất,
và ảnh so (A | chế độ đó | chỗ khác nhau phóng 8 lần) của ba khung lệch nhất.

    python3 t5_so_khung.py
"""
import glob, os, re, subprocess
import numpy as np
import chung as C


def ssim_tung_khung(a, b, log):
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-i', b, '-i', a, '-lavfi', '[0:v][1:v]ssim=stats_file=%s' % log, '-f', 'null', '-'],
                   check=True)
    out = []
    for ln in open(log):
        m = re.search(r'n:(\d+).*All:([\d.]+)', ln)
        if m:
            out.append((int(m.group(1)) - 1, float(m.group(2))))
    return out


def lay(path, k):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vf', 'select=eq(n\\,%d)' % k, '-vframes', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, np.uint8).reshape(1080, 1920, 3).astype(np.int16)


def main():
    a = os.path.join(C.KQ, 'phim_A_mac_dinh.mp4')
    if not os.path.exists(a):
        print('Chưa có ket-qua/phim_A_mac_dinh.mp4: chạy t3_toc_do.py trước.')
        return 1
    from PIL import Image
    hang, data = [], {}
    for b in sorted(glob.glob(os.path.join(C.KQ, 'phim_*.mp4'))):
        if b == a:
            continue
        ten = os.path.basename(b)[5:-4]
        s = ssim_tung_khung(a, b, os.path.join(C.NHAP, 't5_%s.log' % ten))
        if not s:
            hang.append((ten, 'không đo được', '', '', ''))
            continue
        v = np.array([x[1] for x in s])
        thap = sorted(s, key=lambda x: x[1])[:3]
        anh = []
        for k, val in thap:
            fa, fb = lay(a, k), lay(b, k)
            diff = np.clip(np.abs(fa - fb).sum(axis=2) * 8, 0, 255).astype(np.uint8)
            row = np.concatenate([fa.astype(np.uint8), fb.astype(np.uint8), np.stack([diff] * 3, axis=2)], axis=1)
            p = os.path.join(C.KQ, 't5_%s_khung%04d.png' % (ten, k))
            Image.fromarray(row).resize((1920, 360)).save(p)
            anh.append(os.path.basename(p))
        data[ten] = dict(ssim_tb=float(v.mean()), ssim_thap=float(v.min()), duoi_098=int((v < 0.98).sum()), khung=len(v), anh=anh)
        hang.append((ten, '%.4f' % v.mean(), '%.4f (khung %d, %.2f s)' % (thap[0][1], thap[0][0], thap[0][0] / 24.0),
                     '%d / %d' % ((v < 0.98).sum(), len(v)), ', '.join(anh)))
    md = '## T5 · Khung dựng bằng GPU có khác bản hiện tại không\n\n'
    md += C.bang(['Chế độ so với A', 'SSIM trung bình', 'SSIM thấp nhất', 'Khung dưới 0,98', 'Ảnh so'], hang)
    md += ('\nMỗi ảnh so gồm: A | chế độ đó | chỗ khác nhau phóng 8 lần. B, C, E cùng mã hóa x264 nên phần khác là do cách vẽ; '
           'D còn khác cả bộ mã hóa.\nĐạt khi: SSIM trung bình từ 0,99 và không có khung nào lệch thấy bằng mắt (chữ, viền thẻ, shader chấm AI). '
           'Khung lệch thì gửi ảnh so về cho Bluebolt.\n')
    C.ghi('t5_so_khung', data, md)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

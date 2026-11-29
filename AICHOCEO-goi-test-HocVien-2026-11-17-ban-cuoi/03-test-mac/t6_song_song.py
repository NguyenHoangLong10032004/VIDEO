"""T6 · Chạy song song bao nhiêu tiến trình thì máy còn chịu được, và có nhanh thêm không.

Chạy K tiến trình cùng lúc (K = 1, 2, 3, 4, 6), mỗi tiến trình dựng cảnh C03 có motion blur 60° trong thư mục riêng.
Đo thời gian, số khung mỗi giây cộng lại, RAM đỉnh, và tiến trình nào chết. Kit từng ghi nhận ba tiến trình blur chạy
cùng lúc làm Chromium sập (trên máy đám mây nhỏ); bài này đo lại trên Mac.

    python3 t6_song_song.py                       # chế độ D nếu có VideoToolbox, không thì C
    python3 t6_song_song.py --che-do A_mac_dinh   # chọn chế độ khác (tên trong chung.CHE_DO)
    python3 t6_song_song.py --nhanh               # K = 1, 2
"""
import os, subprocess, sys, time
import chung as C

SID, N_KHUNG = 'C03', 131


def ten_che_do():
    if '--che-do' in sys.argv:
        return sys.argv[sys.argv.index('--che-do') + 1]
    return 'D_gpu_media_engine' if C.co_vt() else 'C_gpu_chup_nhanh'


def main():
    try:
        import psutil
    except ImportError:
        psutil = None
        print('Thiếu psutil (pip install psutil): không đo được RAM.')
    cd = ten_che_do()
    env = C.env_che_do(C.CHE_DO[cd])
    ks = [1, 2] if C.NHANH else [1, 2, 3, 4, 6]
    hang, data = [], {}
    for k in ks:
        dirs = [C.chep_bai(C.VIDU, 't6_k%d_%d' % (k, i)) for i in range(k)]
        print('· K = %d…' % k, flush=True)
        t0 = time.perf_counter()
        ps = [subprocess.Popen([sys.executable, '-m', 'aichoceo.film', 'film.json', 'render', SID, '--mb', '60'], env=env, cwd=d,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for d in dirs]
        peak, swap0 = 0.0, (psutil.swap_memory().used if psutil else 0)
        swap_peak = 0
        while any(p.poll() is None for p in ps):
            if psutil:
                peak = max(peak, psutil.virtual_memory().percent)
                swap_peak = max(swap_peak, psutil.swap_memory().used - swap0)
            time.sleep(0.5)
        dt = time.perf_counter() - t0
        loi = [p.stdout.read().strip().splitlines()[-1:] for p in ps if p.returncode != 0]
        ok = k - len(loi)
        data[k] = dict(giay=round(dt, 1), ok=ok, ram_dinh_pct=peak, swap_tang_gb=round(swap_peak / 2 ** 30, 2), loi=loi)
        hang.append((k, '%d/%d' % (ok, k), round(dt, 1), round(ok * N_KHUNG / dt, 2), '%.0f%%' % peak if psutil else '?',
                     '%.2f' % (swap_peak / 2 ** 30) if psutil else '?', '; '.join(' '.join(x) for x in loi)[:120]))
    md = '## T6 · Chạy song song (chế độ %s, cảnh %s có blur 60°, %d khung mỗi tiến trình)\n\n' % (cd, SID, N_KHUNG)
    md += C.bang(['K tiến trình', 'Xong', 'Giây', 'Khung/giây cộng lại', 'RAM đỉnh', 'Swap tăng (GB)', 'Lỗi'], hang)
    md += ('\nĐạt khi: tìm được K lớn nhất mà mọi tiến trình xong, không dùng swap đáng kể, và khung/giây cộng lại còn tăng. '
           'Ghi K đó vào báo cáo; đó là số khe GPU của bộ chia khe khi Mac dùng chung.\n')
    C.ghi('t6_song_song', data, md)


if __name__ == '__main__':
    main()

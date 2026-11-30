"""T8 · Trọn đường đi của một bài: tự kiểm, rồi xuất final có blur 60° và bản 720p, ở chế độ phần cứng (Học Viện không dùng After Effects nên không xuất master ProRes).

1. `check` phim ví dụ ở chế độ A và ở chế độ phần cứng: kết luận phải giống nhau (Đạt) và cùng danh sách lỗi.
2. `film --ban final --mb 60 --720` ở chế độ phần cứng; chép final và 720p vào ket-qua/.

    python3 t8_phim_vi_du.py
    python3 t8_phim_vi_du.py --nhanh   # chỉ bước 1
"""
import os, re, shutil, sys
import chung as C


def kl(out):
    m = re.search(r'Tự kiểm [^:]+: (\S+(?: \S+ \S+)?) · Chặn (\d+) · Nên sửa (\d+)', out)
    return (m.group(1), int(m.group(2)), int(m.group(3))) if m else ('không đọc được', -1, -1)


def main():
    best = 'D_gpu_media_engine' if C.co_vt() else 'C_gpu_chup_nhanh'
    hang, data = [], {}
    for ten in ('A_mac_dinh', best):
        d = C.chep_bai(C.VIDU, 't8_check_' + ten)
        print('· check %s…' % ten, flush=True)
        rc, dt, out = C.chay([sys.executable, '-m', 'aichoceo.film', 'film.json', 'check'], env=C.env_che_do(C.CHE_DO[ten]), cwd=d, timeout=3600, quiet=True)
        v, nb, ns = kl(out)
        data['check ' + ten] = dict(ket_luan=v, chan=nb, nen_sua=ns, giay=round(dt, 1))
        hang.append(('check', ten, v, 'Chặn %d · Nên sửa %d' % (nb, ns), round(dt, 1), ''))
    if not C.NHANH:
        d = C.chep_bai(C.VIDU, 't8_final')
        print('· xuất final %s (blur 60°, 720p)…' % best, flush=True)
        env = C.env_che_do(C.CHE_DO[best])
        rc, dt, out = C.chay([sys.executable, '-m', 'aichoceo.film', 'film.json', 'film', '--ban', 'final', '--mb', '60', '--720'], env=env, cwd=d, timeout=7200)
        ra = []
        for suf in ('-mb60.mp4', '-mb60-720.mp4'):
            p = os.path.join(d, 'out', 'vi-du-kit-ban-final' + suf)
            if os.path.exists(p):
                ra.append('%s (%.1f MB)' % (os.path.basename(p), os.path.getsize(p) / 1e6))
                if suf.endswith('.mp4'):
                    shutil.copy(p, os.path.join(C.KQ, 'final_' + best + suf))
        khung_trong = 'không' if 'không có khung trống' in out else 'CÓ, xem log'
        data['final ' + best] = dict(ma_thoat=rc, giay=round(dt, 1), file=ra, khung_trong=khung_trong, thu_muc_ra=os.path.join(d, 'out'))
        hang.append(('final blur 60°', best, 'OK' if rc == 0 else 'LỖI', 'khung trống: %s' % khung_trong, round(dt, 1), '; '.join(ra)))
    md = '## T8 · Trọn một bài\n\n' + C.bang(['Bước', 'Chế độ', 'Kết quả', 'Chi tiết', 'Giây', 'File ra'], hang)
    md += ('\nĐạt khi: hai lần check cùng kết luận và cùng số lỗi (đổi cách vẽ không làm đổi bố cục); final ra đủ hai file (1080p, 720p), không khung trống. '
           'Mở final và 720p trên điện thoại xem bằng mắt.\n')
    C.ghi('t8_phim_vi_du', data, md)


if __name__ == '__main__':
    main()

"""T3 · Tốc độ dựng phim ví dụ (22,75 giây, 3 cảnh) ở từng chế độ, và tốc độ motion blur 60°.

Mỗi chế độ dựng trong một thư mục riêng (không dùng cache của nhau). Phim ra được chép vào ket-qua/ để T5 so khung
và để người test xem bằng mắt.

    python3 t3_toc_do.py            # A, B, C, D (nếu có VideoToolbox), E; blur trên C02 ở A, D, D + MLX
    python3 t3_toc_do.py --nhanh    # chỉ A và C; blur trên C03
"""
import os, shutil, sys
import chung as C


def main():
    che_do = dict(C.CHE_DO)
    if not C.co_vt():
        che_do.pop('D_gpu_media_engine', None)
    if C.NHANH:
        che_do = {k: v for k, v in che_do.items() if k in ('A_mac_dinh', 'C_gpu_chup_nhanh')}
    hang, data = [], {}
    base = None
    for ten, extra in che_do.items():
        d = C.chep_bai(C.VIDU, 't3_' + ten)
        log = os.path.join(d, 'thoi-gian.jsonl')
        env = C.env_che_do(dict(extra, AICHOCEO_DO_THOI_GIAN=log))
        print('· %s: dựng phim…' % ten, flush=True)
        rc, dt, out = C.chay([sys.executable, '-m', 'aichoceo.film', 'film.json', 'film', '--ban', ten], env=env, cwd=d, timeout=3600)
        tg = C.doc_thoi_gian(log)
        ve, chup, khung = sum(x['ve'] for x in tg), sum(x['chup'] for x in tg), sum(x['khung'] for x in tg)
        mp4 = os.path.join(d, 'out', 'vi-du-kit-ban-%s.mp4' % ten)
        if rc == 0 and os.path.exists(mp4):
            shutil.copy(mp4, os.path.join(C.KQ, 'phim_%s.mp4' % ten))
        if ten == 'A_mac_dinh' and rc == 0:
            base = dt
        data[ten] = dict(ma_thoat=rc, giay=round(dt, 1), ve=round(ve, 1), chup=round(chup, 1), khung=khung,
                         loi=out.strip().splitlines()[-1] if rc else '')
        hang.append((ten, 'OK' if rc == 0 else 'LỖI', round(dt, 1), ('%.2f×' % (base / dt)) if (base and rc == 0) else '–',
                     round(ve, 1), round(chup, 1), round((ve + chup) / khung * 1000, 1) if khung else '–'))

    # motion blur 60° trên một cảnh
    sid = 'C03' if C.NHANH else 'C02'
    blur = [('A_mac_dinh', {})]
    if not C.NHANH:
        if C.co_vt():
            blur.append(('D_gpu_media_engine', C.CHE_DO['D_gpu_media_engine']))
            if C.co_mlx():
                blur.append(('D + MLX', dict(C.CHE_DO['D_gpu_media_engine'], AICHOCEO_MB_BACKEND='mlx')))
        else:
            blur.append(('C_gpu_chup_nhanh', C.CHE_DO['C_gpu_chup_nhanh']))
    else:
        blur.append(('C_gpu_chup_nhanh', C.CHE_DO['C_gpu_chup_nhanh']))
    hb, b0 = [], None
    for ten, extra in blur:
        d = C.chep_bai(C.VIDU, 't3_blur_' + ten.replace(' ', '').replace('+', '_'))
        log = os.path.join(d, 'thoi-gian.jsonl')
        print('· blur %s %s…' % (sid, ten), flush=True)
        rc, dt, out = C.chay([sys.executable, '-m', 'aichoceo.film', 'film.json', 'render', sid, '--mb', '60'],
                             env=C.env_che_do(dict(extra, AICHOCEO_DO_THOI_GIAN=log)), cwd=d, timeout=3600)
        tg = C.doc_thoi_gian(log)
        x = tg[-1] if tg else {}
        if b0 is None and rc == 0:
            b0 = dt
        data['blur ' + ten] = dict(ma_thoat=rc, giay=round(dt, 1), **{k: x.get(k) for k in ('ve', 'chup', 'cong', 'khung', 'mau')})
        hb.append((ten, 'OK' if rc == 0 else 'LỖI', round(dt, 1), ('%.2f×' % (b0 / dt)) if (b0 and rc == 0) else '–',
                   *[round(x[k], 1) if isinstance(x.get(k), float) else x.get(k, '–') for k in ('ve', 'chup', 'cong')], x.get('mau', '–')))

    md = '## T3 · Tốc độ dựng\n\n### Phim ví dụ (22,75 giây, 546 khung), không blur\n\n'
    md += C.bang(['Chế độ', 'Kết quả', 'Tổng (giây)', 'Nhanh hơn A', 'Vẽ (giây)', 'Chụp (giây)', 'ms/khung (vẽ + chụp)'], hang)
    md += '\nTổng gồm cả ghép cảnh, trộn tiếng và đo hình đứng (chạy trên CPU ở mọi chế độ).\n'
    md += '\n### Motion blur 60° trên cảnh %s (12 mẫu mỗi khung)\n\n' % sid
    md += C.bang(['Chế độ', 'Kết quả', 'Tổng (giây)', 'Nhanh hơn A', 'Vẽ', 'Chụp', 'Cộng mẫu', 'Số lần chụp'], hb)
    md += '\nCột Cộng mẫu là thời gian giải nén và cộng 12 mẫu. Nếu cột này nhỏ so với Chụp, cộng trên GPU (MLX) không đáng làm.\n'
    C.ghi('t3_toc_do', data, md)


if __name__ == '__main__':
    main()

"""Phần dùng chung của bộ test Mac: đường dẫn, chạy lệnh, ghi kết quả, kiểm phần cứng."""
import json, os, platform, shutil, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.environ.get('KIT') or os.path.normpath(os.path.join(HERE, '..', '02-kit', 'aichoceo-kit'))
VIDU = os.path.join(KIT, 'examples', 'vi-du')
SHADER = os.path.join(KIT, 'examples', 'shader')
KQ = os.path.join(HERE, 'ket-qua')
NHAP = os.path.join(HERE, '_nhap')            # thư mục làm việc, xóa được
os.makedirs(KQ, exist_ok=True)
os.makedirs(NHAP, exist_ok=True)
if KIT not in sys.path:
    sys.path.insert(0, KIT)

NHANH = '--nhanh' in sys.argv                 # chạy ít khung, chỉ để thử bộ test có chạy không

# Các chế độ đem so. Tên ngắn dùng trong bảng kết quả.
CHE_DO = {
    'A_mac_dinh': {},
    'B_gpu': {'AICHOCEO_GL': 'metal'},
    'C_gpu_chup_nhanh': {'AICHOCEO_GL': 'metal', 'AICHOCEO_CAP': 'png-fast'},
    'D_gpu_media_engine': {'AICHOCEO_GL': 'metal', 'AICHOCEO_CAP': 'png-fast', 'AICHOCEO_ENC': 'vt'},
    'E_gpu_headless_moi': {'AICHOCEO_GL': 'metal', 'AICHOCEO_HEADLESS': 'new', 'AICHOCEO_CAP': 'png-fast'},
}
KHOA = ('AICHOCEO_GL', 'AICHOCEO_HEADLESS', 'AICHOCEO_CAP', 'AICHOCEO_MB_BACKEND', 'AICHOCEO_ENC', 'AICHOCEO_VTQ', 'AICHOCEO_MASTER')


def la_mac():
    return platform.system() == 'Darwin'


def env_che_do(extra):
    e = {k: v for k, v in os.environ.items() if k not in KHOA}
    e.update(extra)
    e['PYTHONPATH'] = KIT + os.pathsep + e.get('PYTHONPATH', '')
    return e


def chay(cmd, env=None, cwd=None, timeout=None, quiet=False):
    """Chạy lệnh, trả (mã thoát, giây, đuôi log)."""
    t0 = time.perf_counter()
    p = subprocess.run(cmd, env=env, cwd=cwd, timeout=timeout, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    dt = time.perf_counter() - t0
    if not quiet and p.returncode != 0:
        print(p.stdout[-3000:])
    return p.returncode, dt, p.stdout


def ffmpeg_encoders():
    try:
        out = subprocess.run(['ffmpeg', '-hide_banner', '-encoders'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True).stdout
    except FileNotFoundError:
        return set()
    return {ln.split()[1] for ln in out.splitlines() if ln.startswith(' V') and len(ln.split()) > 1}


def co_vt():
    return 'h264_videotoolbox' in ffmpeg_encoders()


def co_mlx():
    try:
        import mlx.core  # noqa: F401
        return True
    except Exception:
        return False


def chep_bai(src, ten):
    """Chép một phim ví dụ sang thư mục nháp riêng (cache clip riêng)."""
    d = os.path.join(NHAP, ten)
    if os.path.exists(d):
        shutil.rmtree(d)
    shutil.copytree(src, d)
    return d


def ghi(ten, data, md):
    with open(os.path.join(KQ, ten + '.json'), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    with open(os.path.join(KQ, ten + '.md'), 'w', encoding='utf-8') as f:
        f.write(md.rstrip() + '\n')
    print(md)


def bang(cot, hang):
    s = '| ' + ' | '.join(cot) + ' |\n|' + '---|' * len(cot) + '\n'
    for h in hang:
        s += '| ' + ' | '.join(str(x) for x in h) + ' |\n'
    return s


def doc_thoi_gian(path):
    out = []
    if os.path.exists(path):
        for ln in open(path, encoding='utf-8'):
            try:
                out.append(json.loads(ln))
            except ValueError:
                pass
    return out

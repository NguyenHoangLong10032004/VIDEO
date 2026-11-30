"""T1 · Môi trường: máy, chip, RAM, phiên bản các công cụ, có VideoToolbox và MLX không.

    python3 t1_moi_truong.py
"""
import os, platform, subprocess, sys
import chung as C


def sh(cmd):
    try:
        return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, timeout=30).stdout.strip()
    except Exception:
        return ''


def main():
    d = {'he_dieu_hanh': platform.platform(), 'kien_truc': platform.machine(), 'python': sys.version.split()[0]}
    if C.la_mac():
        d['chip'] = sh(['sysctl', '-n', 'machdep.cpu.brand_string'])
        d['ram_gb'] = round(int(sh(['sysctl', '-n', 'hw.memsize']) or 0) / 2 ** 30, 1)
        d['macos'] = sh(['sw_vers', '-productVersion'])
        d['so_nhan'] = sh(['sysctl', '-n', 'hw.ncpu'])
        hw = sh(['system_profiler', 'SPHardwareDataType'])
        d['may'] = next((ln.split(':', 1)[1].strip() for ln in hw.splitlines() if 'Model Name' in ln), '')
        disp = sh(['system_profiler', 'SPDisplaysDataType'])
        d['gpu_nhan'] = next((ln.split(':', 1)[1].strip() for ln in disp.splitlines() if 'Total Number of Cores' in ln), '')
    else:
        d['chip'] = platform.processor()
        d['so_nhan'] = os.cpu_count()
    d['ffmpeg'] = (sh(['ffmpeg', '-version']).splitlines() or [''])[0]
    enc = C.ffmpeg_encoders()
    d['ffmpeg_videotoolbox'] = sorted(e for e in enc if 'videotoolbox' in e)
    try:
        from importlib.metadata import version
        d['playwright'] = version('playwright')
        d['numpy'] = version('numpy')
    except Exception as e:
        d['playwright'] = 'lỗi: %s' % e
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            d['chromium'] = b.version
            b.close()
    except Exception as e:
        d['chromium'] = 'lỗi: %s' % e
    d['mlx'] = C.co_mlx()
    try:
        import sherpa_onnx  # noqa: F401
        d['sherpa_onnx'] = True
    except Exception:
        d['sherpa_onnx'] = False
    import aichoceo
    d['kit'] = aichoceo.VERSION

    van_de = []
    if C.la_mac() and d['kien_truc'] != 'arm64':
        van_de.append('Không phải Apple Silicon: -q:v của VideoToolbox và MLX không chạy.')
    if C.la_mac() and 'h264_videotoolbox' not in d['ffmpeg_videotoolbox']:
        van_de.append('ffmpeg không có h264_videotoolbox: cài lại bằng `brew install ffmpeg`.')
    if str(d['chromium']).startswith('lỗi'):
        van_de.append('Chromium của Playwright không chạy: `python -m playwright install chromium`.')
    md = '## T1 · Môi trường\n\n' + C.bang(['Mục', 'Giá trị'], [(k, v) for k, v in d.items()])
    md += '\n' + ('\n'.join('- **Cần xử lý:** ' + x for x in van_de) if van_de else '- Đủ công cụ để chạy các test sau.') + '\n'
    d['van_de'] = van_de
    C.ghi('t1_moi_truong', d, md)
    return 1 if van_de else 0


if __name__ == '__main__':
    sys.exit(main())

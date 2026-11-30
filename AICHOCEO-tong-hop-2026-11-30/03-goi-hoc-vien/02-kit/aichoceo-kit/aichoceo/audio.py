"""Âm thanh: giọng đọc, đo độ to (LUFS), hạn đỉnh, nhạc né giọng, ghép vào video.

Tiếng hiệu ứng nằm ở tieng.py (từ điển âm thanh, AD duyệt 04/11): sfx=[(lúc, 'vao_khung'), (lúc, 'dau_tich', -3), …].
Các hàm tiếng tạm bên dưới (pop, tick, whoosh, chime, flip, drop, low) chỉ còn cho cảnh cũ; film.py đổi chúng sang tiếng mới."""
import subprocess, wave
import numpy as np

SR = 48000
_rng = np.random.default_rng(7)


def env(n, attack, decay):
    t = np.arange(n) / SR
    return np.clip(t / max(attack, 1e-4), 0, 1) * np.exp(-t / decay)


def bandnoise(n, lo, hi):
    x = _rng.standard_normal(n)
    X = np.fft.rfft(x)
    fr = np.fft.rfftfreq(n, 1 / SR)
    X[(fr < lo) | (fr > hi)] = 0
    y = np.fft.irfft(X, n)
    return y / (np.abs(y).max() + 1e-9)


def tick():
    n = int(0.06 * SR); t = np.arange(n) / SR
    s = 0.55 * np.sin(2 * np.pi * 2900 * t) * env(n, 0.0005, 0.012) + 0.35 * np.sin(2 * np.pi * 1450 * t) * env(n, 0.0005, 0.02)
    return (s + _rng.standard_normal(n) * env(n, 0.0002, 0.0015) * 0.4) * 0.5


def pop():
    n = int(0.22 * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * np.cumsum(260 + 640 * (1 - np.exp(-t / 0.025))) / SR
    return (np.sin(ph) * env(n, 0.002, 0.06) + 0.25 * np.sin(2 * ph) * env(n, 0.002, 0.03)) * 0.75


def whoosh(dur=0.8):
    n = int(dur * SR); t = np.arange(n) / SR
    return bandnoise(n, 400, 4500) * (t / dur) ** 2.2 * np.clip((dur - t) / 0.05, 0, 1) * 0.4


def chime(f0=880):
    n = int(1.4 * SR); t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f0 * t) + 0.5 * np.sin(2 * np.pi * f0 * 1.5 * t) + 0.25 * np.sin(2 * np.pi * f0 * 2.01 * t)) * env(n, 0.004, 0.35)
    return s * 0.45 / 1.75


def flip():
    n = int(0.28 * SR); t = np.arange(n) / SR
    return bandnoise(n, 900, 5000) * np.sin(np.pi * t / t[-1]) ** 2 * 0.35


def drop():
    n = int(0.4 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(620 * np.exp(-t / 0.18) + 150) / SR) * env(n, 0.003, 0.16) * 0.4


def low():
    n = int(0.9 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 98 * t) * env(n, 0.01, 0.25) + 0.3 * np.sin(2 * np.pi * 196 * t) * env(n, 0.01, 0.12)) * 0.5


SFX = {'tick': tick, 'pop': pop, 'whoosh': whoosh, 'chime': chime, 'flip': flip, 'drop': drop, 'low': low}


def place(buf, clip, at):
    i = int(round(at * SR))
    if i < 0:
        clip, i = clip[-i:], 0
    j = min(len(buf), i + len(clip))
    if j > i:
        buf[i:j] += clip[:j - i]


def load(path, sr=SR):
    """Đọc file âm thanh bất kỳ (wav, mp3, m4a…) thành mono float."""
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, '<i2').astype(float) / 32768


def level_db(x, hop=0.01):
    h = int(hop * SR); m = len(x) // h
    return 20 * np.log10(np.sqrt(np.mean(x[:m * h].reshape(m, h) ** 2, 1)) + 1e-9)


def snap_to_silence(env_db, b, lo=None, hi=None, thr=-60, min_run=0.06):
    """Điểm cắt gần ranh giới b nhất nằm giữa một khoảng lặng (dưới thr dB, dài từ min_run giây), để không cắt giữa chữ
    và không để sót đầu chữ của câu sau (lỗi Bài 2, 31/10). Không có khoảng lặng thì lấy chỗ nhỏ nhất quanh b."""
    lo = max(0.0, b - 1.2) if lo is None else lo
    hi = b + 0.6 if hi is None else hi
    i0, i1 = int(lo * 100), min(len(env_db), int(hi * 100))
    sil = env_db[i0:i1] < thr
    runs, k = [], 0
    while k < len(sil):
        if sil[k]:
            j = k
            while j < len(sil) and sil[j]:
                j += 1
            if j - k >= int(min_run * 100):
                runs.append(((i0 + k) / 100, (i0 + j) / 100))
            k = j
        else:
            k += 1
    if runs:
        d = lambda r: 0.0 if r[0] <= b <= r[1] else min(abs(b - r[0]), abs(b - r[1]))
        r = min(runs, key=d)
        return b if (d(r) == 0 and r[1] - r[0] > 1.0) else (r[0] + r[1]) / 2
    a0, a1 = max(0, int((b - 0.3) * 100)), min(len(env_db), int((b + 0.3) * 100))
    return (a0 + int(np.argmin(env_db[a0:a1]))) / 100 if a1 > a0 else b


def fade(seg, ms=10):
    k = min(int(ms / 1000 * SR), len(seg) // 2)
    if k > 0:
        seg[:k] *= np.linspace(0, 1, k); seg[-k:] *= np.linspace(1, 0, k)
    return seg


def write_wav(path, x, channels=1):
    peak = np.abs(x).max() if len(x) else 0
    if peak > 0.98:
        x = x * 0.98 / peak
    pcm = (np.clip(x, -1, 1) * 32767).astype('<i2')
    if channels == 2:
        pcm = np.stack([pcm, pcm], 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(channels); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


def duck(music, voice, db=-10.0, attack=0.12, release=0.6, look=0.15):
    """Nhạc né giọng (chốt 04/11, bản C): hạ db khi có giọng, nhìn trước look giây để xuống trước chữ đầu, lên lại chậm khi giọng nghỉ.
    Khoảng nghỉ ngắn giữa chữ (dưới 0,25 giây) không làm nhạc nhảy lên."""
    from scipy.ndimage import maximum_filter1d
    lv = level_db(voice)
    on = maximum_filter1d((lv > -45).astype(float), size=25)
    k = int(look / 0.01)
    on = np.concatenate([on[k:], np.zeros(k)]) if k else on
    g = np.ones(len(on))
    a, r = 0.01 / attack, 0.01 / release
    cur = 1.0
    tgt_on = 10 ** (db / 20)
    for i, o in enumerate(on):
        tgt = tgt_on if o else 1.0
        cur += (tgt - cur) * (a if tgt < cur else r)
        g[i] = cur
    gain = np.repeat(g, int(0.01 * SR))
    gain = np.pad(gain, (0, max(0, len(music) - len(gain))), constant_values=g[-1] if len(g) else 1)[:len(music)]
    return music * gain


def mux(video, wav, out, aac='192k'):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', video, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', aac, '-shortest', out], check=True)


# ---------------------------------------------------------------- độ to theo ITU-R BS.1770 (LUFS) và hạn đỉnh
_KW = (([1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]),
       ([1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]))     # lọc K ở 48 kHz


def lufs(x):
    """Độ to tích hợp (LUFS) của tín hiệu mono 48 kHz, có cổng −70 LUFS và cổng tương đối −10 LU. Im lặng trả −inf."""
    from scipy.signal import lfilter
    y = np.asarray(x, float)
    for b, a in _KW:
        y = lfilter(b, a, y)
    n, h = int(0.4 * SR), int(0.1 * SR)
    if len(y) < n:
        return float('-inf')
    z = np.array([np.mean(y[i:i + n] ** 2) for i in range(0, len(y) - n + 1, h)])
    l = -0.691 + 10 * np.log10(z + 1e-20)
    z = z[l > -70]
    if not len(z):
        return float('-inf')
    zr = z[-0.691 + 10 * np.log10(z) > -0.691 + 10 * np.log10(z.mean()) - 10]
    return float(-0.691 + 10 * np.log10(zr.mean()))


def limit(x, ceil_db=-1.5):
    """Hạn đỉnh nhìn trước 3 ms, nhả 50 ms: chặn đỉnh của giọng mà không méo."""
    from scipy.ndimage import maximum_filter1d
    thr = 10 ** (ceil_db / 20)
    need = np.minimum(1, thr / (np.abs(x) + 1e-9))
    g = -maximum_filter1d(-need, size=int(0.003 * SR) * 2 + 1)
    a = np.exp(-1 / (0.05 * SR))
    sm = np.empty_like(g)
    p = 1.0
    for i in range(len(g)):
        p = g[i] if g[i] < p else a * p + (1 - a) * g[i]
        sm[i] = p
    return x * sm

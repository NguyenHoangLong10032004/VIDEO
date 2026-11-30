"""Từ điển âm thanh của khóa (AD duyệt cả chín tiếng 04/11, độ to "Vừa"): mỗi tiếng đúng một nghĩa cho cả 40 bài.

Trong cảnh: sfx=[(lúc, 'tên'), …] hoặc (lúc, 'tên', dB) để nhỏ hơn mức chuẩn (dB âm, ví dụ −3). Mức chuẩn của từng tiếng ở GAIN
(dB trên tiếng đã chuẩn đỉnh −1 dBFS, giọng đọc −16 LUFS); film.py trộn đúng các mức này.

  vao_khung     thẻ chính vào khung (chỉ thẻ chính; thẻ phụ, chữ, nhãn vào im lặng)
  ai_lam_viec   chấm AI đang làm (đặt lúc hạt bắt đầu bay; dài 1,4 giây)
  ai_xong       AI xong, kết quả ra: chữ ký âm thanh của chấm AI (Sol → Rê)
  dau_tich      dấu tích kiểm chứng của người (gõ gỗ ấm, thấp hơn tiếng AI)
  loi           lỗi có thể có (gõ trầm, nghẹt; không phải còi)
  chuyen_chang  dữ liệu sang chặng sau: chấm dữ liệu chạy trên dây, camera sang chặng
  cua_cuon_mo   cửa cuốn lên (nhịp phán đoán)
  cua_cuon_ket  cửa cuốn kẹt
  chuyen_nhip   sang nhịp mới, khung chuyển mục (đặt sớm 0,25 giây trước cú cắt vì hợp âm mở dần)

Luật: không dùng một tiếng cho hai việc; chữ, nhãn, giả định, câu chốt, dấu tích tổng kết vào im lặng; mỗi chặng tối đa hai tiếng,
cách nhau ít nhất 0,25 giây; không tiếng gõ phím, còi báo, tiếng "bang". Tổng hợp bằng numpy/scipy, chung một hồi âm phòng nhỏ."""

import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
RNG = np.random.default_rng(11)


def tt(d):
    return np.arange(int(d * SR)) / SR


def flt(x, kind, f):
    sos = butter(2, f, btype=kind, fs=SR, output='sos')
    return sosfilt(sos, x)


def env_exp(t, a, d):
    return np.clip(t / max(a, 1e-4), 0, 1) * np.exp(-np.maximum(t - a, 0) / d)


def pad(x, d):
    n = int(d * SR)
    return np.concatenate([x, np.zeros(max(0, n - len(x)))])[:max(n, len(x))]


_IR = None


def room(x, wet=0.18, tail=0.9):
    """Hồi âm phòng nhỏ chung cho mọi tiếng: nhiễu tắt dần, lọc thấp."""
    global _IR
    if _IR is None:
        t = tt(tail)
        ir = RNG.standard_normal(len(t)) * np.exp(-t / 0.22)
        ir = flt(ir, 'lowpass', 5200)
        ir[:int(0.012 * SR)] = 0                     # trễ đầu 12 ms
        _IR = ir / np.sqrt((ir ** 2).sum())
    x = x.copy()
    nf = int(0.02 * SR)
    x[-nf:] *= np.linspace(1, 0, nf) ** 2             # tắt êm 20 ms cuối, tránh tiếng tách ở chỗ cắt
    y = np.concatenate([x, np.zeros(int(tail * SR))])
    w = fftconvolve(y, _IR)[:len(y)]
    out = (1 - wet) * y + wet * w
    nt = int(0.08 * SR)
    out[-nt:] *= np.linspace(1, 0, nt)
    return out


def norm(x, peak_db=-1.0):
    return x / (np.abs(x).max() + 1e-12) * 10 ** (peak_db / 20)


def fm_bell(f, d=0.9, ratio=2.0, index=1.3, idec=0.12, dec=0.35):
    t = tt(d)
    I = index * np.exp(-t / idec)
    y = np.sin(2 * np.pi * f * t + I * np.sin(2 * np.pi * f * ratio * t))
    y += 0.25 * np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-t / (dec * 0.5))
    y = y * env_exp(t, 0.004, dec)
    nf = int(0.03 * SR)
    y[-nf:] *= np.linspace(1, 0, nf)
    return y


# ---------------------------------------------------------------- 1. thẻ chính vào khung
def vao_khung():
    t = tt(0.22)
    f = 340 + 180 * np.exp(-t / 0.03)
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(ph) * env_exp(t, 0.004, 0.07)
    y += 0.25 * flt(RNG.standard_normal(len(t)), 'bandpass', [1500, 4000]) * env_exp(t, 0.0005, 0.006)
    return norm(room(flt(y, 'lowpass', 3500), 0.12))


# ---------------------------------------------------------------- 2. chấm AI đang làm (hạt sáng lấp lánh)
def ai_lam_viec(d=1.4):
    t = tt(d)
    air = flt(RNG.standard_normal(len(t)), 'bandpass', [3500, 9000]) * 0.05
    air *= (0.6 + 0.4 * np.sin(2 * np.pi * 5.5 * t)) * np.minimum(1, t / 0.2) * np.minimum(1, (d - t) / 0.35)
    y = air
    notes = [1175, 1319, 1568, 1760, 1976, 2349]       # D6 E6 G6 A6 B6 D7 (ngũ cung)
    k = 0.06
    while k < d - 0.2:
        f = notes[RNG.integers(len(notes))]
        g = fm_bell(f, 0.25, ratio=3.0, index=0.6, idec=0.03, dec=0.06) * (0.35 + 0.3 * RNG.random())
        g *= min(1, k / 0.25) * min(1, (d - k) / 0.4)
        i = int(k * SR)
        y[i:i + len(g)] += g[:len(y) - i]
        k += 0.045 + 0.05 * RNG.random()
    return norm(room(y, 0.32))


# ---------------------------------------------------------------- 3. AI xong (chữ ký chấm AI): hai nốt đi lên
def ai_xong():
    a = fm_bell(784, 1.0, ratio=2.0, index=1.1, dec=0.32)        # G5
    b = fm_bell(1175, 1.1, ratio=2.0, index=1.0, dec=0.42)       # D6
    y = pad(a, 1.3)
    i = int(0.09 * SR)
    y[i:i + len(b)] += 0.85 * b[:len(y) - i]
    return norm(room(y, 0.26))


# ---------------------------------------------------------------- 4. dấu tích (người kiểm chứng): gõ gỗ ấm, thấp hơn tiếng AI
def dau_tich():
    t = tt(0.5)
    wood = np.sin(2 * np.pi * 1050 * t) * env_exp(t, 0.001, 0.022)
    wood += 0.5 * np.sin(2 * np.pi * 1640 * t) * env_exp(t, 0.001, 0.014)
    click = flt(RNG.standard_normal(len(t)), 'bandpass', [1800, 3200]) * env_exp(t, 0.0003, 0.004)
    warm = 0.35 * np.sin(2 * np.pi * 392 * t) * env_exp(t, 0.006, 0.16)     # G4
    y = wood + 0.4 * click + warm
    return norm(room(flt(y, 'lowpass', 6000), 0.14))


# ---------------------------------------------------------------- 5. lỗi có thể có: gõ trầm, kèm quãng hai thứ rất nhỏ
def loi():
    t = tt(0.7)
    f = 120 * (0.82 + 0.18 * np.exp(-t / 0.05))
    knock = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(t, 0.003, 0.12)
    knock += 0.3 * flt(RNG.standard_normal(len(t)), 'lowpass', 900) * env_exp(t, 0.001, 0.03)
    dy = (np.sin(2 * np.pi * 330 * t) + np.sin(2 * np.pi * 349 * t)) * 0.12 * env_exp(t, 0.02, 0.22)
    return norm(room(flt(knock + dy, 'lowpass', 2400), 0.16))


# ---------------------------------------------------------------- 6. chuyển chặng (dữ liệu đi tiếp): hơi thở nhẹ
def chuyen_chang(d=0.5):
    t = tt(d)
    n = RNG.standard_normal(len(t))
    out = np.zeros_like(n)
    seg = 8
    L = len(t) // seg
    for s in range(seg):                                  # lọc dải trượt từ 600 lên 2200 Hz theo từng đoạn
        c = 600 + (2200 - 600) * s / (seg - 1)
        part = flt(n, 'bandpass', [c * 0.7, c * 1.4])
        w = np.zeros_like(n)
        w[s * L:(s + 1) * L] = 1
        out += part * flt(w, 'lowpass', 40)
    e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    return norm(room(out * e, 0.2))


# ---------------------------------------------------------------- 7. cửa cuốn mở: tiếng nan cuốn nhanh dần, hơi thở đi lên, chạm hộp
def cua_cuon_mo():
    d = 0.6
    t = tt(d)
    y = np.zeros_like(t)
    k, gap, c = 0.0, 0.052, 1600
    while k < 0.42:
        i = int(k * SR)
        n = int(0.012 * SR)
        cl = flt(RNG.standard_normal(n), 'bandpass', [c * 0.8, c * 1.5]) * np.exp(-np.arange(n) / SR / 0.004)
        y[i:i + n] += cl[:len(y) - i] * (0.7 + 0.3 * RNG.random())
        k += gap
        gap = max(0.024, gap * 0.9)
        c *= 1.05
    sweep = flt(RNG.standard_normal(len(t)), 'bandpass', [900, 2600]) * 0.18 * np.sin(np.pi * np.clip(t / 0.45, 0, 1))
    th = np.zeros_like(t)
    j = int(0.44 * SR)
    tj = tt(0.15)
    th[j:j + len(tj)] = (np.sin(2 * np.pi * 170 * tj) * env_exp(tj, 0.002, 0.04))[:len(th) - j] * 0.6
    return norm(room(flt(y + sweep + th, 'lowpass', 7000), 0.14))


# ---------------------------------------------------------------- 8. cửa cuốn kẹt: hai tiếng gõ nghẹt, rung nhẹ
def cua_cuon_ket():
    t = tt(0.55)
    y = np.zeros_like(t)
    for at, g in ((0.0, 1.0), (0.11, 0.7)):
        i = int(at * SR)
        tk = tt(0.2)
        k = np.sin(2 * np.pi * 140 * tk) * env_exp(tk, 0.002, 0.05)
        k += 0.5 * flt(RNG.standard_normal(len(tk)), 'lowpass', 800) * env_exp(tk, 0.001, 0.02)
        y[i:i + len(tk)] += g * k[:len(y) - i]
    for at in (0.24, 0.29, 0.335):
        i = int(at * SR)
        n = int(0.01 * SR)
        y[i:i + n] += 0.25 * flt(RNG.standard_normal(n), 'bandpass', [1200, 2600]) * np.exp(-np.arange(n) / SR / 0.003)
    return norm(room(flt(y, 'lowpass', 3000), 0.14))


# ---------------------------------------------------------------- 9. chuyển nhịp (khung chuyển mục): hợp âm mở dần
def chuyen_nhip(d=1.5):
    t = tt(d)
    y = np.zeros_like(t)
    for f in (196.0, 293.66, 440.0, 587.33):              # G3 D4 A4 D5 (quãng năm, không trưởng không thứ)
        for det in (-0.004, 0.004):
            ph = 2 * np.pi * f * (1 + det) * t
            y += (2 / np.pi) * np.arcsin(np.sin(ph))         # sóng tam giác
    amp = np.minimum(1, t / 0.9) ** 2 * np.minimum(1, (d - t) / 0.35)
    y *= amp
    out = np.zeros_like(y)
    seg = 10
    L = len(t) // seg
    for s in range(seg):                                  # mở lọc từ 500 lên 2600 Hz
        c = 500 + 2100 * s / (seg - 1)
        part = flt(y, 'lowpass', c)
        w = np.zeros_like(y)
        w[s * L:(s + 1) * L] = 1
        out += part * flt(w, 'lowpass', 30)
    return norm(room(out, 0.3, 1.2))


BANK = {
    'vao_khung': vao_khung, 'ai_lam_viec': ai_lam_viec, 'ai_xong': ai_xong, 'dau_tich': dau_tich, 'loi': loi,
    'chuyen_chang': chuyen_chang, 'cua_cuon_mo': cua_cuon_mo, 'cua_cuon_ket': cua_cuon_ket, 'chuyen_nhip': chuyen_nhip,
}

# mức trong bản trộn (dB, áp lên tiếng đã chuẩn đỉnh −1 dBFS; giọng đọc chuẩn −16 LUFS)
GAIN = {'vao_khung': -19, 'ai_lam_viec': -22, 'ai_xong': -15, 'dau_tich': -16, 'loi': -15, 'chuyen_chang': -23,
        'cua_cuon_mo': -16, 'cua_cuon_ket': -15, 'chuyen_nhip': -16}


# Tên tiếng tạm trước 0.7.1: vẫn phát (đổi sang tên mới) nhưng tự kiểm báo TIENG_CU để sửa cảnh.
CU = {'pop': 'vao_khung', 'tick': 'dau_tich', 'whoosh': 'chuyen_chang', 'low': 'loi', 'chime': 'ai_xong'}
_CACHE = {}


def clip(name, db=0.0):
    """Tiếng `name` ở đúng mức trộn (GAIN + db)."""
    name = CU.get(name, name)
    if name not in BANK:
        raise KeyError('tiếng %r không có trong từ điển âm thanh; có: %s' % (name, ', '.join(BANK)))
    if name not in _CACHE:
        _CACHE[name] = norm(BANK[name](), -1.0)
    return _CACHE[name] * 10 ** ((GAIN[name] + db) / 20)

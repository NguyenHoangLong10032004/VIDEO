"""Mốc từng chữ của lời đọc → words.json (để chuyển động gắn vào chữ, không gắn vào giây tự đặt).

Có bản thu (sau cổng giọng đọc):
    PYTHONPATH=$K python3 -m aichoceo.align giong-doc.wav loi-doc.txt -o words.json
    Nhận dạng giọng tiếng Việt offline (sherpa-onnx, zipformer-vi), rồi so với lời đọc đã duyệt: chữ lấy đúng chữ trong
    loi-doc.txt, mốc lấy từ bản thu. In ra tỉ lệ khớp và những chỗ bản thu đọc khác lời đã duyệt (cổng giọng đọc: báo chỗ lệch).

Chưa có bản thu (animatic, chạy thử):
    PYTHONPATH=$K python3 -m aichoceo.align uoc-luong loi-doc.txt -o words.json
    Ước lượng 0,24 giây mỗi âm tiết, nghỉ sau dấu phẩy và dấu chấm. Phải khớp lại khi có bản thu.

Mô hình: tự tải lần đầu (khoảng 60 MB, từ GitHub k2-fsa/sherpa-onnx) vào ~/.cache/aichoceo/, hoặc đặt AICHOCEO_ASR_MODEL.
Cần: pip install sherpa-onnx (máy đám mây: thêm --break-system-packages)."""
import difflib, json, os, re, subprocess, sys, tarfile, unicodedata
import numpy as np

MODEL = 'sherpa-onnx-zipformer-vi-int8-2025-04-20'
URL = 'https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/%s.tar.bz2' % MODEL
SR = 16000


def norm(w):
    return re.sub(r'[^\w]+', '', unicodedata.normalize('NFC', w).lower())


def script_words(path):
    txt = unicodedata.normalize('NFC', open(path, encoding='utf-8').read())
    out = []
    for para in re.split(r'\n\s*\n', txt):
        toks = para.split()
        for i, w in enumerate(toks):
            if norm(w):
                out.append({'w': w, 'end_para': i == len(toks) - 1})
    return out


def estimate(words, rate=0.24):
    t = 0.3
    for x in words:
        x['s'] = round(t, 3)
        t += rate
        x['e'] = round(t - 0.03, 3)
        if x['end_para']:
            t += 0.8
        elif x['w'][-1] in '.?!…':
            t += 0.5
        elif x['w'][-1] in ',;:–—':
            t += 0.25
    return words


def model_dir():
    d = os.environ.get('AICHOCEO_ASR_MODEL')
    if d:
        return d
    base = os.path.join(os.path.expanduser('~'), '.cache', 'aichoceo')
    d = os.path.join(base, MODEL)
    if not os.path.exists(os.path.join(d, 'tokens.txt')):
        os.makedirs(base, exist_ok=True)
        tb = os.path.join(base, MODEL + '.tar.bz2')
        print('tải mô hình nhận dạng giọng (một lần, khoảng 60 MB)…', flush=True)
        subprocess.run(['curl', '-sSL', '-o', tb, URL], check=True)
        with tarfile.open(tb) as t:
            t.extractall(base, filter='data')
        os.remove(tb)
    return d


def load(path):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, '<i2').astype(np.float32) / 32768


def chunks(x, maxlen=18.0):
    win = int(0.02 * SR)
    e = np.sqrt(np.convolve(x ** 2, np.ones(win) / win, 'same'))
    out, a = [], 0
    while a < len(x):
        if (len(x) - a) / SR <= maxlen:
            out.append((a, len(x)))
            break
        lo, hi = a + int(8 * SR), a + int(maxlen * SR)
        cut = lo + int(np.argmin(e[lo:hi]))
        out.append((a, cut))
        a = cut
    return out


def asr(path):
    try:
        import sherpa_onnx
    except ImportError:
        sys.exit('Thiếu sherpa-onnx: pip install sherpa-onnx (máy đám mây thêm --break-system-packages)')
    d = model_dir()
    rec = sherpa_onnx.OfflineRecognizer.from_transducer(
        encoder=d + '/encoder-epoch-12-avg-8.int8.onnx', decoder=d + '/decoder-epoch-12-avg-8.onnx', joiner=d + '/joiner-epoch-12-avg-8.int8.onnx',
        tokens=d + '/tokens.txt', num_threads=4, decoding_method='greedy_search')
    x = load(path)
    words = []
    for a, b in chunks(x):
        s = rec.create_stream()
        s.accept_waveform(SR, np.concatenate([x[a:b], np.zeros(int(0.3 * SR), np.float32)]))
        rec.decode_stream(s)
        cur = None
        for tok, ts in zip(s.result.tokens, s.result.timestamps):
            t = a / SR + ts
            if tok.startswith(('▁', ' ')) or cur is None:
                if cur:
                    words.append(cur)
                cur = [tok.lstrip('▁ '), t]
            else:
                cur[0] += tok
        if cur:
            words.append(cur)
    return [w for w in words if norm(w[0])], len(x) / SR


def align(script, heard, dur):
    a = [norm(w['w']) for w in script]
    b = [norm(w[0]) for w in heard]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    t = [None] * len(script)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            t[blk.a + k] = heard[blk.b + k][1]
    matched = sum(1 for v in t if v is not None)
    # chữ không khớp: nội suy giữa hai chữ khớp gần nhất
    idx = [i for i, v in enumerate(t) if v is not None]
    for i in range(len(t)):
        if t[i] is None:
            lo = max([j for j in idx if j < i], default=None)
            hi = min([j for j in idx if j > i], default=None)
            if lo is None and hi is None:
                t[i] = 0.3 + 0.24 * i
            elif lo is None:
                t[i] = max(0.0, t[hi] - 0.24 * (hi - i))
            elif hi is None:
                t[i] = t[lo] + 0.24 * (i - lo)
            else:
                t[i] = t[lo] + (t[hi] - t[lo]) * (i - lo) / (hi - lo)
    for i, w in enumerate(script):
        w['s'] = round(t[i], 3)
        nxt = t[i + 1] if i + 1 < len(t) else min(dur, t[i] + 0.5)
        w['e'] = round(min(nxt, t[i] + 0.6), 3)
    diffs = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != 'equal':
            diffs.append(('%.2f s' % (heard[j1][1] if j1 < len(heard) else dur), ' '.join(w['w'] for w in script[i1:i2]) or '∅',
                          ' '.join(h[0] for h in heard[j1:j2]) or '∅'))
    return script, matched / max(1, len(script)), diffs


def main(argv):
    if len(argv) < 2 or '-o' not in argv:
        print(__doc__)
        return 1
    out = argv[argv.index('-o') + 1]
    src, txt = argv[0], argv[1]
    words = script_words(txt)
    if src == 'uoc-luong':
        words = estimate(words)
        res = {'nguon': 'uoc-luong', 'words': [{'w': w['w'], 's': w['s'], 'e': w['e']} for w in words]}
        print('ước lượng %d chữ, dài %.1f giây (phải khớp lại khi có bản thu)' % (len(words), words[-1]['e']))
    else:
        heard, dur = asr(src)
        words, rate, diffs = align(words, heard, dur)
        res = {'nguon': os.path.basename(src), 'dur': round(dur, 3), 'khop': round(rate, 3),
               'words': [{'w': w['w'], 's': w['s'], 'e': w['e']} for w in words]}
        print('khớp %d%% chữ của lời đọc với bản thu (%d chữ, %.1f giây)' % (round(rate * 100), len(words), dur))
        if diffs:
            print('Chỗ bản thu khác lời đã duyệt (mốc · lời duyệt → nghe được):')
            for t, a, b in diffs[:60]:
                print('  %s · %s → %s' % (t, a, b))
        if rate < 0.7:
            print('[Nên sửa] khớp dưới 70%: kiểm lại bản thu có đúng lời đã duyệt không, hoặc lời đọc có viết số/tên riêng khác cách đọc.')
    ws = res.pop('words')
    head = json.dumps(res, ensure_ascii=False)[:-1]
    body = ',\n'.join(json.dumps(w, ensure_ascii=False) for w in ws)
    open(out, 'w', encoding='utf-8').write(head + (', ' if len(res) else '') + '"words": [\n' + body + '\n]}\n')
    print(out)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

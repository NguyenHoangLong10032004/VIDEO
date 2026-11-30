"""Tách nền pose mascot, vá lỗ mặt nạ trắng, bỏ bóng, chỉnh màu vai, căn khung 2048.
python3 tach_nen.py <thư mục ảnh gốc> <thư mục ra> P02 P03 ...
Ra: <ra>/mascot-pose-NN.png (2048 × 2048, nền trong suốt) và <ra>/bulbs.json (tâm bóng đèn theo tỉ lệ khung)."""
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from rembg import remove, new_session

src, out = sys.argv[1], sys.argv[2]
names = sys.argv[3:]
os.makedirs(out, exist_ok=True)
S = new_session('isnet-general-use')
CAN, BULB_D = 2048, 212          # bóng đèn đường kính 212 px trên khung 2048 (mascot cao khoảng 1500 px)
bulbs = {}
for n in names:
    im = Image.open(os.path.join(src, n + '.png')).convert('RGB')
    rgb = np.array(im).astype(int)
    a = np.array(remove(im, session=S, post_process_mask=True))[..., 3].astype(float)
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    H, W = a.shape
    rfg = a > 40
    # nền = điểm trắng tinh nối liền tới mép ảnh; mọi điểm khác nằm trong vùng nhân vật thì giữ
    near = (R > 246) & (G > 246) & (B > 246)
    lab, _ = ndi.label(near)
    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    bg = np.isin(lab, edge[edge > 0])
    big = ndi.binary_fill_holes(ndi.binary_closing(rfg, structure=np.ones((3, 3)), iterations=25))
    hsv0 = np.array(im.convert('HSV')).astype(int)
    glow = (hsv0[..., 0] >= 18) & (hsv0[..., 0] <= 50) & (hsv0[..., 1] < 140) & (hsv0[..., 2] > 200)
    add = (~bg) & big & (~rfg) & (~glow)
    a[add] = 255
    # bóng đổ: dải xanh nhạt dài nằm ngang ở 22% dưới cùng
    shade = (B - R > 10) & (R > 160) & (R < 240) & (G > 175) & (a > 20)
    for y in range(int(H * 0.78), H):
        row = shade[y]
        if not row.any():
            continue
        xs = np.where(row)[0]
        cuts = np.split(xs, np.where(np.diff(xs) > 1)[0] + 1)
        for c in cuts:
            if len(c) > 0.3 * W:
                a[y, c[0]:c[-1] + 1] = 0
    # mảnh vụn nhỏ ở đáy
    lab2, k2 = ndi.label(a > 40)
    tot = (a > 40).sum()
    sizes = np.bincount(lab2.ravel())
    for i, sl in enumerate(ndi.find_objects(lab2), start=1):
        if sl is not None and sizes[i] < tot * 0.002 and sl[0].start > H * 0.7:
            a[sl][lab2[sl] == i] = 0
    # vòng bóng đổ còn sót: mảnh dẹt nằm ngang ở đáy
    lab3, _ = ndi.label(a > 20)
    for i, sl in enumerate(ndi.find_objects(lab3), start=1):
        if sl is None: continue
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if sl[0].start > H * 0.72 and w > 2.5 * h:
            a[sl][lab3[sl] == i] = 0
    # bỏ nét mảnh (viền bóng đổ dính vào đạo cụ): mở hình 5 px rồi giữ vùng quanh phần còn lại
    m = a > 20
    keep = ndi.binary_dilation(ndi.binary_opening(m, iterations=5), iterations=3)
    a[~keep] = 0
    lab4, _ = ndi.label(a > 20)
    for i, sl in enumerate(ndi.find_objects(lab4), start=1):
        if sl is None: continue
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if sl[0].start > H * 0.72 and w > 2.5 * h:
            a[sl][lab4[sl] == i] = 0
    # lấp chấm thủng nhỏ (điểm sáng trắng tinh trong mặt nạ)
    m = a > 128
    hl, kh = ndi.label(ndi.binary_fill_holes(m) & ~m)
    hs = np.bincount(hl.ravel())
    small = (hs < 2500); small[0] = False
    a[small[hl]] = 255
    # vai cam -> vàng chuẩn (P14): kéo hue cam về hue của #F8B42F
    hsv = np.array(im.convert('HSV')).astype(int)
    hh, ss, vv = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    orange = (hh >= 14) & (hh <= 26) & (ss > 120) & (vv > 150)
    if orange.sum() > 2000:
        hsv[..., 0][orange] = np.clip(hsv[..., 0][orange] + (29 - 20), 0, 255)
        im = Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGB')
    rgba = np.dstack([np.array(im), a.clip(0, 255).astype(np.uint8)])
    # bóng đèn: khối vàng lớn nhất ở nửa trên
    hsv2 = np.array(im.convert('HSV')).astype(int)
    best = None
    for sat in (110, 35):
        yel = (hsv2[..., 0] >= 22) & (hsv2[..., 0] <= 45) & (hsv2[..., 1] > sat) & (hsv2[..., 2] > 170) & (a > 128)
        yel[int(H * 0.45):] = False
        yel = ndi.binary_opening(yel, iterations=2)
        lab, k3 = ndi.label(yel)
        sizes = np.bincount(lab.ravel())
        for i, sl in enumerate(ndi.find_objects(lab), start=1):
            if sl is None: continue
            h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
            if h < 60: continue
            fill = sizes[i] / float(h * w)
            if 0.75 < h / w < 1.33 and fill > 0.6 and (best is None or sizes[i] > best[0]):
                best = (sizes[i], (sl[1].start + sl[1].stop) / 2, (sl[0].start + sl[0].stop) / 2, (h + w) / 2)
        if best: break
    _, bx, by, bd = best
    sc = BULB_D / bd
    img = Image.fromarray(rgba, 'RGBA')
    bb = img.getbbox()
    crop = img.crop(bb)
    crop = crop.resize((round(crop.width * sc), round(crop.height * sc)), Image.LANCZOS)
    if max(crop.size) > CAN - 80:                      # quá khung thì thu cho vừa (ghi lại)
        f = (CAN - 80) / max(crop.size); sc *= f
        crop = crop.resize((round(crop.width * f), round(crop.height * f)), Image.LANCZOS)
    canvas = Image.new('RGBA', (CAN, CAN), (0, 0, 0, 0))
    ox, oy = (CAN - crop.width) // 2, (CAN - crop.height) // 2
    canvas.alpha_composite(crop, (ox, oy))
    code = n.replace('P', '')
    canvas.save(os.path.join(out, 'mascot-pose-%s.png' % code))
    bulbs[n] = {'bx': round((ox + (bx - bb[0]) * sc) / CAN, 3), 'by': round((oy + (by - bb[1]) * sc) / CAN, 3),
                'cao_px': crop.height, 'rong_px': crop.width, 'ti_le': round(sc, 3)}
    print(n, bulbs[n])
json.dump(bulbs, open(os.path.join(out, 'bulbs.json'), 'w'), indent=1)

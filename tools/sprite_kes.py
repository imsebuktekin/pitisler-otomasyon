"""Beyaz zeminli karakter sayfasından şeffaf PNG karakterler keser.
Kullanım: python3 tools/sprite_kes.py <sayfa.jpg> <çıktı_klasörü> ad1,ad2,...  (soldan sağa sırayla)
Zemin: kenarlardan başlayan, beyaza yakın bağlantılı alan (karakterlerin içindeki beyazlar korunur)."""
import sys, os
from collections import deque
import numpy as np
from PIL import Image, ImageFilter

src, out, names = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
im = Image.open(src).convert("RGB"); a = np.asarray(im).astype(int); H, W, _ = a.shape
whiteish = (a.min(axis=2) > 225) & ((a.max(axis=2) - a.min(axis=2)) < 22)
bg = np.zeros((H, W), bool); q = deque()
for x in range(W):
    for y in (0, H - 1):
        if whiteish[y, x]: bg[y, x] = True; q.append((y, x))
for y in range(H):
    for x in (0, W - 1):
        if whiteish[y, x] and not bg[y, x]: bg[y, x] = True; q.append((y, x))
while q:
    y, x = q.popleft()
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        ny, nx = y + dy, x + dx
        if 0 <= ny < H and 0 <= nx < W and not bg[ny, nx] and whiteish[ny, nx]:
            bg[ny, nx] = True; q.append((ny, nx))
# Kapalı beyaz boşluklar (kol ile gövde arası gibi) kenara bağlı değildir; dolgu onlara ulaşamaz.
# Her kapalı beyaz bölge için arka plan ayırma modeline (rembg, isnet-anime) bakılır: model "arka plan" diyorsa silinir,
# "karakter" diyorsa (beyaz tişört, ayakkabı, göz akı) korunur.
try:
    from rembg import remove, new_session
    rm = np.asarray(remove(im, session=new_session("isnet-anime"), only_mask=True)).astype(float)
except Exception as e:
    rm = None; print("UYARI: rembg yok, kapalı boşluklar kontrol edilemedi:", e)
if rm is not None:
    seen = bg.copy()
    for y0 in range(H):
        for x0 in range(W):
            if whiteish[y0, x0] and not seen[y0, x0]:
                seen[y0, x0] = True; q = deque([(y0, x0)]); pts = []
                while q:
                    y, x = q.popleft(); pts.append((y, x))
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < H and 0 <= nx < W and whiteish[ny, nx] and not seen[ny, nx]:
                            seen[ny, nx] = True; q.append((ny, nx))
                if len(pts) < 60: continue
                ys, xs = np.array(pts).T
                sc = rm[ys, xs].mean()
                if sc < 170:  # gerçek boşluklar 7-146, beyaz kıyafet/göz 209-254 (2026-12-22 ölçümü)
                    bg[ys, xs] = True; print(f"kapalı boşluk silindi: {len(pts)} px, x={xs.min()}-{xs.max()} y={ys.min()}-{ys.max()}, model={rm[ys, xs].mean():.0f}")
# Kenar: kesim hattı 2 px içeri alınır (beyaz kenar yumuşatma halkası gider), sonra yumuşatılır;
# yarı saydam kenar piksellerinden beyaz "çıkarılır" (renk = (piksel - (1-a)*255) / a), böylece koyu zeminde beyaz hale kalmaz.
alpha = Image.fromarray(((~bg) * 255).astype("uint8")).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.0))
af = np.asarray(alpha).astype(float) / 255.0
rgb = a.astype(float)
edge = (af > 0.02) & (af < 0.999)
un = (rgb - (1 - af[..., None]) * 255.0) / np.maximum(af[..., None], 0.35)
rgb[edge] = np.clip(un[edge], 0, 255)
# kenara yakın (2 px) ve beyaza çok yakın kalan pikseller de koyulaştırılmaz ama saydamlaştırılır
near = np.asarray(alpha.filter(ImageFilter.MinFilter(5))) < 250
pale = near & (a.min(axis=2) > 232)
af[pale] *= 0.15
alpha = Image.fromarray((af * 255).astype("uint8"))
rgba = Image.fromarray(rgb.astype("uint8")); rgba.putalpha(alpha)
# bağlantılı bölgeler (4'lü komşuluk, 4 kat küçültülmüş maskede): büyük bölgeler karakterlerdir
fg = ~bg; sm = fg[::4, ::4]; h, w = sm.shape; lab = np.zeros((h, w), int); comps = []
for y0 in range(h):
    for x0 in range(w):
        if sm[y0, x0] and not lab[y0, x0]:
            k = len(comps) + 1; lab[y0, x0] = k; q = deque([(y0, x0)]); n = 0; xs = [x0, x0]; ys = [y0, y0]
            while q:
                y, x = q.popleft(); n += 1
                xs[0] = min(xs[0], x); xs[1] = max(xs[1], x); ys[0] = min(ys[0], y); ys[1] = max(ys[1], y)
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < h and 0 <= nx < w and sm[ny, nx] and not lab[ny, nx]: lab[ny, nx] = k; q.append((ny, nx))
            comps.append((n, k, xs, ys))
big = sorted([c for c in comps if c[0] > 2000], key=lambda c: c[2][0])
segs = [(c[2][0] * 4, c[2][1] * 4 + 4) for c in big]
masks = {}
for c in big:
    m = np.kron(lab == c[1], np.ones((4, 4), bool))[:H, :W]
    masks[(c[2][0] * 4, c[2][1] * 4 + 4)] = m
print("bulunan:", len(segs), segs)
os.makedirs(out, exist_ok=True)
for (x0, x1), n in zip(segs, names):
    m = Image.fromarray((masks[(x0, x1)] * 255).astype("uint8")).filter(ImageFilter.MaxFilter(9))
    one = rgba.copy(); one.putalpha(Image.fromarray(np.minimum(np.asarray(alpha), np.asarray(m))))
    rows = np.where(masks[(x0, x1)].sum(axis=1) > 0)[0]
    box = (max(0, x0 - 8), max(0, rows[0] - 8), min(W, x1 + 8), min(H, rows[-1] + 9))
    one.crop(box).save(os.path.join(out, n + ".png"), optimize=True)
    print(n, box)

#!/usr/bin/env python3
"""Aile çizimlerini (assets/sprites/kaynak/{anne,baba,ada,uras}.png) kredisiz canlandırır: hece ağızları, göz kırpma, baş/saç salınımı,
nefes, ağırlıklı zıplama. Yumuşak ağ bükmesi kullanır; ek yeri ya da kesik oluşmaz. Çıktı: assets/sprites/<ad>_<hareket>.webp + aile_hareket.json
Kullanım: python3 tools/aile_canlandir.py [anne,ada]     (gerekli: numpy, pillow, opencv-python-headless)"""
import sys, json
from pathlib import Path
import numpy as np, cv2
from PIL import Image
D = Path(__file__).resolve().parent.parent / 'assets' / 'sprites'
OLCEK = .62
# Yüz işaretleri (kaynak piksel): gözler, göz yarıçapı, ağız merkezi ve yarı ölçüsü, boyun ekseni, çene altı, etek/kol salınım bölgesi
YUZ = {'anne': dict(goz=[(190, 187), (286, 194)], gr=(30, 33), agiz=(233, 254), ar=(41, 27), boyun=(222, 305), cene=292, etek=(500, 780, 5), onar=2000),
       'baba': dict(goz=[(161, 185), (249, 188)], gr=(29, 32), agiz=(199, 252), ar=(43, 26), boyun=(178, 312), cene=300, etek=None, onar=285),
       'ada': dict(goz=[(153, 168), (243, 169)], gr=(30, 32), agiz=(198, 228), ar=(39, 25), boyun=(198, 278), cene=264, etek=(400, 580, 5), onar=665),
       'uras': dict(goz=[(117, 212), (207, 217)], gr=(29, 33), agiz=(160, 274), ar=(40, 25), boyun=(166, 326), cene=312, etek=None, onar=745)}
HAREKET = {'idle': (36, 3.2), 'talk': (36, 1.9), 'joy': (24, 1.05)}
tau = 2 * np.pi
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
darbe = lambda k, m, w: float(.5 + .5 * np.cos(np.pi * (k - m) / w)) if abs(k - m) < w else 0.
def zipla(k): u = (k - .20) / .44; return 4 * u * (1 - u) if 0 < u < 1 else 0.
def hiz(k): u = (k - .20) / .44; return 1 - 2 * u if 0 < u < 1 else 0.
def basil(k):
    if k < .20: return float(ss(0, .13, k) * (1 - ss(.14, .20, k)))
    if k > .64: q = k - .64; return float(np.exp(-9 * q) * np.cos(24 * q) * ss(0, .03, q) * (1 - ss(.30, .36, q)))
    return 0.

def temizle(im, onar):
    """1) onar satırından aşağıda (beyaz gömlek, ayakkabı) kesimin yediği delikleri kapatır; 2) üstünde kenardaki ince beyaz artığı siler;
    3) kenar piksellerinin rengini içeriden yayar (siyah/beyaz sızıntı kalmaz) ve kenarı yumuşatır."""
    im = im.copy(); H, W = im.shape[:2]; a0 = im[..., 3].copy(); dolu = (a0 > 128).astype(np.uint8); E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    kapat = lambda n: cv2.morphologyEx(cv2.copyMakeBorder(dolu, 40, 40, 40, 40, cv2.BORDER_CONSTANT, value=0), cv2.MORPH_CLOSE, E(n))[40:-40, 40:-40]
    kap = kapat(13).copy(); kap[:onar] = dolu[:onar]; ay = int(H * .90); kap[ay:] = np.maximum(kap, kapat(31))[ay:]; dolu = kap   # ayakkabı burnundaki çentikler
    acik = (im[..., :3].min(2) > 200) & (a0 > 40); ince = acik & (cv2.morphologyEx(acik.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)) == 0); ince[onar:] = False
    dis = dolu == 0
    for _ in range(4): dis |= (cv2.dilate(dis.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & ince
    n, lab, st, _ = cv2.connectedComponentsWithStats((~dis).astype(np.uint8), connectivity=4); dis |= lab != 1 + np.argmax(st[1:, 4])
    al = cv2.GaussianBlur((~dis).astype(np.uint8) * 255, (0, 0), .9)
    yok = ((dis | (a0 < 250)) & (cv2.dilate((~dis).astype(np.uint8), E(9)) > 0)).astype(np.uint8)   # rengi güvenilmeyen pikseller
    im[..., :3] = cv2.inpaint(im[..., :3], yok, 3, cv2.INPAINT_TELEA); im[..., 3] = al; return im

def elips(sh, c, r, yum=2.5):
    Y, X = np.mgrid[:sh[0], :sh[1]].astype(np.float32); d = np.sqrt(((X - c[0]) / r[0]) ** 2 + ((Y - c[1]) / r[1]) ** 2)
    return np.clip((1 - d) * min(r) / yum, 0, 1)

def hazirla(ad):
    im = temizle(np.array(Image.open(D / 'kaynak' / f'{ad}.png').convert('RGBA')), YUZ[ad]['onar']); f = YUZ[ad]; pad = 90
    im = cv2.copyMakeBorder(im, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); k = lambda p: (p[0] + pad, p[1] + pad)
    f = {**f, 'goz': [k(g) for g in f['goz']], 'agiz': k(f['agiz']), 'boyun': k(f['boyun']), 'cene': f['cene'] + pad, 'etek': f['etek'] and (f['etek'][0] + pad, f['etek'][1] + pad, f['etek'][2])}
    rgb = im[..., :3]
    m = np.zeros(im.shape[:2], np.uint8)
    Y, X = np.mgrid[:im.shape[0], :im.shape[1]]
    for g in f['goz']:   # göz + dışa taşan kirpikler; koyu piksel karışmasın diye maskeye girer
        cv2.ellipse(m, g, f['gr'], 0, 0, 360, 255, -1); rx, ry = f['gr']
        m[(((X - g[0]) / (rx * 1.24)) ** 2 + ((Y - g[1]) / (ry * 1.3)) ** 2 < 1) & (Y > g[1] - ry * 1.12) & (rgb.min(2) < 120) & (rgb[..., 0] < 190)] = 255
    m = cv2.dilate(m, np.ones((5, 5), np.uint8)); f['gm'] = cv2.GaussianBlur(m, (0, 0), 1.2).astype(np.float32) / 255
    kapak = cv2.inpaint(rgb, m, 5, cv2.INPAINT_TELEA).astype(np.float32); sec = (m > 0) & (kapak[..., 0] > 215)
    ten = np.median(kapak[sec], 0); uz = np.clip(np.abs(kapak - ten).max(2) / 34 - .5, 0, 1)[..., None]; kapak = cv2.GaussianBlur(kapak * (1 - uz) + ten * uz, (0, 0), 4)   # saç/kontur karışması tene çekilir
    ma = np.zeros_like(m); cv2.ellipse(ma, f['agiz'], f['ar'], 0, 0, 360, 255, -1)
    agizsiz = cv2.GaussianBlur(cv2.inpaint(rgb, ma, 5, cv2.INPAINT_TELEA), (0, 0), 3)
    return im, f, kapak.astype(np.float32), agizsiz.astype(np.float32)

def yuz(im, f, kapak, agizsiz, goz, ag, mutlu):
    """goz: kapanma 0-1; ag: (dikey, yatay) ağız ölçeği; mutlu: gülen kapalı göz"""
    c = im[..., :3].astype(np.float32); H, W = c.shape[:2]
    if ag != (1, 1):
        M = elips((H, W), f['agiz'], f['ar'])[..., None]; ust = f['agiz'][1] - f['ar'][1] * .55
        Y, X = np.mgrid[:H, :W].astype(np.float32); mx = f['agiz'][0] + (X - f['agiz'][0]) / ag[1]; my = ust + (Y - ust) / ag[0]
        src = cv2.remap(c, mx, my, cv2.INTER_LINEAR); ms = cv2.remap(M[..., 0], mx, my, cv2.INTER_LINEAR)[..., None]
        c = c * (1 - M) + agizsiz * M; c = c * (1 - ms) + src * ms
    if goz > .02 or mutlu:
        koyu = np.array([58, 30, 26], np.float32); Y, X = np.mgrid[:H, :W].astype(np.float32)
        for g in f['goz']:
            rx, ry = f['gr']; M = f['gm'] * (np.abs(X - g[0]) < rx * 1.3); q = np.clip((X - g[0]) / rx, -1.3, 1.3)
            if mutlu: cizgi = g[1] + 6 - 13 * (1 - q * q); L = np.ones_like(M)
            else:
                p = goz; cizgi = g[1] - ry * .62 + p * ry * .95 + (-17 if p < .6 else 9) * (1 - q * q); L = np.clip(cizgi - Y + .5, 0, 1)
            a = (M * L)[..., None]; c = c * (1 - a) + kapak * a
            kal = np.clip(3.0 - np.abs(Y - cizgi) + .4, 0, 1) * (np.abs(q) < .92); c = c * (1 - kal[..., None]) + koyu * kal[..., None]
    return np.dstack([c, im[..., 3].astype(np.float32)])

def bukme(im, f, h, k):
    H, W = im.shape[:2]; Y, X = np.mgrid[:H, :W].astype(np.float32); ph = tau * k; bx, by = f['boyun']; taban = H - 90.
    s = np.sin
    if h == 'idle': th, dx, dy, sal, sy = 2.2 * s(ph), 0, 1.5 * s(ph * 2), .006 * s(ph - .5), 1 + .006 * s(ph * 2)
    elif h == 'talk': th, dx, dy, sal, sy = 3.0 * s(ph) + 1.0 * s(ph * 3 + 1), 1.5 * s(ph * 2), 3.2 * s(ph * 3), .012 * s(ph - .6), 1 + .008 * s(ph * 3)
    else: th, dx, dy, sal, sy = 2.5 * s(ph), 0, -6 * hiz(k) + 7 * basil(k), .012 * s(ph), 1 - .085 * basil(k) + .055 * abs(hiz(k))
    # ters eşleme: hedef → kaynak. 1) gövde ölçek/salınım (taban sabit)
    kay = 78 * zipla(k) if h == 'joy' else 0.
    y0 = taban - (taban - (Y + kay)) / sy; sx = 1 / np.sqrt(sy); orta = bx
    x0 = orta + (X - orta) / sx - sal * np.clip(taban - y0, 0, None)
    # 2) etek/kol ucu gecikmeli salınım
    if f['etek']:
        a, b, g = f['etek']; w = ss(a, b, y0) * (1 - ss(b + 4, b + 40, y0)); gen = g * (s(ph - 1.1) if h != 'joy' else 1.8 * hiz((k - .06) % 1)); x0 = x0 - w * gen * ((x0 - orta) / 150 if h == 'joy' else 1)
    # 3) baş: boyun çevresinde dönme; çenenin altında yumuşakça söner, saç uçları gecikir
    w = 1 - ss(f['cene'] - 6, f['cene'] + 62, y0); uz = np.clip(np.abs(x0 - bx) / 190, 0, 1.2)
    gec = np.deg2rad(th) - np.deg2rad(1.1 * (np.cos(ph) if h != 'joy' else -3 * hiz((k - .05) % 1))) * uz * ss(f['cene'] - 190, f['cene'], y0) * (np.sign(x0 - bx) if h == 'joy' else 1)
    aa = gec * w; rx, ry = x0 - bx, y0 - by; x1 = bx + rx * np.cos(aa) + ry * np.sin(aa) - dx * w; y1 = by - rx * np.sin(aa) + ry * np.cos(aa) - dy * w
    p = im.copy(); p[..., :3] *= p[..., 3:] / 255
    return cv2.remap(p, x1.astype(np.float32), y1.astype(np.float32), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))

# Hece dizisi: (dikey, yatay) — a, e, o, m, i ... doğal konuşma ritmi; aralarda yumuşak geçiş
HECE = [(.95, 1.0), (.35, .98), (1.12, .92), (.55, .72), (.20, .95), (.80, 1.04), (1.0, .80), (.30, 1.0), (1.05, 1.0), (.60, .78), (.22, .96), (.75, 1.0)]
def kare(P, h, k):
    im, f, kp, ag = P; goz, a, mut = 0., (1, 1), False
    if h == 'idle': goz = darbe(k, .40, .045) + darbe(k, .52, .040)
    if h == 'talk':
        q = k * len(HECE); i = int(q) % len(HECE); t = float(ss(.25, 1, q % 1)); A, B = HECE[i], HECE[(i + 1) % len(HECE)]; a = (A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t); goz = darbe(k, .72, .055)
    if h == 'joy': mut = zipla(k) > .25; a = (1 + .18 * zipla(k), 1.02)
    return bukme(yuz(im, f, kp, ag, min(1, goz), a, mut), f, h, k)

def yap(ad):
    P = hazirla(ad); H, W = P[0].shape[:2]; kay = {'h': round((H - 90 - 90) * OLCEK, 1), 'hareket': {}}
    im = P[0]; b = Image.fromarray(im).getchannel('A').getbbox(); Image.fromarray(im).crop((90, 90, W - 90, H - 90)).save(D / f'{ad}.png')
    for h, (n, sn) in HAREKET.items():
        R = []
        for i in range(n):
            p = cv2.resize(kare(P, h, i / n), None, fx=OLCEK, fy=OLCEK, interpolation=cv2.INTER_AREA); al = p[..., 3:]; p[..., :3] = p[..., :3] * 255 / np.maximum(al, 1); p[p[..., 3] < 3] = 0
            R.append(Image.fromarray(np.clip(p, 0, 255).round().astype(np.uint8)))
        B = [r.getchannel('A').getbbox() for r in R]; x0, y0, x1, y1 = [g(q[i] for q in B) for i, g in enumerate((min, min, max, max))]
        x0, y0, x1, y1 = max(0, x0 - 2), max(0, y0 - 2), min(R[0].width, x1 + 2), min(R[0].height, y1 + 2); cw, ch = x1 - x0, y1 - y0; S = Image.new('RGBA', (cw * 6, ch * -(-n // 6)))
        for i, r in enumerate(R): S.paste(r.crop((x0, y0, x1, y1)), (i % 6 * cw, i // 6 * ch))
        S.save(D / f'{ad}_{h}.webp', quality=84, alpha_quality=92, method=5)
        kay['hareket'][h] = {'n': n, 'sn': sn, 'c': 6, 'cw': cw, 'ch': ch, 'ox': round(((W - 180) / 2 + 90) * OLCEK - x0, 1), 'oy': round((H - 90) * OLCEK - y0, 1)}
    return ad, kay

if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    ml = sys.argv[1].split(',') if len(sys.argv) > 1 else list(YUZ); j = D / 'aile_hareket.json'; K = json.loads(j.read_text()) if j.exists() else {}
    with ProcessPoolExecutor(2) as ex: K.update(dict(ex.map(yap, ml)))
    j.write_text(json.dumps(K, ensure_ascii=False)); print('tamam', ml)

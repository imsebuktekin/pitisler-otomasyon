"""Son Yasa - ikinci intro (33 sn): kırmızı ışık -> havada asılı kurallar -> silinme -> film adındaki O harfi.
Kullanım:  python intro2.py hazirla | kare 1.5,3,8 | video | ses | birlestir
Gerekenler: numpy opencv-python-headless skia-python fonttools brotli, ffmpeg. Girdi: klip/1..8.mp4, build/ses.mp3"""
import sys, os, subprocess, json, random
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np, cv2, skia as sk
from multiprocessing import Pool
cv2.setNumThreads(1)
W, H, FPS, T = 1920, 804, 24, 33.0
B, KIR = 'build/v2', (255, 44, 30)
FD = '../../assets/fonts'
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def sm(x, a, b): x = np.clip((x - a) / (b - a), 0, 1); return x * x * x * (x * (6 * x - 15) + 10)
def out(x, a, b): return 1 - (1 - np.clip((x - a) / (b - a), 0, 1)) ** 4
def lin(x, a, b): return float(np.clip((x - a) / (b - a), 0, 1))

# --- hazırlık -------------------------------------------------------------
def hazirla():
    from fontTools.ttLib import TTFont
    for a in ('latin', 'latin-ext'):
        f = TTFont(f'{FD}/cinzel-{a}-600-normal.woff2'); f.flavor = None; f.save(f'{B}/cinzel-{a}.ttf')
    os.makedirs(f'{B}/k8', exist_ok=True); ff('-t', '5.2', '-i', 'klip/8.mp4', '-vf', 'minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:vsbmc=1', '-q:v', '1', f'{B}/k8/%03d.jpg')
    ps = [subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-i', f'klip/{k}.mp4', '-q:v', '1', f'{B}/k/{k}_%03d.jpg']) for k in range(1, 9)]
    for p in ps: p.wait()
    iz = {}   # kırmızı lambanın yeri (1280x720 içinde)
    for k, kutu, bas in ((1, (560, 1000, 0, 230), (698, 128)), (2, (780, 1280, 100, 260), (850, 176))):
        yol, son = [], np.array(bas, float)
        for i in range(1, 200):
            f = cv2.imread(f'{B}/k/{k}_{i:03d}.jpg')
            if f is None: break
            b, g, r = [x.astype(float) for x in cv2.split(f)]
            yy, xx = np.mgrid[:720, :1280]
            w = np.clip(r - 150, 0, 200) * np.clip(r - g - 40, 0, 200) * np.exp(-((xx - son[0]) ** 2 + (yy - son[1]) ** 2) / (2 * 28 ** 2))
            x0, x1, y0, y1 = kutu; m = np.zeros_like(w); m[y0:y1, x0:x1] = w[y0:y1, x0:x1]
            if m.sum() > 1e3: son = np.array([(m * xx).sum() / m.sum(), (m * yy).sum() / m.sum()])
            yol.append(son.copy())
        yol = np.array(yol); K = 9; p = np.pad(yol, ((K // 2, K // 2), (0, 0)), 'edge')
        iz[k] = np.stack([np.convolve(p[:, c], np.ones(K) / K, 'valid') for c in (0, 1)], 1).round(2).tolist()
        print(k, iz[k][0], iz[k][len(iz[k]) // 2], iz[k][-1])
    json.dump(iz, open(f'{B}/iz.json', 'w'))

# --- yazı -----------------------------------------------------------------
_t = {}
def tf(a):
    if a not in _t: _t[a] = sk.Typeface.MakeFromFile(f'{B}/cinzel-{a}.ttf')
    return _t[a]
def yol(s, boy, ara=.06):
    """Metnin çizim yolu (sol taban çizgisi 0,0) ve genişliği; Türkçe harfler ek dosyadan gelir."""
    p, x = sk.Path(), 0.
    for c in s:
        f = sk.Font(tf('latin'), boy)
        if f.unicharToGlyph(ord(c)) == 0: f = sk.Font(tf('latin-ext'), boy)
        g = f.unicharToGlyph(ord(c)); q = f.getPath(g)
        if q is not None: p.addPath(q, x, 0)
        x += f.getWidths([g])[0] + boy * ara
    return p, x - boy * ara
def noktalar(p, n, r):
    """Yolun dolu alanından rastgele noktalar."""
    b = p.getBounds(); s = 2.0; w, h = int(b.width() * s) + 4, int(b.height() * s) + 4
    a = np.zeros((h, w, 4), np.uint8); c = sk.Surface(a).getCanvas(); c.scale(s, s); c.translate(-b.left() + 1, -b.top() + 1)
    c.drawPath(p, sk.Paint(AntiAlias=True, Color=sk.ColorWHITE)); ys, xs = np.nonzero(a[..., 3] > 128)
    k = r.integers(0, len(xs), n); return np.stack([xs[k] / s + b.left() - 1, ys[k] / s + b.top() - 1], 1)

KURAL = '''SIRANI BEKLE.|ÇALMA.|SÖZÜNÜ TUT.|ZARAR VERME.|ÇOCUĞU KORU.|YALAN TANIKLIK ETME.|EMANETİ GERİ VER.|İZİNSİZ GİRME.|BORCUNU ÖDE.|İÇİNDEKİNİ YAZ.
SUYU KİRLETME.|KAPIYI KİLİTLİ BIRAKMA.|HIZINI DÜŞÜR.|TARTIDA HİLE YAPMA.|YARALIYA YARDIM ET.|İŞÇİNİN HAKKINI VER.|SÖZLEŞMEYE UY.|TEHDİT ETME.|YANGINI BİLDİR.|KİMSEYİ SATMA.
İLACI DENETLE.|SINIRI GEÇME.|SAVUNMA HAKKI VER.|KİMLİĞİNİ GÖSTER.|MİRASI PAYLAŞ.|ORMANI YAKMA.|DOLANDIRMA.|ZORLA ALIKOYMA.|OYUNU KULLAN.|HAKSIZ KAZANMA.
GÜRÜLTÜ YAPMA.|YOLU AÇIK TUT.|HAYVANA EZİYET ETME.|KEMERİNİ TAK.|TAPUYA SAYGI DUY.|DELİLİ GİZLEME.|KAÇAK YAPMA.|SESİNİ DUYUR.|KOMŞUNU GÖZET.|HESAP VER.
EVE ZORLA GİRME.|VERGİNİ ÖDE.|SAHTE PARA BASMA.|MEKTUBU AÇMA.|KUYUYU PAYLAŞ.|RÜŞVET ALMA.|İFTİRA ATMA.|ÇÖPÜNÜ TOPLA.|SİLAHI BIRAK.|EŞİT DAVRAN.
SUÇSUZU KORU.|ZEHRİ ETİKETLE.|İMZANA SAHİP ÇIK.|YAŞLIYI TERK ETME.|SÖZ HAKKI VER.|TUTUKLUYU BESLE.|KAYDI SİLME.|KAZIYI KAPAT.|FİYATI GÖSTER.|MÜHRÜ BOZMA.
YAYAYA YOL VER.|GÖREVİNİ BIRAKMA.|İNSANI İNSAN SAY.|KÖLE ETME.'''.replace('\n', '|').split('|')
FOK = 1200.
def kur():
    """Kurallar üç boyutlu asılı durur; kamera geri çekilince düzgün bir yasa sayfasına dönüşür."""
    r = np.random.default_rng(11); L = []; satir, sutun = 17, 4
    yer = [(i, j) for i in range(satir) for j in range(sutun)]
    yer = [(i, j) for i, j in yer if not (i in (7, 8, 9) and j in (1, 2))]
    # önce ortaya yakınlar belirir
    yer.sort(key=lambda a: abs(a[0] - 8) * 45 + abs(a[1] - 1.5) * 170 + r.random() * 160)
    ilk = [(10, 1), (6, 2), (5, 1)]
    yer = ilk + [y for y in yer if y not in ilk]
    son = -1500.
    for n, (i, j) in enumerate(yer[:len(KURAL)]):
        z = (900, 1100, 1000)[n] if n < 3 else 760 + 1300 * r.random()
        s1 = FOK / (z - son); boy = 21 / s1
        p, w = yol(KURAL[n], boy); m, mw = yol(f'MADDE {(n * 37) % 311 + 2}', boy * .5, .16)
        x = (235 + 452 * j - W / 2 + 14 * (r.random() - .5)) / s1; y = (30 + 46.5 * i - H / 2 + 10) / s1
        # belirme: tek, birkaç, çok
        t0 = (11.45, 12.45, 12.8)[n] if n < 3 else 13.1 + 1.75 * ((n - 3) / 61) ** .55
        L.append(dict(p=p, w=w, m=m, x=x - w / 2, y=y, z=z, boy=boy, t0=t0, pts=noktalar(p, 260, r), v=r.normal(size=(260, 2)), f=r.random(260)))
    sira = r.permutation(len(L)); N = len(L)
    for k, n in enumerate(sira):   # silinme: birer birer, sonra çığ gibi
        L[n]['t1'] = 15.35 + 1.95 * np.log1p(k * .28) / np.log1p(N * .28)
    return L
_L = None
def satirlar():
    global _L
    if _L is None: _L = kur()
    return _L
def kamz(t):   # kamera derinliği: geri çekil, sonra son kurala yaklaş
    return -1500 * sm(t, 11.6, 15.4) - 60 * lin(t, 15.4, 17)
def renk(c, a): return sk.Color(int(c[0]), int(c[1]), int(c[2]), int(np.clip(a, 0, 1) * 255))
KREM = (246, 234, 208)

def kurallar(c, isik, t):
    """c: yazılar, isik: parlayan kırmızı çizgiler."""
    cz = kamz(t)
    for l in sorted(satirlar(), key=lambda l: -l['z']):
        if t < l['t0'] or t > l['t1'] + 1.5: continue
        s = FOK / (l['z'] - cz); a = out(t, l['t0'], l['t0'] + .45); q = t - l['t1']
        der = np.clip(1.15 - (l['z'] - 600) / 4200, .38, 1)
        X, Y = W / 2 + l['x'] * s, H / 2 + (l['y'] + (1 - a) * l['boy'] * .5) * s
        for k in ((c, isik) if q > 0 else (c,)): k.save(); k.translate(X, Y); k.scale(s, s)
        if q < .3:
            aa = a * der * (1 - lin(q, .14, .3)); P = sk.Paint(AntiAlias=True, Color=renk(KREM, aa))
            c.drawPath(l['p'], P); c.save(); c.translate(0, -l['boy'] * 1.02); P.setColor(renk((214, 170, 104), aa * .8)); c.drawPath(l['m'], P); c.restore()
        if q > 0:
            u = out(q, 0, .16); g = 1 - lin(q, .22, .6); y = -l['boy'] * .35
            P = sk.Paint(AntiAlias=True, Color=renk(KIR, g), StrokeWidth=l['boy'] * .1, Style=sk.Paint.kStroke_Style)
            c.drawLine(-l['boy'] * .3, y, -l['boy'] * .3 + (l['w'] + l['boy'] * .6) * u, y, P); isik.drawLine(-l['boy'] * .3, y, -l['boy'] * .3 + (l['w'] + l['boy'] * .6) * u, y, P)
        if q > .14:
            toz(c, l['pts'], l['v'], l['f'], q - .14, l['boy'], der, s)
        for k in ((c, isik) if q > 0 else (c,)): k.restore()
def toz(c, pts, v, f, q, boy, der, s):
    d = q * boy * 2.2; g = boy * 5.5 * q * q
    x = pts[:, 0] + v[:, 0] * d * .55 + q * boy * .6; y = pts[:, 1] + v[:, 1] * d * .35 + g * (.5 + f)
    for lo in (0, 1, 2):
        m = (f * 3).astype(int) == lo; a = der * (1 - lin(q, .15 + .3 * lo, .75 + .3 * lo)) * .85
        if a > .01: c.drawPoints(sk.Canvas.kPoints_PointMode, [sk.Point(float(i), float(j)) for i, j in zip(x[m], y[m])],
                                 sk.Paint(AntiAlias=True, Color=renk(KREM, a), StrokeWidth=max(2.3 / s, boy * .06), StrokeCap=sk.Paint.kRound_Cap))

# --- kırmızı mercek -------------------------------------------------------
_g = np.mgrid[:H, :W].astype(np.float32)
def mercek(im, cx, cy, r, g, al=1., hale=1.):
    """Halkalı trafik merceği; im üzerine eklenir. g: parlaklık."""
    if al <= 0: return im
    d = np.sqrt((_g[1] - cx) ** 2 + (_g[0] - cy) ** 2) / r
    kenar = np.clip((1 - d) * r / 1.5 + .5, 0, 1)
    ay = min(1, max(0, (r - 25) / 120))
    halka = 1 - ay * .30 * (.5 + .5 * np.cos(d * 2 * np.pi * 13)) ** 3
    petek = 1 - ay * .10 * (.5 + .5 * np.cos(np.arctan2(_g[0] - cy, _g[1] - cx) * 48)) * np.clip(d * 2, 0, 1)
    cek = np.exp(-(d / (.42 + .55 * (1 - ay))) ** 2); ic = halka * petek * (1 - (.12 + .33 * ay) * d ** 3).clip(0, 1)
    renk_ = np.stack([ic * (.62 + .42 * cek), ic * (.03 + .50 * cek ** 1.6), ic * (.02 + .36 * cek ** 2)], -1) * 255 * g
    camı = np.stack([ic * 30, ic * 9, ic * 9], -1)
    m = (kenar * al)[..., None]; im = im * (1 - m) + np.maximum(renk_, camı) * m
    h = (np.exp(-np.maximum(d - 1, 0) * 2.1) * .42 + np.exp(-np.maximum(d - 1, 0) * .55) * .13) * (1 - kenar) * g * al * hale
    return im + h[..., None] * np.array([255, 26, 16], np.float32)

# --- görüntü --------------------------------------------------------------
def klip(k, tt, z=1., mx=None, my=None, px=None, py=None, y0=0):
    """Klip karesi, 1920x804 bant; (mx,my) klip noktası ekranda (px,py) noktasına oturur, z yakınlaştırma."""
    ad_ = (lambda i: f'{B}/k8/{i:03d}.jpg') if k == 8 else (lambda i: f'{B}/k/{k}_{i:03d}.jpg')
    i = max(1, int(round(tt * (48 if k == 8 else 24))) + 1)
    while not os.path.exists(ad_(i)): i -= 1
    f = cv2.cvtColor(cv2.imread(ad_(i)), cv2.COLOR_BGR2RGB)
    s = 1.5 * z
    if mx is None: mx, my, px, py = 640, (y0 + H / 2) / 1.5, W / 2, H / 2
    M = np.float32([[s, 0, px - mx * s], [0, s, py - my * s]])
    r = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    if z < 3: r = np.clip(r + .45 * (r - cv2.GaussianBlur(r, (0, 0), 2.2)), 0, 255)
    return r
IZ = None
def iz(k, tt):
    global IZ
    if IZ is None: IZ = json.load(open(f'{B}/iz.json'))
    a = np.array(IZ[str(k)]); return np.array([np.interp(tt * 24, np.arange(len(a)), a[:, c]) for c in (0, 1)])
def katman(): a = np.zeros((H, W, 4), np.uint8); return a, sk.Surface(a).getCanvas()
def ust(im, a):  # skia katmanı düz alfa verir, renk burada çarpılır
    al = a[..., 3:].astype(np.float32) / 255; return im * (1 - al) + a[..., :3].astype(np.float32) * al
def parla(im, a, sig, g):
    k = cv2.resize(a[..., :3].astype(np.float32) * (a[..., 3:].astype(np.float32) / 255), (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    return im + cv2.resize(cv2.GaussianBlur(k, (0, 0), sig / 4), (W, H)) * g
def titre(t, a): # yanarken / sönerken titreme
    u = t - a
    return 0. if u < 0 else [1, .15, .8, .3, 1][min(4, int(u / .045))]

KY, KB = H / 2 + 34, 104   # son kural: taban çizgisi ve boy
def son_kural(im, t):
    """Geriye tek kural kalır: ÖLDÜRME."""
    a = out(t, 15.0, 15.5) * 1.
    if t < 14.9 or t > 20: return im
    z = np.exp(np.interp(sm(t, 16.3, 18.3), [0, 1], [np.log(.27), 0])) * (1 + .012 * lin(t, 18.3, 19))
    p, w = yol('ÖLDÜRME.', KB, .1); lay, c = katman(); isi, ci = katman(); q = t - 18.5
    for k in (c, ci): k.translate(W / 2, H / 2); k.scale(z, z); k.translate(-w / 2, 34 + 10)
    if q < .34: c.drawPath(p, sk.Paint(AntiAlias=True, Color=renk(KREM, a * (1 - lin(q, .2, .34)))))
    if q > 0:
        u = out(q, 0, .2); P = sk.Paint(AntiAlias=True, Color=renk(KIR, 1 - lin(q, .25, .55)), StrokeWidth=9, Style=sk.Paint.kStroke_Style)
        for k in (c, ci): k.drawLine(-34, -36, -34 + (w + 68) * u, -36, P)
    if q > .2:
        r = np.random.default_rng(3); toz(c, noktalar(p, 2600, r), r.normal(size=(2600, 2)), r.random(2600), (q - .2) * .8, KB * .55, 1, 1)
    return parla(ust(im, lay), isi, 26, 1.5) if q > 0 else parla(ust(im, lay), lay, 22, .22)

def kagit(im, t):
    """Karanlıktan kutlamaya geçerken kadrajı örten boş kâğıtlar."""
    if not 18.98 < t < 20.1: return im
    r = random.Random(5); lay, c = katman()
    for i in range(15):
        d = r.random(); x0 = r.uniform(-100, W + 100); hz = r.uniform(1500, 2500) * (.6 + d); g = r.uniform(150, 300) * (.55 + d)
        u = t - 18.98 - r.random() * .28
        if u < 0: continue
        for a in range(4):   # hareket bulanıklığı
            uu = u + a * .5 / 24 / 4; y = H + g - hz * uu + 330 * uu * uu; x = x0 + r.uniform(-1, 1) * 0 + (i % 3 - 1) * 260 * uu
            f = 5 * uu + i; ex = np.array([np.cos(f * .6), np.sin(f * .6)]) * g / 2; ey = np.array([-np.sin(f * .6), np.cos(f * .6)]) * g * .7 * np.cos(f * 1.3)
            q = [ex + ey, ex - ey, -ex - ey, -ex + ey]; p = sk.Path(); p.addPoly([sk.Point(float(x + v[0]), float(y + v[1])) for v in q], True)
            l = 150 + 90 * abs(np.cos(f * 1.3)); c.drawPath(p, sk.Paint(AntiAlias=True, Color=renk((l, l * .93, l * .8), .3)))
    return ust(im, cv2.GaussianBlur(lay, (0, 0), 4))

# film adı: S (ışık) N  YASA
BB, BY = 176, 318
def ad():
    s, sw = yol('S', BB); n, nw = yol('N', BB); y, yw = yol('YASA', BB, .09); d = BB * .74; ar = BB * .13
    top = sw + ar + d + ar + nw + BB * .55 + yw; x = (W - top) / 2; h = BB * .7
    p = sk.Path(); p.addPath(s, x, BY); ox = x + sw + ar + d / 2; p.addPath(n, x + sw + 2 * ar + d, BY); p.addPath(y, x + sw + 2 * ar + d + nw + BB * .55, BY)
    return p, (ox, BY - h / 2), d / 2
_A = None
def film_adi(im, t):
    global _A
    if t < 27.0: return im
    if _A is None:
        p, o, r = ad(); g = np.random.default_rng(8); n = 5200; hedef = noktalar(p, n, g)
        bas = np.stack([g.uniform(-60, W + 60, n), g.uniform(H * .78, H * 1.25, n)], 1)
        _A = p, o, r, hedef, bas, g.random(n), g.normal(size=(n, 2)), yol('KURALLARIN OLMADIĞI DÜNYA', 34, .34)
    p, o, r, hed, bas, f, v, (alt, aw) = _A
    lay, c = katman(); u = np.clip((t - 27.05 - f * .95 - hed[:, 0] / W * .35) / 1.35, 0, 1); e = 1 - (1 - u) ** 3; e = e * e * (3 - 2 * e)
    yay = np.sin(np.pi * e)[:, None]; pos = bas + (hed - bas) * e[:, None] + yay * v * np.array([70, 34]); kat = sm(t, 28.9, 29.6)
    sil = 1 - .82 * lin(t, 32.02, 32.1)
    if kat < 1:
        for lo in range(4):
            m = (u > 0) & (u < 1.01) & ((f * 97 % 4).astype(int) == lo)
            if m.any(): c.drawPoints(sk.Canvas.kPoints_PointMode, [sk.Point(float(a), float(b)) for a, b in pos[m]],
                                     sk.Paint(AntiAlias=True, Color=renk(KREM, (.55 + .15 * lo) * (1 - kat)), StrokeWidth=1.9 + .5 * lo, StrokeCap=sk.Paint.kRound_Cap))
    if kat > 0: c.drawPath(p, sk.Paint(AntiAlias=True, Color=renk(KREM, kat * sil)))
    a = sm(t, 30.0, 30.8) * sil
    if a > 0: c.translate((W - aw) / 2, BY + 80); c.drawPath(alt, sk.Paint(AntiAlias=True, Color=renk((224, 196, 146), a * .92)))
    im = parla(ust(im, lay), lay, 24, .3)
    g = titre(t, 29.72) * (1 if t < 31.9 else (.25 if t < 31.94 else (.9 if t < 32.0 else 0)))
    al = sm(t, 29.2, 29.7)
    return mercek(im, *o, r, g * (1 + .03 * np.sin(t * 9)), al, 1.25)

C1, C2, C3, D0 = 1.9, 5.75, 11.05, 18.95
def kare(t):
    im = np.zeros((H, W, 3), np.float32)
    if t < C2:
        g = titre(t, .5) * (1 + .02 * np.sin(t * 50)); tt = max(0, t - C1); L = iz(1, tt); u = sm(t, C1, 3.7)
        z0 = 34.; z = np.exp(np.log(z0) * (1 - u)); hed = np.array([L[0] * 1.5, L[1] * 1.5 - 40.]); P = np.array([W / 2, H / 2]) * (1 - u) + hed * u
        if t > C1:
            f = klip(1, tt, z, L[0], L[1], P[0], P[1]); im = f * float(sm(-np.log(z), -np.log(14.), -np.log(3.2)))
        im = mercek(im, P[0], P[1], 300 * z / z0 * (1 + .05 * lin(t, .5, C1)) if t < C1 else max(4, 315 * z / z0), g, float(sm(np.log(z), np.log(3.2), np.log(9.))), 1)
    elif t < C3:
        tt = t - C2; im = klip(2, tt, 1.0 + .02 * lin(tt, 0, 5.3), y0=0)
        if t > 9.75: im = ilk_kural(im, t, iz(2, tt) * 1.5)
    elif t < 18.95:
        if t < 15.3:
            f = klip(3, t - C3, 1.0 + .04 * lin(t, C3, 15), y0=138); k = 1 - .45 * sm(t, 11.1, 12.6) - .55 * sm(t, 13.6, 15.2)
            gri = f.mean(-1, keepdims=True); d = float(sm(t, 12.6, 15)); im = (f * (1 - d) + gri * d) * k
        if t < 12.6: im = ilk_kural(im, t, iz(2, C3 - C2) * 1.5)
        lay, c = katman(); isi, ci = katman(); kurallar(c, ci, t)
        im = parla(parla(ust(im, lay), lay, 14, .22), isi, 16, 1.3); im = son_kural(im, t)
        # tepedeki kırmızı ışık: son kural silinince söner
        a = float(sm(t, 16.9, 18.0)); g = 1. if t < 18.72 else (.2 if t < 18.76 else (.8 if t < 18.81 else 0))
        im = mercek(im, W / 2, 196, 34 * (.6 + .4 * a), a * g, a, 1.5)
    elif t < 20.75:
        im = klip(5, .75 + t - D0, 1.04 - .02 * lin(t, D0, 20.7), y0=100); im *= 1 + .8 * (1 - out(t, D0, D0 + .5)); im = kagit(im, t)
    elif t < 22.7:
        im = klip(6, .6 + t - 20.75, 1 + .045 * lin(t, 20.75, 22.7), y0=60)
    elif t < 24.75:
        im = klip(7, 1.55 + t - 22.7, 1 + .05 * lin(t, 22.7, 24.7), y0=120)
    elif t > 24.95:
        u = float(sm(t, 25.2, 29.2)); z = 1.02 + .33 * u; cy = (138 + H / 2) / 1.5 * (1 - u) + (H / 2 / (1.5 * 1.35) + 2) * u
        im = klip(8, .4 + (t - 24.95) * .5, z, 640, cy, W / 2, H / 2) * (1 - .30 * u); im *= min(1, (t - 24.95) / .35)
        g = np.clip((_g[0] - 60) / 560, 0, 1)[..., None]; im *= 1 - .35 * u * (1 - g); im = film_adi(im, t)
    r2 = ((_g[1] / W - .5) ** 2 * 1.1 + (_g[0] / H - .5) ** 2 * .8)[..., None]; im = im * (1 - .55 * r2)
    im = np.where(im > 215, 215 + 40 * (1 - np.exp(-(im - 215) / 40)), im)
    n = np.random.default_rng(int(t * 24)).normal(0, 1.7, (H // 2, W // 2)).astype(np.float32)
    im = im + cv2.resize(n, (W, H))[..., None] * (.4 + np.minimum(im.mean(-1, keepdims=True) / 60, 1))
    im *= 1 - lin(t, 32.45, 32.9)
    o_ = np.zeros((1080, W, 3), np.uint8); o_[138:942] = np.clip(im + .5, 0, 255); return o_
def ilk_kural(im, t, L):
    """Lambadan çıkan ilk kural; kesmede aynı yerde kalır."""
    if t >= C3: L = iz(2, C3 - C2) * 1.5
    a = 1 - lin(t, 12.1, 12.5); lay, c = katman(); isi, ci = katman(); u = out(t, 9.75, 10.1); xs = L[0] - 24; uz = 470
    P = sk.Paint(AntiAlias=True, Color=renk(KIR, a), StrokeWidth=2.5, Style=sk.Paint.kStroke_Style)
    for k in (c, ci): k.drawLine(float(xs), float(L[1]), float(xs - uz * u), float(L[1]), P)
    p, w = yol('KIRMIZIDA DUR.', 44); m, mw = yol('MADDE 1', 19, .2); y = L[1] - 20; q = out(t, 9.9, 10.35)
    c.save(); c.translate(float(xs - uz + 4), float(y + 10 * (1 - q))); c.drawPath(p, sk.Paint(AntiAlias=True, Color=renk(KREM, a * q))); c.translate(0, -48); c.drawPath(m, sk.Paint(AntiAlias=True, Color=renk((226, 176, 104), a * q))); c.restore()
    # yazının arkasını hafifçe koyult
    g = np.exp(-((_g[1] - (xs - uz / 2)) / 330) ** 2 - ((_g[0] - (y - 18)) / 70) ** 2)[..., None]
    return parla(ust(im * (1 - .55 * g * a * q), lay), isi, 14, 1.2)

def parca(a):
    i, j, n = a
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x1080', '-r', str(FPS), '-i', '-',
        '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '10', '-preset', 'ultrafast', '-threads', '1', f'{B}/p{n:02d}.mp4'], stdin=subprocess.PIPE)
    for k in range(i, j): p.stdin.write(kare(k / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; return n
def video(bas=0., son=T):
    a, b = round(bas * FPS), round(son * FPS); s = list(range(a, b, 24)) + [b]
    with Pool(4) as q:
        for n in q.imap_unordered(parca, [(x, y, x // 24) for x, y in zip(s, s[1:])]): pass

# --- ses ------------------------------------------------------------------
SR = 48000
V = [(0, 16.6, 1.1), (16.7, 18.3, 19.15), (18.35, 19.75, 21.15), (19.7, 21.55, 22.95), (21.6, 23.9, 25.1), (23.98, 26.9, 27.35)]
def ses():
    N = int(T * SR); t = np.arange(N) / SR; r = np.random.default_rng(4)
    def oku(f, *a): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, *a, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
    def koy(m, s, at, g=1.):
        i = int(at * SR)
        if s.ndim == 1: s = np.stack([s, s], 1)
        if i < 0: s, i = s[-i:], 0
        n = min(len(s), N - i)
        if n > 0: m[i:i + n] += s[:n] * g
    def kenar(s, a, b):
        s = s.copy(); a, b = int(a * SR), int(b * SR); s[:a] *= np.linspace(0, 1, a)[:, None]; s[-b:] *= np.linspace(1, 0, b)[:, None]; return s
    def zarf(*n): return np.interp(t, [x for x, _ in n], [y for _, y in n])
    def suz(x, lo, hi):   # bant geçiren gürültü
        F = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR); w = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4); return np.fft.irfft(F * (w if x.ndim == 1 else w[:, None]), len(x), axis=0)
    v = np.zeros((N, 2)); k = oku('build/ses.mp3')
    for a, b, at in V: koy(v, kenar(k[int(a * SR):int(b * SR)], .01, .03), at)
    ort = np.zeros((N, 2))
    for n, a, b, ic, g in ((1, 2.3, C2, .4, 4), (2, C2, C3, 0, 3), (3, C3, 14.9, 0, 5), (5, D0, 20.75, .75, -4), (6, 20.6, 22.7, .5, 4), (7, 22.55, 24.75, 1.4, -3), (8, 24.9, 32, .4, 5)):
        koy(ort, kenar(oku(f'klip/{n}.mp4', '-ss', str(ic), '-t', str(b - a + .15)), .12 if n not in (3, 5) else .01, .25), a, 10 ** (g / 20))
    fx, muz = np.zeros((N, 2)), np.zeros((N, 2))
    # lamba uğultusu ve röle
    hum = sum(np.sin(2 * np.pi * f * t) * g for f, g in ((50, .5), (100, 1), (200, .35), (300, .22), (700, .05)))
    z = zarf((0, 0), (.5, 0), (.52, 1), (1.9, .8), (3.6, .1), (5, 0), (17, 0), (18, .9), (18.8, .9), (18.81, 0), (29.72, 0), (29.74, .9), (31.99, .9), (32, 0))
    fx += (hum * z * .020)[:, None]
    def tik(sure, f, son): x = np.arange(int(sure * SR)) / SR; return suz(r.normal(size=len(x)), f, f * 3) * np.exp(-x * son)
    def role(at, g): koy(fx, tik(.12, 900, 60), at, g); koy(fx, tik(.2, 160, 32), at + .012, g * 1.6)
    role(.5, .32); role(18.81, .30); role(29.72, .30); role(32.0, .34)
    # kurallar: belirirken daktilo, silinirken kalem çizgisi
    L = satirlar(); koy(fx, tik(.08, 1200, 70), 9.8, .10); koy(fx, tik(.08, 1200, 70), 9.95, .12)
    for i, l in enumerate(L):
        pan = np.clip(.5 + l['x'] * FOK / (l['z'] + 1500) / W, .1, .9); st = lambda s: np.stack([s * np.sqrt(1 - pan), s * np.sqrt(pan)], 1)
        koy(fx, st(tik(.07, 1300 + 500 * r.random(), 80)), l['t0'], .13 if i < 3 else .045)
        x = np.arange(int(.17 * SR)) / SR; koy(fx, st(suz(r.normal(size=len(x)), 1800, 5200) * np.sin(np.pi * x / x[-1]) ** .6), l['t1'], .055 if l['t1'] < 16.4 else .028)
    x = np.arange(int(.24 * SR)) / SR; koy(fx, suz(r.normal(size=len(x)), 900, 4200) * np.sin(np.pi * x / x[-1]) ** .5, 18.5, .15)
    x = np.arange(int(.9 * SR)) / SR; koy(fx, suz(r.normal(size=(len(x), 2)), 500, 3200) * (np.sin(np.pi * x / x[-1]) ** 2)[:, None], 18.8, .13)   # kâğıtlar
    x = np.arange(int(2.6 * SR)) / SR; koy(fx, suz(r.normal(size=(len(x), 2)), 1500, 7000) * (np.sin(np.pi * x / x[-1]) ** 2)[:, None], 27.0, .035)  # toz toplanır
    for b in (22.8, 23.62, 24.4):   # kalp atışı
        for d, g in ((0, .30), (.2, .2)): x = np.arange(int(.3 * SR)) / SR; koy(fx, np.sin(2 * np.pi * (46 * x + 1.1 * (1 - np.exp(-x * 30)))) * np.exp(-x * 13), b + d, g)
    def ped(fs, zz, g):
        for c in (0, 1):
            for f in fs:
                for d in (-.3, .05, .37):
                    w = 2 * np.pi * (f + d * (1 + c * .3)) * t + r.random() * 6.28; muz[:, c] += g * zz * (np.sin(w) + .33 * np.sin(2 * w) + .1 * np.sin(3 * w)) / len(fs)
    ped([36.7, 73.4, 110], zarf((0, 0), (1.9, 0), (3.6, 1), (14.8, 1.1), (17.3, 1.4), (17.45, .12), (18.8, .12), (18.82, 0), (24.9, 0), (25.4, 1.1), (30, 1.2), (31.98, 1), (32.02, .15), (33, 0)), .05)
    ped([146.8, 174.6, 220], zarf((0, 0), (5.7, 0), (10, .35), (11, .5), (15, .9), (17.3, 1.3), (17.42, 0), (33, 0)), .03)
    ped([116.5, 174.6, 233, 293.7, 349.2], zarf((0, 0), (18.93, 0), (19.1, 1), (20.5, 1), (20.75, 0), (33, 0)), .05)
    ped([293.7, 311.1], zarf((0, 0), (22.7, 0), (24.6, .8), (24.75, 0), (33, 0)), .016)
    ped([73.4, 146.8, 174.6, 220, 293.7], zarf((0, 0), (26.5, 0), (29.6, 1), (31.98, 1), (32.04, .1), (33, 0)), .045)
    # hızlanan nabız: 11.1'den silinmeye
    a = 11.05; d = .62
    while a < 17.3: x = np.arange(int(.22 * SR)) / SR; koy(muz, np.sin(2 * np.pi * 73.4 * x) * np.exp(-x * 20), a, .05 + .07 * (a - 11) / 6.3); a += d; d = max(.115, d * .925)
    def vur(at, g, f=48): x = np.arange(int(2.4 * SR)) / SR; koy(muz, np.sin(2 * np.pi * (f * x + 3 * (1 - np.exp(-x * 9)))) * np.exp(-x * 2.2) + .2 * suz(r.normal(size=len(x)), 80, 2500) * np.exp(-x * 25), at, g)
    vur(1.95, .16, 41); vur(18.5, .24); vur(29.72, .30, 41)
    rms = lambda s: np.sqrt((s[np.abs(s).max(1) > .01] ** 2).mean())
    e = np.convolve(np.abs(v).max(1), np.ones(4800) / 4800, 'same'); duc = 1 - .42 * np.clip(e / .05, 0, 1)
    mix = v * (.13 / rms(v)) + ((ort + muz * 1.1) * duc[:, None]) + fx * (1 - .25 * np.clip(e / .05, 0, 1))[:, None]
    mix *= zarf((0, 1), (32.4, 1), (33, 0))[:, None]; mix.astype(np.float32).tofile(f'{B}/mix.f32'); print('tepe', np.abs(mix).max())

def birlestir():
    ps = sorted(f for f in os.listdir(B) if f[0] == 'p' and f.endswith('.mp4')); assert len(ps) == int(T)
    open(f'{B}/liste.txt', 'w').write(''.join(f"file '{p}'\n" for p in ps))
    ff('-f', 'concat', '-safe', '0', '-i', f'{B}/liste.txt', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', f'{B}/mix.f32', '-vf', 'setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709',
       '-af', 'loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000', '-t', str(T), '-c:v', 'libx264', '-crf', '18', '-maxrate', '16M', '-bufsize', '32M', '-preset', 'fast', '-pix_fmt', 'yuv420p',
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', 'son_yasa_intro_2.mp4')
def _k(t): cv2.imwrite(f'{B}/kare_{t:05.2f}.jpg', cv2.cvtColor(kare(t), cv2.COLOR_RGB2BGR)); return t
if __name__ == '__main__':
    os.makedirs(f'{B}/k', exist_ok=True); i = sys.argv[1]
    if i == 'kare':
        ts = [float(x) for x in sys.argv[2].split(',')]
        with Pool(4) as q: q.map(_k, ts, 1)
        ims = [cv2.resize(cv2.imread(f'{B}/kare_{t:05.2f}.jpg')[138:942], (640, 268)) for t in ts]
        while len(ims) % 3: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(f'{B}/sayfa.jpg', np.vstack([np.hstack(ims[a:a + 3]) for a in range(0, len(ims), 3)]))
    elif i == 'video': video(*[float(x) for x in sys.argv[2:4]])
    else: globals()[i]()

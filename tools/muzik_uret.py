#!/usr/bin/env python3
"""Fon müziği üreticisi (kredisiz, kendi bestemiz): python3 tools/muzik_uret.py [ogretici masal yaratici]
Çıktı: assets/music/bg_<tür>.ogg (kesintisiz döner). Modern ve sakin: sıcak elektro piyano, gitar, yumuşak bas ve davul;
ksilofon, ıslık gibi "çocuksu" sesler yok. Konuşmanın bandı (1-4 kHz) bilerek boş bırakılır."""
import os, subprocess, sys
import numpy as np
from scipy.signal import butter, fftconvolve, lfilter, sosfilt
SR = 44100; KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = np.random.default_rng(7)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def suz(x, f, tip="low", d=2): return sosfilt(butter(d, f, tip, fs=SR, output="sos"), x, axis=-1)
def zarf(n, a, r):
    e = np.ones(n); a = max(1, int(a * SR)); r = max(1, min(n, int(r * SR))); e[:a] = np.linspace(0, 1, a)[:n] ** 1.5; e[-r:] *= np.linspace(1, 0, r) ** 1.5; return e
class Iz:
    def __init__(s, n): s.b = np.zeros((2, n)); s.n = n
    def ek(s, x, t, v=1., pan=0.):
        x = np.atleast_2d(x); x = np.vstack([x[0], x[-1]]) * v; g = np.array([[np.cos((pan + 1) * np.pi / 4)], [np.sin((pan + 1) * np.pi / 4)]]) * 1.414
        i = (int(t * SR) + np.arange(x.shape[1])) % s.n; np.add.at(s.b[0], i, x[0] * g[0]); np.add.at(s.b[1], i, x[1] * g[1])   # kuyruk başa sarar: döngü kesintisiz
def epiyano(m, sure, v):   # Rhodes benzeri FM
    n = int((sure + .9) * SR); t = np.arange(n) / SR; f = hz(m); o = []
    for d in (-.0012, .0012):
        w = 2 * np.pi * f * (1 + d) * t; o.append(np.sin(w + (1.1 * v * np.exp(-t * 3.2) + .12) * np.sin(w)) + .10 * v * np.exp(-t * 9) * np.sin(w * 7))
    return np.array(o) * np.exp(-t * (.7 + f / 900)) * zarf(n, .004, .8) * v
def piyano(m, sure, v):    # keçeli piyano: yumuşak, koyu
    n = int((sure + 1.6) * SR); t = np.arange(n) / SR; f = hz(m); x = np.zeros((2, n))
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + .0004 * k * k)
        if fk > 6000: break
        for c, d in ((0, .9996), (1, 1.0004)): x[c] += np.sin(2 * np.pi * fk * d * t + k) * np.exp(-t * (.8 + .45 * k + f / 700)) / k ** (2.0 - .5 * v)
    return x * zarf(n, .006, 1.4) * v * .8
def gitar(m, sure, v, koyu=.5):   # Karplus-Strong naylon tel
    n = int((sure + .5) * SR); P = SR / hz(m) - koyu * .5; N = int(P); fr = P - N; b = suz(R.uniform(-1, 1, N + 1), 1500 + 2600 * v); e = np.zeros(n); e[:N] = b[:N] - b[:N].mean()
    g = .996 - (.012 if sure < .2 else 0); a = np.zeros(N + 3); a[0] = 1; a[N] = -g * (1 - koyu * .5) * (1 - fr); a[N + 1] = -g * (koyu * .5 * (1 - fr) + (1 - koyu * .5) * fr); a[N + 2] = -g * koyu * .5 * fr
    y = lfilter([1], a, e); return y / (np.abs(y).max() + 1e-9) * zarf(n, .001, .35) * v * .55
def ped(notalar, sure, kes=1100, at=.7):   # sıcak yaylı/synth zemin
    n = int((sure + 1.2) * SR); t = np.arange(n) / SR; x = np.zeros((2, n))
    for m in notalar:
        for i, d in enumerate((-.0045, -.002, .0008, .0025, .005)):
            f = hz(m) * (1 + d + .0012 * np.sin(2 * np.pi * (.21 + .07 * i) * t + i)); ph = np.cumsum(f) / SR + R.random(); w = sum(np.sin(2 * np.pi * k * ph) / k for k in range(1, 7)); x[i % 2] += w * .5; x[1 - i % 2] += w * .18
    return suz(x, kes) * zarf(n, at, 1.1) * .16
def bas(m, sure, v=1.):
    n = int((sure + .06) * SR); t = np.arange(n) / SR; w = 2 * np.pi * hz(m) * t; return np.tanh(1.3 * (np.sin(w) + .28 * np.sin(2 * w) * np.exp(-t * 5) + .10 * np.sin(3 * w) * np.exp(-t * 9))) * zarf(n, .008, .06) * np.exp(-t * .7) * v * .6
def kik(v=1.): t = np.arange(int(.32 * SR)) / SR; return np.sin(2 * np.pi * (48 * t + 62 / 26 * (1 - np.exp(-t * 26)))) * np.exp(-t * 11) * zarf(len(t), .002, .05) * v
def trampet(v=1.): t = np.arange(int(.22 * SR)) / SR; return (suz(R.normal(0, 1, len(t)), [900, 5200], "band") * np.exp(-t * 24) * .42 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * .35) * v
def alkis(v=1.):
    t = np.arange(int(.25 * SR)) / SR; e = sum(np.where(t >= d, np.exp(-(t - d) * (90 if d < .02 else 22)), 0) for d in (0, .010, .021)); return suz(R.normal(0, 1, len(t)), [1000, 4500], "band") * e * .30 * v
def zil(v=1., s=.045): t = np.arange(int(s * 4 * SR)) / SR; return suz(R.normal(0, 1, len(t)), 7500, "high") * np.exp(-t / s) * .16 * v
def yanki(x, s=1.8, k=.2, kes=4200):
    n = int(s * 1.6 * SR); t = np.arange(n) / SR; o = []
    for c in range(2): h = suz(np.random.default_rng(3 + c).normal(0, 1, n), kes) * np.exp(-t * 6.9 / s); h[:int(.018 * SR)] = 0; h /= np.sqrt((h ** 2).sum()); w = fftconvolve(np.concatenate([x[c][-n:], x[c]]), h)[n:n + x.shape[1]]; o.append(w)
    return x + k * suz(np.array(o), 180, "high")
EQ = "bass=g=-6:f=150,equalizer=f=1000:t=q:w=0.7:g=4,treble=g=5:f=4500"   # telefon hoparlöründe de duyulsun
def bitir(ad, x, hedef=-17.0):
    x = suz(np.hstack([x[:, -SR:], x]), 38, "high")[:, SR:]; x = x / np.sqrt((x ** 2).mean()) * .12; x = np.tanh(x * 1.25) / 1.25
    w = f"/tmp/{ad}.f32"; x.T.astype("<f4").tofile(w); c = os.path.join(KOK, "assets/music", f"bg_{ad}.ogg"); g = ["ffmpeg", "-v", "info", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", w]
    l = subprocess.run(g + ["-af", EQ + ",ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; I = float(l.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
    subprocess.run(g + ["-af", f"{EQ},volume={hedef - I}dB,alimiter=limit=0.9:level=0", "-c:a", "libvorbis", "-q:a", "5", c], check=True, capture_output=True); os.remove(w); print(ad, round(x.shape[1] / SR, 1), "sn", round(I, 1), "->", hedef, "LUFS")
def duk(n, vurus, d=.45, s=.22):   # davul vurdukça zemin hafif kısılır (modern pompalama)
    g = np.ones(n); k = int(s * SR); e = 1 - d * (1 - np.linspace(0, 1, k)) ** 2
    for t in vurus: i = (int(t * SR) + np.arange(k)) % n; g[i] = np.minimum(g[i], e)
    return g

def ogretici():   # 98 vuruş: sıcak, modern lo-fi pop
    B = 60 / 98; O = 4 * B; N = 40; n = int(N * O * SR); ak, gt, z, bs, dv = (Iz(n) for _ in range(5)); vu = []
    A = [(38, (54, 57, 61, 64)), (35, (54, 57, 61, 62)), (43, (54, 57, 59, 62)), (45, (55, 57, 62, 64))]; C = [(40, (55, 59, 62, 66)), (42, (57, 61, 64, 66)), (43, (57, 59, 62, 66)), (45, (55, 59, 62, 64))]
    for o in range(N):
        bl = o // 8; k, ch = (C if bl == 2 else A)[o % 4]; T = o * O; dr = bl != 0 or o >= 4
        for vt, l, v in ((0, 1.4, .8), (1.5, .4, .5), (2.5, 1.3, .65)):
            for i, m in enumerate(ch): ak.ek(epiyano(m, l * B, v), T + (vt * B) + i * .011, .30, (i - 1.5) * .22)
        z.ek(ped([m for m in ch[:3]] + [ch[3] + 12], O, 900 + 250 * (bl >= 2)), T, .55 if bl else .4)
        ar = [ch[0], ch[2], ch[1] + 12, ch[3], ch[2], ch[0] + 12, ch[3], ch[1] + 12]
        if bl in (1, 2, 4) or (bl == 3 and o % 8 >= 4):
            for i, m in enumerate(ar):
                if (i, o % 2) not in ((0, 1), (5, 0)): gt.ek(gitar(m, B * .5, .5 + .25 * (i % 3 == 0)), T + (i * .5 + (.06 if i % 2 else 0)) * B, .34, .45 if i % 2 else -.45)
        if dr:
            for vt, l, m in ((0, 1.3, k), (1.5, .45, k), (2, .9, k + 7 if k < 40 else k), (3.5, .4, k + 12 if o % 4 == 3 else k)): bs.ek(bas(m, l * B), T + vt * B, .62)
            for vt in (0, 1.75, 2) if o % 2 else (0, 2.5): dv.ek(kik(), T + vt * B, .62); vu.append(T + vt * B)
            for vt in (1, 3): dv.ek(trampet(), T + (vt + .012) * B, .34)
            for i in range(8): dv.ek(zil(.9 if i % 2 else .55, .030 if i != 7 else .09), T + (i * .5 + (.06 if i % 2 else 0)) * B, .42, .25)
    g = duk(n, vu, .32); return yanki(ak.b * g, 1.6, .18) + yanki(gt.b, 1.9, .26) + z.b * g + bs.b * (.7 + .3 * g) + yanki(dv.b, .7, .06)
def masal():      # 74 vuruş: sinematik, sıcak; keçeli piyano, yaylı, arp
    B = 60 / 74; O = 4 * B; N = 32; n = int(N * O * SR); py, ya, ar, bs, dv = (Iz(n) for _ in range(5))
    A = [(41, (53, 57, 60, 64)), (40, (52, 55, 60, 64)), (38, (53, 57, 60, 62)), (46, (53, 58, 62, 65))]; C = [(43, (55, 58, 62, 65)), (36, (52, 55, 58, 62)), (45, (52, 57, 60, 64)), (38, (53, 57, 62, 65))]
    ez = {0: [(0, 72, 2), (2, 76, 1), (3, 77, 1)], 1: [(0, 79, 3)], 2: [(0, 77, 1.5), (1.5, 76, .5), (2, 74, 2)], 3: [(0, 72, 1), (1, 74, 3)], 4: [(0, 74, 2), (2, 77, 2)], 5: [(0, 76, 3)], 6: [(0, 72, 1.5), (1.5, 74, .5), (2, 76, 2)], 7: [(0, 74, 4)]}
    for o in range(N):
        bl = o // 8; k, ch = (C if bl == 2 else A)[o % 4]; T = o * O
        for i, m in enumerate((ch[0], ch[2], ch[3], ch[1] + 12, ch[3], ch[2], ch[1], ch[2])): py.ek(piyano(m, B, .42 + .14 * (i in (0, 4)) + R.uniform(-.04, .04)), T + i * .5 * B + R.uniform(0, .012), .42, -.25 + .07 * i)
        py.ek(piyano(k, O, .5), T, .5)
        ya.ek(ped([k + 12] + list(ch[1:]) + ([ch[0] + 24] if bl in (1, 3) else []), O, 1000 + 450 * (bl in (1, 3)), 1.1), T, .85 if bl else .55)
        if bl in (1, 3):
            for vt, m, l in ez[o % 8]: py.ek(piyano(m, l * B, .62), T + vt * B, .40, .15)
        if bl == 2 and o % 2 == 0:
            for i, m in enumerate(list(ch) + [c + 12 for c in ch] + [ch[0] + 24]): ar.ek(gitar(m, B, .45, .35), T + i * .125 * B * 1.3, .20, -.5 + i * .12)
        if bl: bs.ek(bas(k, O * .9, .8), T, .42)
        if bl in (1, 2, 3):
            dv.ek(suz(kik(), 140), T, .55)
            if o % 2: dv.ek(suz(kik(.6), 140), T + 2.5 * B, .5)
    return yanki(py.b, 2.6, .34) + yanki(ya.b, 2.8, .30) + yanki(ar.b, 2.8, .5) + bs.b + yanki(dv.b, 1.6, .16)
def yaratici():   # 108 vuruş: neşeli, modern funk-elektronik
    B = 60 / 108; O = 4 * B; N = 40; n = int(N * O * SR); ak, gt, z, bs, dv = (Iz(n) for _ in range(5)); vu = []
    A = [(45, (55, 59, 60, 64)), (38, (54, 57, 60, 64)), (43, (54, 57, 59, 62)), (40, (55, 59, 62, 66))]; C = [(36, (55, 59, 62, 64)), (38, (54, 57, 60, 64)), (47, (54, 57, 62, 66)), (40, (55, 59, 62, 66))]
    for o in range(N):
        bl = o // 8; k, ch = (C if bl in (2,) else A)[o % 4]; T = o * O
        if k > 44: k -= 12
        for vt, l, v in ((0, .7, .8), (1.75, .3, .55), (2.5, .3, .6), (3.25, .4, .5)):
            for i, m in enumerate(ch): ak.ek(epiyano(m, l * B, v), T + vt * B + i * .004, .27, (i - 1.5) * .2)
        z.ek(ped(ch, O, 850 + 300 * (bl == 2)), T, .5)
        if bl:
            for vt in (.5, .75, 1.5, 2.25, 2.75, 3.5):
                for i, m in enumerate(ch[1:]): gt.ek(gitar(m + 12, .08, .5, .3), T + vt * B + i * .006, .17, .5)
        if bl in (3, 4):
            for vt, m in ((0, ch[3]), (.75, ch[2]), (1.5, ch[3]), (2.5, ch[1] + 12), (3, ch[2])): gt.ek(gitar(m, B * .7, .6), T + vt * B, .32, -.45)
        for vt, l, m in ((0, .6, k), (.75, .2, k), (1.5, .4, k + 12), (2.25, .2, k), (2.5, .5, k + 7), (3.5, .4, k)): bs.ek(bas(m, l * B), T + vt * B, .60 if bl or o >= 4 else 0)
        if bl or o >= 4:
            for vt in ((0, 2, 2.75) if o % 2 else (0, 1.75, 2)): dv.ek(kik(), T + vt * B, .60); vu.append(T + vt * B)
            for vt in (1, 3): dv.ek(alkis(), T + vt * B, .55); dv.ek(trampet(.6), T + vt * B, .25)
            for i in range(16): dv.ek(zil((.9, .35, .65, .4)[i % 4], .10 if i == 10 else .025), T + (i * .25 + (.03 if i % 2 else 0)) * B, .36, .25)
    g = duk(n, vu, .36, .2); return yanki(ak.b * g, 1.2, .14) + yanki(gt.b, 1.4, .2) + z.b * g + bs.b * (.7 + .3 * g) + yanki(dv.b, .6, .06)
if __name__ == "__main__":
    for ad in sys.argv[1:] or ["ogretici", "masal", "yaratici"]: bitir(ad, globals()[ad]())

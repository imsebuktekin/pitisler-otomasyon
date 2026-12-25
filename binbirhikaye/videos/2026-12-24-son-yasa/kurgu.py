"""Son Yasa - 30 sn'lik intro kurgusu: klip/1..8.mp4 + build/ses.mp3 -> son_yasa_intro.mp4
Çalıştır: node baslik.js && /root/tts/v/bin/python kurgu.py   (numpy + ffmpeg gerekir)"""
import subprocess, numpy as np
SR, T, FPS = 48000, 30.0, 24
# klip, başlangıç, bitiş, klip içi başlangıç, dikey kadraj (0 üst - 276 alt), klip sesi (dB)
P = [(1, 0, 5.125, 0, 40, 6), (2, 5.125, 10.375, 0, 0, 4), (3, 10.375, 14.208, 0, 138, 8), (4, 14.208, 17.458, 0, 0, -5),
     (5, 17.458, 19.5, .8, 100, -6), (6, 19.5, 21.375, 1, 60, 3), (7, 21.375, 23.5, 1.6, 120, -4), (8, 23.5, 30, .7, 138, 6)]
# seslendirme parçaları: kaynak başlangıç, bitiş, videodaki yer
V = [(0, 16.6, .4), (16.7, 18.3, 17.55), (18.35, 19.75, 19.65), (19.8, 21.55, 21.55), (21.6, 26.9, 23.75)]
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def oku(f, *a):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, *a, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(float)
N = int(T * SR); t = np.arange(N) / SR
def koy(m, s, at, g=1.):
    i = int(at * SR); n = min(len(s), N - i); m[i:i + n] += s[:n] * g
def kenar(s, a=.03, b=.03):
    s = s.copy(); a, b = int(a * SR), int(b * SR)
    s[:a] *= np.linspace(0, 1, a)[:, None]; s[-b:] *= np.linspace(1, 0, b)[:, None]; return s
# --- ses ---
ses = np.zeros((N, 2)); kay = oku('build/ses.mp3')
for a, b, at in V: koy(ses, kenar(kay[int(a * SR):int(b * SR)], .01, .02), at)
ort = np.zeros((N, 2))
for k, a, b, ic, _, g in P:
    s = oku(f'klip/{k}.mp4', '-ss', str(ic), '-t', str(b - a + .2))
    koy(ort, kenar(s, .08, .2), a, 10 ** (g / 20))
def zarf(*n): return np.interp(t, [x for x, _ in n], [y for _, y in n])
rng = np.random.default_rng(7); muz = np.zeros((N, 2))
def ped(fs, z, g):  # hafif akortsuz, geniş pes ped
    for c in (0, 1):
        for f in fs:
            for d in (-.35, .0, .4):
                w = 2 * np.pi * (f + d * (1 + c * .3)) * t + rng.random() * 6.28
                muz[:, c] += g * z * (np.sin(w) + .35 * np.sin(2 * w) + .12 * np.sin(3 * w)) / len(fs)
ped([36.7, 73.4, 110], zarf((0, 0), (2, 1), (16.3, 1.2), (16.5, .1), (19.5, 0), (21.3, .1), (21.6, 1.3), (28.5, 1), (30, 0)), .05)      # re
ped([146.8, 174.6, 220], zarf((0, 0), (5, .0), (10.3, .5), (16.3, .9), (16.5, 0), (30, 0)), .03)                                    # re minör
ped([116.5, 174.6, 233, 293.7, 349.2], zarf((0, 0), (17.2, 0), (17.8, 1), (19.1, 1), (19.55, 0), (30, 0)), .05)                     # si bemol majör: özgürlük
ped([73.4, 146.8, 174.6, 220, 293.7], zarf((0, 0), (23.4, 0), (26, 1), (28.5, .9), (30, 0)), .045)
def vur(at, g, f=52):   # sinematik darbe
    x = np.arange(int(2.6 * SR)) / SR
    s = np.sin(2 * np.pi * (f * x + 28 * (1 - np.exp(-x * 9)) / 9)) * np.exp(-x * 2.1) + .25 * rng.normal(size=len(x)) * np.exp(-x * 28)
    koy(muz, np.stack([s, s], 1), at, g)
vur(5.125, .10); vur(16.46, .26); vur(21.4, .3, 44); vur(26.1, .32, 41)
x = np.arange(int(2.6 * SR)) / SR; g = np.cumsum(rng.normal(size=(len(x), 2)), 0); g = np.diff(g, axis=0, prepend=0) * (x / x[-1])[:, None] ** 3
koy(muz, g, 16.46 - 2.6, .035)   # yükselen nefes, lamba sönünce kesilir
def rms(s): s = s[np.abs(s).max(1) > .01]; return np.sqrt((s ** 2).mean())
env = np.convolve(np.abs(ses).max(1), np.ones(4800) / 4800, 'same'); duc = 1 - .45 * np.clip(env / .05, 0, 1)
mix = ses * (.13 / rms(ses)) + (ort + muz * 1.1) * duc[:, None]
mix *= zarf((0, 0), (.25, 1), (28.9, 1), (30, 0))[:, None]
mix.astype(np.float32).tofile('build/mix.f32'); print('tepe', np.abs(mix).max())
# --- görüntü ---
fc, gir = [], []
for i, (k, a, b, ic, y, _) in enumerate(P):
    gir += ['-i', f'klip/{k}.mp4']; n = round((b - a) * FPS)
    fc.append(f'[{i}:v]trim=start={ic},setpts=PTS-STARTPTS,fps={FPS},trim=end_frame={n},scale=1920:1080:flags=lanczos:out_color_matrix=bt709:out_range=tv,unsharp=5:5:0.5:5:5:0,crop=1920:804:0:{y},noise=alls=2:allf=t,pad=1920:1080:0:138:black,format=yuv420p,setsar=1[v{i}]')
fc.append(''.join(f'[v{i}]' for i in range(len(P))) + f'concat=n={len(P)}:v=1[v]')
fc.append(f'[{len(P)}:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p,fade=in:st=25.9:d=1.0:alpha=1[t];[v][t]overlay=0:0:shortest=1,fade=in:st=0:d=0.7,fade=out:st=29.2:d=0.8,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709[o]')
ff(*gir, '-loop', '1', '-framerate', str(FPS), '-t', str(T), '-i', 'build/baslik.png', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'build/mix.f32',
   '-filter_complex', ';'.join(fc), '-map', '[o]', '-map', f'{len(P) + 1}:a', '-af', 'loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000', '-t', str(T),
   '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-c:v', 'libx264', '-crf', '19', '-maxrate', '16M', '-bufsize', '32M', '-preset', 'fast', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', 'son_yasa_intro.mp4')

"""Toplu ses dosyasını verilen saniyelerden repliklere böler (kesim yerleri ElevenLabs'in döndürdüğü kelime zamanlarından okunur).

Kullanım: python3 tools/kes.py <ses.mp3> <audio_klasörü> <id,id,...> <sn,sn,...>   (kesim sayısı = replik sayısı - 1)
Her kesim, en yakın (en çok 0,6 sn uzaktaki) sessizliğin ortasına kaydırılır; yakında sessizlik yoksa durur.
"""
import re, subprocess, sys

f, out, ids, cuts = sys.argv[1], sys.argv[2], sys.argv[3].split(","), [float(x) for x in sys.argv[4].split(",")]
assert len(cuts) == len(ids) - 1, "kesim sayısı replik sayısından bir eksik olmalı"
e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=noise=-36dB:d=0.09", "-f", "null", "-"], capture_output=True, text=True).stderr
sil = list(zip(map(float, re.findall(r"silence_start: ([\d.]+)", e)), map(float, re.findall(r"silence_end: ([\d.]+)", e))))
b = [0.0]
for c in cuts:
    s = min(sil, key=lambda g: 0 if g[0] <= c <= g[1] else min(abs(g[0] - c), abs(g[1] - c)))
    assert s[0] - .6 <= c <= s[1] + .6, f"{c} yakınında sessizlik yok"
    b.append((s[0] + s[1]) / 2)
assert b == sorted(set(b)), "iki kesim aynı sessizliğe düştü"
for i, a in enumerate(b):
    to = ["-to", str(b[i + 1])] if i + 1 < len(b) else []
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-ss", str(a), *to, "-i", f, "-b:a", "128k", f"{out}/{ids[i]}.mp3"])
print(len(ids), "replik kesildi:", [round(x, 2) for x in b])

"""DENETÇİ (kullanıcı, 2026-12-24): video ve görseller yayından ÖNCE denetlenir, tutarsızlık düzeltilir, ondan sonra yayınlanır.

  python3 tools/denetci.py olc   episodes/<tarih>      çizilmiş videoyu ölçer + denetçi ajan için kare sayfaları çıkarır (build/denetim/); HATA varsa çıkış kodu 1
  python3 tools/denetci.py onay  episodes/<tarih> --puan hikaye=9,gorsel=9,hareket=8,kapak=9,ses=9 --duzeltilen "..."   ajanın kararını yazar (hepsi en az 8)
  python3 tools/denetci.py kapi  episodes/<tarih>      yayın kapısı: onay yoksa ya da bölüm onaydan sonra değiştiyse yayın durur

Ritim ve titreme ölçümü "Claude Video 2.0" yeteneğinin (github.com/ItsssssJack/claude-video-2, MIT, © 2026 Claude Video Studio contributors) pacing_check.py
yönteminden uyarlandı: sınırlar çocuk videosuna göre, ölçüm numpy ile uzun videoya uygun. Ajanın görevi: .claude/agents/pitisler-denetci.md
"""
import argparse, hashlib, json, os, re, subprocess, sys
KONU = ("hikaye", "gorsel", "hareket", "kapak", "ses")
oku = lambda p: json.load(open(p))
imza = lambda D: hashlib.sha1(open(os.path.join(D, "episode.json"), "rb").read()).hexdigest()

def bilgi(v):
    q = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,duration", "-of", "json", v]))["streams"]
    g = next(s for s in q if s["codec_type"] == "video"); a = next((s for s in q if s["codec_type"] == "audio"), None)
    return g["width"], g["height"], float(g["duration"]), float(a["duration"]) if a else 0

def ritim(v, w, h):
    """Saniyede 10 kare, 160 piksel gri: donuk an, siyah/boş kare, titreme."""
    import numpy as np
    H = int(160 * h / w / 2) * 2; p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", f"fps=10,scale=160:{H},format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    on, son, i, donuk, bos, tit, G = None, 0, 0, [], [], [], []
    while len(b := p.stdout.read(160 * H)) == 160 * H:
        f = np.frombuffer(b, np.uint8).reshape(H, 160).astype(np.int16)
        if f.std() < 4: bos.append(i / 10)
        if on is not None and (abs(f - on) > 14).mean() > .004:
            if (i - son) / 10 > 2: donuk.append((son / 10, i / 10))
            son = i
        G.append(f)
        if len(G) > 3: G.pop(0)
        if len(G) == 3 and (abs(G[1] - G[0]) > 30).mean() > .10 and (abs(G[2] - G[0]) > 30).mean() < .2 * (abs(G[1] - G[0]) > 30).mean(): tit.append((i - 1) / 10)
        on = f; i += 1
    if (i - son) / 10 > 2: donuk.append((son / 10, i / 10))
    return donuk, bos, tit

def sessiz(v):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", v, "-vn", "-af", "silencedetect=n=-45dB:d=1.5", "-f", "null", "-"], capture_output=True, text=True).stderr
    return [(round(float(b) - float(d), 1), float(d)) for b, d in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", e)]

def sayfalar(v, tl, cik, ad, sut):
    """Her yeni repliğin BAŞINDAN (B) ve SONUNDAN (S) birer kare + konuşmasız hareketten 2 sn'de bir kare (H); eski öykülerde her replikten bir kare.
    Denetçi böylece söylenenle görünenin aynı anda olup olmadığını ve hareketin yönünü görür (kullanıcı, 2026-12-24)."""
    from concurrent.futures import ThreadPoolExecutor
    from io import BytesIO
    from PIL import Image, ImageDraw, ImageFont
    L, bl = [l for s in tl["segments"] for l in s.get("lines") or []], next((c["start"] for c in tl.get("chapters") or [] if c.get("arka")), 1e9)
    P0 = []
    for i, l in enumerate(L):
        u = l["end"] - l["start"]; yeni = l["start"] < bl
        P0 += [{**l, "t": l["start"] + min(.35, u * .2), "k": "B"}, {**l, "t": l["end"] - min(.15, u * .1), "k": "S"}] if yeni else [{**l, "t": (l["start"] + l["end"]) / 2, "k": "eski"}]
        g = L[i + 1]["start"] if i + 1 < len(L) else l["end"]; x = l["end"] + 1.5
        while yeni and g - l["end"] > 3 and x < g - .5: P0.append({**l, "t": x, "k": "H", "text": "(konuşma yok, hareket)"}); x += 2
    L = P0
    dik = tl.get("mode") == "short"; W, H = (270, 480) if dik else (480, 270); font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
    def kare(l):
        t = l["t"]
        return t, Image.open(BytesIO(subprocess.check_output(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", v, "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "image2pipe", "-c:v", "mjpeg", "-q:v", "4", "-"])))
    with ThreadPoolExecutor(4) as p: K = list(p.map(kare, L))
    n = sut * (3 if dik else 6)
    for s in range(0, len(L), n):
        P = L[s:s + n]; S = Image.new("RGB", (sut * (W + 6), -(-len(P) // sut) * (H + 50)), "white"); d = ImageDraw.Draw(S)
        for i, l in enumerate(P):
            t, im = K[s + i]; x, y = i % sut * (W + 6), i // sut * (H + 50); S.paste(im, (x, y)); m = f"{int(t // 60)}:{t % 60:04.1f} {l['k']} {l.get('id', '')} {l.get('who', '')}: {l.get('text', '')}"; k = W // 8
            d.text((x + 2, y + H + 2), m[:k] + "\n" + m[k:2 * k], fill="black", font=font)
        S.save(os.path.join(cik, f"{ad}-{s // n + 1}.jpg"), quality=82)

def olc(D):
    B, cik = os.path.join(D, "build"), os.path.join(D, "build", "denetim"); os.makedirs(cik, exist_ok=True); H, U = [], []
    ep = oku(os.path.join(D, "episode.json"))
    for ad, dos, tlf, sut in (("uzun", "long.mp4", "timeline_long.json", 4), ("shorts", "short.mp4", "timeline_short.json", 6)):
        v, t = os.path.join(B, dos), os.path.join(B, tlf)
        if not os.path.exists(t): continue
        if not os.path.exists(v): H.append(f"{ad}: video yok"); continue
        tl = oku(t); w, h, sv, sa = bilgi(v); don, bos, tit = ritim(v, w, h)
        if abs(sv - tl["duration"]) > 1 or abs(sv - sa) > 1: H.append(f"{ad}: görüntü {sv:.1f} sn, ses {sa:.1f} sn, plan {tl['duration']:.1f} sn")
        kisa_izin = ep.get("type") != "compilation" and not ep.get("arka")   # TEKRAR YOK (kullanıcı, 2026-12-26): tekrarsız eski öykü yoksa "kısa video, tekrardan iyidir"
        if ad == "uzun" and sv < 360: (U if kisa_izin else H).append(f"uzun video {sv / 60:.1f} dk: en az 6 dakika olmalı" + (" (arkaya tekrarsız öykü yok: kısa video kabul, kullanıcı 2026-12-26)" if kisa_izin else ""))
        if ad == "shorts" and sv > 180: H.append(f"Shorts {sv:.0f} sn: en çok 180 sn")
        if len(bos) >= 5: H.append(f"{ad}: boş ya da siyah görüntü {bos[0]:.1f}. sn civarı (toplam {len(bos) / 10:.1f} sn)")
        for a, b in don: (H if b - a > 6 else U).append(f"{ad}: {a:.1f}-{b:.1f} sn arası görüntü donuk")
        for x in tit[:8]: U.append(f"{ad}: {x:.1f}. sn'de bir an görünüp kaybolan şey (titreme)")
        for a, s in sessiz(v): (H if s > 4 else U).append(f"{ad}: {a:.1f}. sn'de {s:.1f} sn sessizlik")
        for x in json.loads(subprocess.run(["node", os.path.join(os.path.dirname(os.path.abspath(__file__)), "kadraj.js"), t], capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1]):   # ayaklar ve zemin görünür, ev içi ve dışarı (kullanıcı, 2026-12-31 ve 2027-01-01)
            for k, soz in (("ayak", "ayaklar ve zemin"), ("bas", "baş"), ("yan", "bir karakterin yanı")):
                if x[k] > {"ayak": .10, "bas": .15, "yan": .20}[k]: H.append(f"{ad}: {x['bas_sn']}. sn'de başlayan {x['bg']} sahnesinde karelerin %{x[k] * 100:.0f}'inde {soz} kadraj dışında (kamera havada gibi durur)")
        bekleyen = None   # 3-2-1 sesi, rakamı ve cevap sırası; cevap sonraki sahnede de olabilir (kullanıcı, 2027-01-02)
        for s in tl.get("segments", []):
            sh = (s.get("scene") or {}).get("show") or {}
            L = s.get("lines") or (s.get("scene") or {}).get("lines") or []
            for l in L:
                if l.get("answer") and bekleyen is not None:
                    if not bekleyen or bekleyen[2] + .4 > l["start"]: H.append(f"{ad}: {l['start']:.1f}. sn'deki cevap geri sayım bitmeden geliyor ya da sayım yok ({l.get('id')})")
                    bekleyen = None
                if sh.get("type") == "choice" and sh.get("countdown") is not False: bekleyen = l.get("sayim") or bekleyen or []
        sayfalar(v, tl, cik, ad, sut)
    k = os.path.join(B, "thumbnail.jpg")
    if not os.path.exists(k): H.append("kapak yok")
    else:
        import shutil; shutil.copy(k, os.path.join(cik, "kapak.jpg"))
        if os.path.getsize(k) > 2_000_000: H.append("kapak 2 MB'tan büyük")
    if len(ep["title"]) > 62: H.append(f"başlık {len(ep['title'])} karakter (en çok 62)")
    json.dump({"bolum": os.path.basename(D), "imza": imza(D), "hata": H, "uyari": U}, open(os.path.join(cik, "rapor.json"), "w"), ensure_ascii=False, indent=1)
    print("\n".join([f"HATA {x}" for x in H] + [f"UYARI {x}" for x in U]) or "Ölçüm temiz"); return 1 if H else 0

def ayni_kapak(D):
    """KAPAK HER GÜN FARKLI (kullanıcı, 2026-12-27: "dün ve bugünkü kapak aynı olmuş"): son 6 günde aynı kapak yazısı ya da son 14 günde aynı mekânda aynı kahramanlar varsa o günü döndürür."""
    import datetime as dt
    kok, ad = os.path.split(os.path.abspath(D)); oku = lambda d: json.load(open(os.path.join(kok, d, "episode.json"))).get("thumbnail") or {}
    def iz(t): return str(t.get("title", "")).replace("|", " ").strip(), (str(t.get("bg")).split("@")[0], tuple(sorted(str(a.get("e")) for a in t.get("scene") or [] if str(a.get("e")) not in ("☂", "✨"))))
    if ad.startswith("es-"): return None   # İspanyolca sürüm aynı günün Türkçe videosunun sahnesini bilerek kullanır
    yazi, sahne = iz(oku(ad))
    for d in sorted(os.listdir(kok), reverse=True):
        if d == ad or not d[:4].isdigit() or not os.path.exists(os.path.join(kok, d, "episode.json")): continue
        gun = (dt.date.fromisoformat(ad[:10]) - dt.date.fromisoformat(d[:10])).days
        if not 0 <= gun <= 14: continue
        y, s = iz(oku(d))
        if (gun <= 6 and yazi and y == yazi) or (sahne[1] and s == sahne): return d
    return None

def onay(D, puan, duz):
    e = ayni_kapak(D)
    if e: print(f"DURDU: kapak {e} kapağıyla aynı (yazı ya da sahne). Videodaki BAŞKA bir bölümden yeni kapak sahnesi ve yeni yazı kur (kullanıcı, 2026-12-27)"); return 1
    p = {k: float(v) for k, v in (x.split("=") for x in puan.split(","))}; eks = [k for k in KONU if p.get(k, 0) < 8]
    if eks: print("ONAY YOK, 8'in altında ya da eksik:", ", ".join(eks), "-> düzelt, yeniden denetle"); return 1
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import arka_oyku, mantik_denetim   # kullanıcı, 2026-12-24
    ep = oku(os.path.join(D, "episode.json")); h = mantik_denetim.yazdir(ep)
    for d in ep.get("arka") or []: x = mantik_denetim.yazdir({"chapters": arka_oyku.bolumler(d)[1]}); h += x; x and print(f"^ eski öykü {d}: arka listesinden çıkar")
    if h: print("ONAY YOK: mantık hatası var. Sahneyi düzelt, yeniden çizdir"); return 1
    json.dump({"karar": "onay", "imza": imza(D), "puan": p, "duzeltilen": duz}, open(os.path.join(D, "DENETIM.json"), "w"), ensure_ascii=False, indent=1); print("Denetçi onayı yazıldı"); return 0

def kapi(D):
    f = os.path.join(D, "DENETIM.json")
    if not os.path.exists(f): print(f"::error::{D}: denetçi onayı yok (DENETIM.json). Yayın durdu; docs/GUNLUK_GOREV.md 'Denetçi'"); return 1
    o = oku(f)
    if o.get("karar") != "onay" or o.get("imza") != imza(D): print(f"::error::{D}: bölüm denetçi onayından sonra değişmiş. Yeniden denetle"); return 1
    print("Denetçi onayı tamam:", o["puan"]); return 0

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("is_", choices=("olc", "onay", "kapi")); a.add_argument("bolum"); a.add_argument("--puan", default=""); a.add_argument("--duzeltilen", default="")
    a = a.parse_args(); D = a.bolum.rstrip("/"); sys.exit(olc(D) if a.is_ == "olc" else onay(D, a.puan, a.duzeltilen) if a.is_ == "onay" else kapi(D))

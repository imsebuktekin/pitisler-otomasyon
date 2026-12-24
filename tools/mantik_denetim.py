"""MANTIK DENETİMİ (kullanıcı, 2026-12-24: "bu tarz mantık hatalarını tekrarlamamak için önlem al").

24 Aralık videosunda üç hata yayına çıktı: kedi çöp kamyonundan büyüktü; aile arabayla parka gelirken araba boş görünüyordu; kepçe kuma değil boşluğa kazıyordu.
Bu denetim üçünü çizimden ÖNCE bulur. make_episode.py bölümde hata varsa DURUR; tools/arka_oyku.py hatalı eski öyküyü yeni videonun arkasına almaz.
Tek başına: python3 tools/mantik_denetim.py episodes/2026-12-24 [...]     (eski öykülerin hepsi: --hepsi)
Bilerek yapılan istisna (oyuncak araba, masalda dev) sahnede gerekçeyle yazılır: dict(..., mantik_gec="oyuncak araba").
"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAT = json.load(open(os.path.join(ROOT, "assets", "sprites3d", "katalog.json")))
# Gerçek yükseklik (cm). Yeni hayvan ya da araç modeli eklenince buraya da yaz.
AILE = {"baba3": 180, "anne3": 165, "uras3": 120, "ada3": 100}
HAYVAN = {"karinca": 1, "ari": 2, "agustos": 4, "fare": 8, "kurbaga": 10, "civciv": 10, "balik": 15, "sincap": 20, "kaplumbaga": 25, "karga": 35, "baykus": 35, "tavsan": 30, "kedi": 30, "ordek": 40, "tavuk": 40, "horoz": 50,
          "tilki": 45, "kopek": 55, "kurt": 80, "kuzu": 60, "keci": 75, "domuz": 80, "aslan": 120, "esek": 130, "inek": 145, "ayi": 150, "at": 165, "fil": 300}
ARAC = {"araba": 150, "araba_ici": 170, "taksi": 150, "polis": 150, "saplanan": 260, "ambulans": 250, "cekici": 270, "traktor": 270, "kepce": 280, "damperli": 300, "ekskavator": 300, "otobus": 310, "itfaiye": 320, "cop": 320, "mikser": 350, "vinc": 400}
CM = {**AILE, **HAYVAN, **ARAC}
KAPALI = {"araba", "taksi", "otobus"}                    # içi görünmeyen araçlar; içi görünen kesit: araba_ici
KAZAN, HEDEF = {"kepce", "ekskavator"}, {"kum", "camur", "camur_on"}
sade = lambda e: re.sub(r"(_kis|_bahar)$", "", str(e)[1:]) if str(e).startswith("@") else ""
kisi = lambda ad: ad in AILE or ad in HAYVAN


def en_cok(kucuk, buyuk):
    """Çizgi filmde küçükler biraz büyütülebilir, ama sınırı var: çizilen oran en çok gerçek oranın karekökü x 1,15 (kedi/çöp kamyonu 0,35)."""
    return max(.22, (kucuk / buyuk) ** .5 * 1.15)


def sahne(sc, yer, H):
    sh = sc.get("show") or {}
    if sh.get("type") != "story" or sc.get("mantik_gec") or sh.get("mantik_gec"): return
    A = sh.get("actors") or []; D = []
    for a in A:
        k = str(a.get("e"))[1:]; m = KAT.get(k) or {}; o = m.get("h", 1) / max(m.get("w", 1), m.get("h", 1))
        sag = a["face"] == "right" if a.get("face") else not a.get("flip")
        D.append(dict(ad=sade(a.get("e")), x=a.get("x", .5), size=a.get("size", 260), o=o, w=m.get("w", 1) / max(m.get("w", 1), m.get("h", 1)), vis=not a.get("hidden"), yon=1 if sag else -1, act=a.get("act", "idle"), otur=a.get("otur"), gizliydi=bool(a.get("hidden"))))
    gordu, geldi = set(), {}
    # aile boyları motorda kendiliğinden doğru orana gelir (engine/sprites.js boyla): en büyüğe göre hesapla
    F = [d for d in D if d["ad"] in AILE]
    if F:
        px = max(d["size"] * d["o"] / AILE[d["ad"]] for d in F)
        for d in F: d["size"], d["sabit"] = px * AILE[d["ad"]] / d["o"], True
    def boylar(lid):
        G = [d for d in D if d["vis"] and d["ad"] in CM and -.1 < d["x"] < 1.1]
        for i, a in enumerate(G):
            for b in G[i + 1:]:
                k, u = (a, b) if CM[a["ad"]] <= CM[b["ad"]] else (b, a); t = (k["ad"], u["ad"])
                if t in gordu or (k["ad"] in AILE and u["ad"] in AILE) or k["otur"] or u["otur"] or "araba_ici" in t: continue   # araba_ici ölçüleri sabit kalıptan gelir
                r, g = k["size"] * k["o"] / (u["size"] * u["o"]), CM[k["ad"]] / CM[u["ad"]]
                arac = k["ad"] in ARAC or u["ad"] in ARAC
                s = en_cok(CM[k["ad"]], CM[u["ad"]]) if arac else 1.10          # hayvanlar arasında yalnız sıra bozulmasın (masalda küçük kahraman büyütülebilir)
                if (arac and r > s) or (not arac and g < .7 and r > s):
                    gordu.add(t); H.append((lid, "BOY", f"{k['ad']} / {u['ad']} boy oranı {r:.2f}, en çok {s:.2f} olmalı (gerçekte {CM[k['ad']]} / {CM[u['ad']]} cm): {u['ad']} büyüsün ya da {k['ad']} küçülsün"))
    boylar(f"{yer}l0")
    for li, ln in enumerate(sc.get("lines", [])):
        ek = ln if isinstance(ln, dict) else ln[2] if len(ln) > 2 else {}; lid = f"{yer}l{li}"
        for i, d in sorted((ek.get("do") or {}).items(), key=lambda x: int(x[0])):
            i = int(i)
            if i >= len(D): continue
            o = D[i]; eski = o["x"]
            if d.get("act"): o["act"] = d["act"]
            elif "to" in d and o["act"] == "dig": o["act"] = "idle"
            if d.get("size") and not o.get("sabit"): o["size"] = d["size"]
            if "x" in d: o["x"] = eski = d["x"]
            if d.get("face"): o["yon"] = 1 if d["face"] == "right" else -1
            elif "flip" in d: o["yon"] = -1 if d["flip"] else 1
            elif "to" in d and abs(d["to"] - o["x"]) > .02: o["yon"] = 1 if d["to"] > o["x"] else -1
            # YOLCU: kapalı araç geldi, sonra içinden aile/hayvan çıktı -> gelirken içeride görünmüyordu
            if o["ad"] in KAPALI and "to" in d and 0 <= d["to"] <= 1: geldi[i] = (d["to"], lid)
            if d.get("enter") and kisi(o["ad"]) and o["gizliydi"]:
                for j, (x, ilk) in geldi.items():
                    if D[j]["vis"] and abs(eski - x) < .30:
                        H.append((ilk, "YOLCU", f"{D[j]['ad']} boş geliyor, sonra {lid}'de içinden {o['ad']} çıkıyor: gelişi içi görünen araçla çek (@araba_ici, oyuncularda otur=True, kemer=1; yol, varış ve duruş; otobüste sahneye durmuş otobüsle başla)")); geldi.pop(j); break
            if d.get("enter"): o["vis"], o["gizliydi"] = True, False
            if "to" in d: o["x"] = d["to"]
            if d.get("exit"): o["cik"] = True
        boylar(lid)
        if re.search(r"(araba|otobüs|taksi)\w* içinde", str(ek.get("gorsel_yok", ""))) and any(o["vis"] and o["ad"] in KAPALI for o in D):
            H.append((lid, "YOLCU", "\"arabanın içinde\" gerekçesi geçmez: içindeki kişi görünmeli (@araba_ici, otur=True)"))
        for o in D:   # YÖN: kazan araç kuma bakar ve ona yetişir
            if not o["vis"] or o["ad"] not in KAZAN or o["act"] not in ("dig", "lift"): continue
            T = [t for t in D if t["vis"] and t["ad"] in HEDEF]
            if not T: continue
            t = min(T, key=lambda t: abs(t["x"] - o["x"])); dx = t["x"] - o["x"]; ara = abs(dx) * 10 - (o["size"] * o["w"] + t["size"] * t["w"]) / 350
            if abs(dx) > .03 and (dx > 0) != (o["yon"] > 0): H.append((lid, "YÖN", f"{o['ad']} {t['ad']} yerine ters yöne kazıyor: face=\"{'right' if dx > 0 else 'left'}\""))
            elif ara > .35: H.append((lid, "UZAK", f"{o['ad']} {t['ad']}a yetişmiyor (arada {ara:.1f} birim boşluk): kepçeyi yaklaştır"))
        for o in D:
            if o.pop("cik", 0): o["vis"] = False


def denetle(bolumler):
    H = []
    for ci, ch in enumerate(bolumler):
        for si, sc in enumerate(ch["scenes"]): sahne(sc, f"c{ci}s{si}", H)
    return H

def yazdir(EP):
    H = denetle(EP["chapters"])
    for yer, tur, m in H: print(f"HATA {yer} [{tur}] {m}")
    print("Mantık denetimi: " + (f"{len(H)} hata" if H else "tamam (boy oranı, yolcu, çalışma yönü)"))
    return H

if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); E = os.path.join(ROOT, "episodes")
    if "--hepsi" in sys.argv:
        import arka_oyku
        for d in sorted(os.listdir(E)):
            if d < arka_oyku.BASLA or not os.path.exists(os.path.join(E, d, "episode.json")): continue
            H = denetle(arka_oyku.bolumler(d)[1]); print(d, "temiz" if not H else f"{len(H)} hata: " + ", ".join(sorted({t for _, t, _ in H})))
        sys.exit()
    k = 0
    for p in sys.argv[1:]: print(p); k += len(yazdir(json.load(open(os.path.join(p, "episode.json")))))
    sys.exit(1 if k else 0)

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
RENK = {"sarı": "sari", "mavi": "mavi", "kırmızı": "kirmizi", "yeşil": "yesil", "turuncu": "turuncu", "mor": "mor"}
KARISIM = {"yesil": {"sari", "mavi"}, "turuncu": {"sari", "kirmizi"}, "mor": {"kirmizi", "mavi"}}
# Eşya, aile ve araçla karşılaştırılır (yalnız "fazla büyük" hatası): gerçek boyun en çok 1,3 katı
ESYA = {**{f"boya_{r}": 50 for r in RENK.values()}, **{f"dokuk_{r}": 36 for r in RENK.values()}, "karton_kutu": 130, "tencere": 30, "davul": 45, "trompet": 25, "hediye": 40, "sandalye": 80, "masa": 75, "sandik": 60, "gitar": 95}
CM = {**AILE, **HAYVAN, **ARAC, **ESYA}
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
        D.append(dict(ad=sade(a.get("e")), x=a.get("x", .5), size=a.get("size", 260), o=o, w=m.get("w", 1) / max(m.get("w", 1), m.get("h", 1)), vis=not a.get("hidden"), yon=1 if sag else -1, act=a.get("act", "idle"), otur=a.get("otur"), tut=a.get("tut") is not None, gizliydi=bool(a.get("hidden"))))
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
                esya = k["ad"] in ESYA or u["ad"] in ESYA
                if esya and (k["ad"] not in ESYA or u["ad"] not in {**AILE, **ARAC} or k.get("tut")): continue
                arac = k["ad"] in ARAC or u["ad"] in ARAC
                s = en_cok(CM[k["ad"]], CM[u["ad"]]) if arac and not esya else min(1.05, max(.22, g * 1.3)) if esya else 1.10          # hayvanlar arasında yalnız sıra bozulmasın (masalda küçük kahraman büyütülebilir)
                if ((arac or esya) and r > s) or (not arac and not esya and g < .7 and r > s):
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


SAYIM = re.compile(r"(üç|tres)\W+(iki|dos)\W+(bir|uno)\W*$")


def yukseklik(bolumler, H):
    """ÇIKAN YUKARIDA KALIR (kullanıcı, 2027-01-02: "platformun tepesine çıkınca bir anda kendilerini aşağıda buluyorlar").
    Yürüyen merdivende herkes "yol" ile biner (s=0 alt, 1 üst); üst platforma çıkan, inişi gösterilmedikçe sonraki her sahnede yukarıda durur."""
    tepede = {}
    for ci, ch in enumerate(bolumler):
        for si, sc in enumerate(ch["scenes"]):
            sh = sc.get("show") or {}
            if sh.get("type") != "story" or sc.get("mantik_gec") or sh.get("mantik_gec"): continue
            A = sh.get("actors") or []; yer = f"c{ci}s{si}l0"
            merdiven = any(sade(a.get("e")) == "yuruyen_merdiven" and not a.get("hidden") for a in A)
            yol = {}
            for i, a in enumerate(A):
                ad = sade(a.get("e"))
                if ad not in AILE or a.get("hidden"): continue
                yol[i] = a.get("yol")
                if tepede.get(ad) and (yol[i] is None or yol[i] < .95 or not merdiven): H.append((yer, "YÜKSEKLİK", f"{ad} önceki sahnede üst platformdaydı, burada aşağıda: yol={tepede[ad]:.2f} ver ve merdiveni görünür bırak (ya da inişi göster)"))
                if merdiven and yol[i] is None: H.append((yer, "MERDİVEN", f"{ad} yürüyen merdiven sahnesinde \"yol\" olmadan duruyor: yan panelin içinde kalır"))
            for li, ln in enumerate(sc.get("lines", [])):
                ek = ln if isinstance(ln, dict) else ln[2] if len(ln) > 2 else {}
                for i, d in (ek.get("do") or {}).items():
                    i = int(i)
                    if i in yol and "yol" in d: yol[i] = d["yol"]
                    if merdiven and i in yol and ("to" in d or "yukari" in d): H.append((f"c{ci}s{si}l{li}", "MERDİVEN", "yürüyen merdiven sahnesinde to/yukari kullanılmaz: yol ile yürüt"))
            for i, v in yol.items():
                ad = sade(A[i].get("e"))
                if v is not None: tepede[ad] = v if v >= .95 else None


def sayim(bolumler, H):
    """3-2-1 CEVAPTAN ÖNCE (kullanıcı, 2027-01-02). Cevap soru kartında ya da hemen SONRAKİ sahnede olabilir: ikisinde de önceki replik geri sayımdır."""
    for ci, ch in enumerate(bolumler):
        onceki, kart = "", False
        for si, sc in enumerate(ch["scenes"]):
            sh = sc.get("show") or {}; secim = sh.get("type") == "choice" and sh.get("countdown", True) and not sc.get("mantik_gec")
            for li, ln in enumerate(sc.get("lines", [])):
                d = ln if isinstance(ln, dict) else {"text": ln[1], **(ln[2] if len(ln) > 2 else {})}
                m = re.sub(r"\[[^\]]*\]|\*", "", d["text"]).strip().lower()
                if d.get("answer") and (secim or (kart and li == 0)) and not SAYIM.match(onceki): H.append((f"c{ci}s{si}l{li}", "SAYIM", "cevaptan önceki replik \"Üç... iki... bir...\" değil (cevap sayım bitmeden verilir)"))
                onceki = m
            kart = secim


def denetle(bolumler):
    H = []
    yukseklik(bolumler, H); sayim(bolumler, H)
    for ci, ch in enumerate(bolumler):
        for si, sc in enumerate(ch["scenes"]): sahne(sc, f"c{ci}s{si}", H)
        renk(ch, ci, H)
    return H


def renk(ch, ci, H):
    """RENK KARIŞTIRMA: doğru karışım, doğru sıra, söylenen renk o anda ekranda (kullanıcı, 2026-12-24: anlatımla görüntü çelişmesin)."""
    gorulen = set()
    for si, sc in enumerate(ch["scenes"]):
        sh = sc.get("show") or {}; A = [sade(a.get("e")) for a in sh.get("actors") or []]
        P = {i: a.split("_") for i, a in enumerate(A) if a.startswith(("boya_", "dokuk_", "golet_"))}
        if sh.get("type") != "story" or sc.get("mantik_gec") or not P: continue
        if not any(t in ("boya", "dokuk") for t, _ in P.values()): continue   # yalnız gölet: su/dere olarak duruyor, boya deneyi değil
        gor = {i for i, a in enumerate(sh["actors"]) if not a.get("hidden")}
        for li, ln in enumerate(sc.get("lines", [])):
            ek = ln if isinstance(ln, dict) else ln[2] if len(ln) > 2 else {}; lid = f"c{ci}s{si}l{li}"; cik = set()
            for i, d in (ek.get("do") or {}).items():
                if d.get("enter"): gor.add(int(i))
                if d.get("exit"): cik.add(int(i))
            V = [P[i] for i in gor if i in P]; gorulen |= {r for t, r in V if t != "golet"}
            for t, r in V:
                if t == "golet" and r in KARISIM and not KARISIM[r] <= gorulen: H.append((lid, "RENK", f"{r} boya görünüyor ama {' + '.join(sorted(KARISIM[r]))} daha gösterilmedi"))
            m = re.sub(r"\[[^\]]*\]|\*", "", ln["text"] if isinstance(ln, dict) else ln[1]).replace("I", "ı").replace("İ", "i").lower()
            if "?" not in m and not ek.get("gorsel_yok"):
                S = {k for a, k in RENK.items() if re.search(rf"(?<!\w){a}", m) and not (k == "mor" and re.search(r"(?<!\w)mor(al|uk)", m))}; sah = {r for _, r in V}
                for k in S - sah: H.append((lid, "RENK", f"'{k}' söyleniyor ama o renk boya ekranda değil; başka bir şeyin rengiyse gorsel_yok=\"sebep\""))
                ana, son = S & {"sari", "mavi", "kirmizi"}, S & set(KARISIM)
                if len(ana) == 2 and len(son) == 1 and KARISIM[next(iter(son))] != ana: H.append((lid, "RENK", f"yanlış karışım: {' + '.join(sorted(ana))} = {next(iter(son))} olmaz"))
                if re.search(r"devril|dökül|döktü|aktı", m) and not any(t in ("dokuk", "golet") for t, _ in V): H.append((lid, "EŞZAMAN", "boya döküldü deniyor ama ekranda dökülen boya yok (@dokuk_<renk>)"))
            gor -= cik


EYLEM = [(r"(?<!\w)koş(tu|uyor|muş|arak|maya)", "run", {"run"}), (r"(?<!\w)uyu(du|yor|muş)", "sleep", {"sleep"}), (r"(?<!\w)yürü(dü|yor|müş)", "walk", {"walk", "run"}),
         (r"(?<!\w)zıpla(dı|yor|mış)|(?<!\w)zıplıyor", "happy", {"happy", "cheer", "joy"}), (r"(?<!\w)(ağla(dı|mış)|ağlıyor|üzül(dü|müş|üyor))", "sad", {"sad"})]

def eszaman(bolumler):
    """UYARI (durdurmaz): cümledeki hareketi o anda yapan kimse yok. Denetçi karede bakar."""
    U = []
    for ci, ch in enumerate(bolumler):
        for si, sc in enumerate(ch["scenes"]):
            sh = sc.get("show") or {}
            if sh.get("type") != "story": continue
            act = {i: a.get("act", "idle") for i, a in enumerate(sh.get("actors") or [])}
            for li, ln in enumerate(sc.get("lines", [])):
                ek = ln if isinstance(ln, dict) else ln[2] if len(ln) > 2 else {}; m = (ln["text"] if isinstance(ln, dict) else ln[1]).lower(); hop = False
                for i, d in (ek.get("do") or {}).items():
                    if d.get("act"): act[int(i)] = d["act"]
                    hop |= bool(d.get("hop"))
                if "?" in m: continue
                for des, ad, kabul in EYLEM:
                    if re.search(des, m) and not kabul & set(act.values()) and not (ad == "happy" and hop): U.append((f"c{ci}s{si}l{li}", f"cümlede hareket var, sahnede act=\"{ad}\" yok | {m[:70]}"))
    return U

def yazdir(EP):
    H = denetle(EP["chapters"])
    for yer, tur, m in H: print(f"HATA {yer} [{tur}] {m}")
    for yer, m in eszaman(EP["chapters"]): print(f"UYARI {yer} [EŞZAMAN] {m}")
    print("Mantık denetimi: " + (f"{len(H)} hata" if H else "tamam (boy oranı, yolcu, çalışma yönü, renk)"))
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

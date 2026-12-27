"""Hafta sonu derlemeleri (yeni seslendirme yok, 0 kredi):
  - Cumartesi: o haftanın iki MASALI (SALI + ÇARŞAMBA) + arşivden İKİ masal, 15-20 dakika (kullanıcı, 2026-12-23: masal stratejisi)
  - Pazar:     o haftanın PAZARTESİ-CUMA 5 bölümünün tamamı (kullanıcı, 2026-12-05)
Bölümler baştan sona birleştirilir; yalnızca aradaki "Bugün Neler Öğrendik" vedaları (sonuncusu hariç) ve
tekrar eden şarkılar çıkarılır.

Kullanım: python3 tools/make_compilation.py 2026-12-05            (hafta sonu modu, tarihe göre günler otomatik)
          python3 tools/make_compilation.py 2027-01-27 --seri gezegenler   (config/seriler.json serisinin tamamı, yeni ses gerekmez)
          python3 tools/make_compilation.py 2026-12-03 --hedef 8 --gun 14   (acil mod: son N günden hedef dakikalık tekrar)
Çıktı:    episodes/<tarih>/episode.json + audio/ (kaynak bölümlerden kopyalanan sesler)
"""
import datetime as dt, json, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, "episodes")
GAP, CARD = 0.38, 2.8
SKIP = ("Bugün Neler Öğrendik", "Hep Birlikte", "Günaydın")  # özet, tekrar ve giriş bölümleri derlemeye alınmaz


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))


def chapter_seconds(ep_dir, ch):
    t = CARD
    for sc in ch["scenes"]:
        if sc.get("audio"):
            t += dur(os.path.join(ep_dir, "audio", sc["audio"])) + 0.4
            continue
        for l in sc["lines"]:
            t += max(0.3, dur(os.path.join(ep_dir, "audio", l["id"] + ".mp3")) - 0.35) + GAP + float(l.get("pause", 0))
        t += 0.5
    return t


def top3_by_views(week):
    """Pzt-Cum bölümlerini uzun videonun izlenmesine göre sıralar, ilk 3'ü tarih sırasıyla döndürür.
    Kaynak: YouTube API (yerel kimlik varsa) → config/video_stats.json → yoksa Pzt+Sal+Çar."""
    ids = {}
    for d in week:
        p = os.path.join(EP, d, "published.json")
        if os.path.exists(p) and json.load(open(p)).get("long"):
            ids[d] = json.load(open(p))["long"]
    views, kaynak = {}, None
    try:
        sys.path.insert(0, os.path.dirname(__file__))
        import youtube_api as Y
        tok = Y.access_token()
        _, r = Y._req("GET", Y.API + "/videos?part=statistics&id=" + ",".join(ids.values()), tok)
        views = {it["id"]: int(it["statistics"].get("viewCount", 0)) for it in r.get("items", [])}
        kaynak = "YouTube API"
    except Exception:
        sp = os.path.join(os.path.dirname(EP), "config", "video_stats.json")
        if os.path.exists(sp):
            st = json.load(open(sp))
            views = {v: x["views"] for v, x in st.get("videos", {}).items()}
            kaynak = "video_stats.json (" + st.get("updated", "?") + ")"
    ranked = [d for d in ids if ids[d] in views]
    if len(ranked) < 3:
        print("UYARI: izlenme verisi yok/eksik, Cumartesi için Pzt+Sal+Çar kullanılıyor")
        return week[:3]
    ranked.sort(key=lambda d: -views[ids[d]])
    print(f"Haftanın izlenmeleri ({kaynak}): " + ", ".join(f"{d}={views[ids[d]]}" for d in ranked))
    return sorted(ranked[:3])


_ap = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config", "ara_eski.json")
ARA_ESKI = json.load(open(_ap)) if os.path.exists(_ap) else {}


def main():
    date = sys.argv[1]
    target = float(sys.argv[sys.argv.index("--hedef") + 1]) * 60 if "--hedef" in sys.argv else 20 * 60
    day = dt.date.fromisoformat(date)
    days = int(sys.argv[sys.argv.index("--gun") + 1]) if "--gun" in sys.argv else 7
    src = []
    for d in sorted(os.listdir(EP)):
        try:
            dd = dt.date.fromisoformat(d)
        except ValueError:
            continue
        p = os.path.join(EP, d, "episode.json")
        if day - dt.timedelta(days=days) <= dd < day and os.path.exists(p):
            e = json.load(open(p))
            if e.get("type") != "compilation":
                src.append((d, e))
    if day.weekday() == 5 and "--hedef" not in sys.argv and "--seri" not in sys.argv:
        sys.exit("Cumartesi artık yeni bölüm günüdür (kullanıcı, 2026-12-23); derleme yalnızca pazar.")
    seri = sys.argv[sys.argv.index("--seri") + 1] if "--seri" in sys.argv else None
    weekend = bool(seri) or ("--hedef" not in sys.argv and day.weekday() == 6)
    if seri:   # serinin bütün bölümleri sırayla tek videoda: --seri gezegenler (kullanıcı, 2026-12-23)
        src = []
        for d in json.load(open(os.path.join(ROOT, "config", "seriler.json")))[seri]:
            if not os.path.exists(os.path.join(EP, d, "published.json")):
                sys.exit(f"{d} henüz yayınlanmadı: seri bitmeden birleştirilmez")
            src.append((d, json.load(open(os.path.join(EP, d, "episode.json")))))
    elif weekend:
        # PAZAR = pazartesi + salı + perşembe 13:00 (günün ikinci videosu) + cumartesi (kullanıcı, 2026-12-23). Çarşamba, masal ve cuma girmez.
        gun = lambda o: (day - dt.timedelta(days=o)).isoformat()
        per2 = gun(3) + "-2"
        want = [gun(6), gun(5), per2 if os.path.exists(os.path.join(EP, per2, "episode.json")) else gun(3), gun(1)]
        src = []
        haric = set(sys.argv[sys.argv.index("--haric") + 1].split(",")) if "--haric" in sys.argv else set()   # denetçide kalmış bölüm: --haric 2026-12-21
        for d in want:
            if d in haric:
                print(f"UYARI: {d} --haric ile derlemeye alınmadı"); continue
            p = os.path.join(EP, d, "episode.json")
            if os.path.exists(p):
                src.append((d, json.load(open(p))))
            else:
                print(f"UYARI: {d} bölümü yok, derlemeye alınmadı")
    if not src:
        sys.exit("Derlenecek bölüm yok")
    picked, total = [], 13.0
    if weekend:
        import hashlib
        seen_songs = set()
        for k, (d, e) in enumerate(src):
            for ci, ch in enumerate(e["chapters"]):
                if ch["title"].startswith("Bugün Neler Öğrendik") and k < len(src) - 1:
                    continue  # aradaki vedalar çıkar, en sondaki kalır
                if any(sc.get("audio") for sc in ch["scenes"]) and not e.get("sarki_gunu"):
                    continue  # bölüm içi eski şarkılar alınmaz (kullanıcı, 2026-12-07); CUMA ŞARKISI pazar derlemesine girer
                    # (kullanıcı, 2026-12-10: "pazar = hafta boyunca yayınlanan TÜM videoların uzun derlemesi")
                sec = chapter_seconds(os.path.join(EP, d), ch)
                picked.append((d, e, ci, ch, sec)); total += sec
    # Acil mod: her bölümden sırayla birer kısım al (çeşitlilik), hedef süreye ulaşınca dur
    pools = [[(d, e, ci, ch) for ci, ch in enumerate(e["chapters"]) if not ch["title"].startswith(SKIP)] for d, e in reversed(src)]
    used_songs = set()
    while not weekend and any(pools) and total < target - 30:
        for pool in pools:
            if not pool or total >= target - 30:
                continue
            d, e, ci, ch = pool.pop(0)
            if any(sc.get("audio") for sc in ch["scenes"]):
                continue  # şarkı bölümleri alınmaz
            songs = set()
            sec = chapter_seconds(os.path.join(EP, d), ch)
            if total + sec > target + 60:
                continue
            used_songs.add((d, tuple(songs)))
            picked.append((d, e, ci, ch, sec))
            total += sec
    # Hikâye akışı bozulmasın diye kaynak bölüm ve bölüm sırasına göre diz
    sira = {d: i for i, (d, _) in enumerate(src)}   # cumartesi: haftanın yeni masalları başta, arşiv sonda
    picked.sort(key=lambda x: (sira[x[0]], x[2]))
    out_dir = os.path.join(EP, date)
    os.makedirs(os.path.join(out_dir, "audio"), exist_ok=True)
    chapters = []
    for d, e, ci, ch, sec in picked:
        ch = json.loads(json.dumps(ch))
        ch["gun"] = d   # fon müziği kaynak günün konseptine göre seçilir (tools/build.py fon_plani)
        if not ch.get("ara"):  # eski bölümler: açıklama için arama cümlesi config/ara_eski.json'da (kullanıcı, 2026-12-19)
            ch["ara"] = ARA_ESKI.get(d, {}).get(ch["title"])
        if weekend and ci == 0 and d != src[0][0]:   # ikinci ve sonraki masallarda yeniden "Merhaba, bugün masal zamanı" denmez
            ls = ch["scenes"][0].get("lines", [])
            if len(ls) > 1 and ls[0]["text"].startswith("Merhaba") and not any(x in ls[0]["text"] for x in ("dinleyece", "tanıyaca")):
                ilk = ls.pop(0)
                for k, v in (ilk.get("do") or {}).items():
                    ls[0].setdefault("do", {}).setdefault(k, v)
        for sc in ch["scenes"]:
            if sc.get("audio"):
                new = f"{d}_{sc['audio']}"
                shutil.copy(os.path.join(EP, d, "audio", sc["audio"]), os.path.join(out_dir, "audio", new))
                wsrc = os.path.join(EP, d, "audio", os.path.splitext(sc["audio"])[0] + ".words.json")
                if os.path.exists(wsrc):  # şarkı kelime zamanları (ağız hareketi ve karaoke)
                    shutil.copy(wsrc, os.path.join(out_dir, "audio", os.path.splitext(new)[0] + ".words.json"))
                sc["audio"] = new
            for l in sc.get("lines", []):
                new = f"{d.replace('-', '')}_{l['id']}"
                shutil.copy(os.path.join(EP, d, "audio", l["id"] + ".mp3"), os.path.join(out_dir, "audio", new + ".mp3"))
                l["id"] = new
        chapters.append(ch)
    topics = []
    for d, e in src:
        t = e["title"].split("|")[0].strip()
        if t not in topics:
            topics.append(t)
    emojis = [c.get("emoji") for c in chapters if c.get("emoji")]
    dk = round(total / 60)
    heroes = [(e.get("thumbnail") or {}).get("hero") or ((e.get("thumbnail") or {}).get("emoji") or ["⭐"])[0] for _, e in src]
    days_tr = seri or "Pazartesi, salı, perşembe 13:00, cumartesi"
    if weekend:
        import re
        def short_name(t):
            cands = []
            e = re.search(r"[^\w\s'’?!:,.-]", t)                # ilk emojiden önceki kısım
            if e and e.start() > 3:
                cands.append(t[:e.start()])
            clean = re.sub(r"[^\w\s'’?!:,.-]", "", t)
            m = re.match(r"^(.*?[?!])", clean)                   # ilk soru/ünlem işaretine kadar
            cands.append(m.group(1) if m else clean.split(":")[0])
            best = min(cands, key=len)
            return re.sub(r"\s+", " ", best).strip(" ,:-")
        short = [short_name(t) for t in topics]
        # KURAL (kullanıcı, 2026-12-05): başlıkta, kapakta ve açıklamada "derleme" yazılmaz; yalnızca içerik yazılır.
        # Başlık en çok 62 karakter (kullanıcı, 2026-12-24): aranan adlar, sığdığı kadar
        tail, joined = " | Pitişler", ""
        for t in sorted(short, key=len):
            y = f"{joined}, {t}" if joined else t
            if len(y + tail) <= 62: joined = y
        def th_line(t):
            words = t.split()
            if len(t) <= 16:
                return t
            w = words[0].rstrip(",:!?")
            w = w[:-1] if w.endswith(("LERİ", "LARI")) else w
            return w[:16] + "!"   # uzun adı yarıda kesme: ilk kelime + ünlem ("HAYVANLAR!", "RENKLER!")
        order = short[::-1] if day.weekday() == 6 else short   # pazar: en yeni konular kapakta
        # Kapak: en yeni bölümün kapağı ve arama yazısı (en çok 3 kelime)
        th_lines = [th_line(t.replace("ı", "I").replace("i", "İ").upper()) for t in order[:2]]
        first_src = src[0][1]
        ep = {
            "type": "compilation", "date": date, "sources": [d for d, _ in src],
            "title": joined + tail,
            "intro_title": short[0],
            "thumbnail": {"title": "|".join(th_lines), "hero": (heroes[::-1] if day.weekday() == 6 else heroes)[0], "props": (heroes[::-1] if day.weekday() == 6 else heroes)[1:3], "mood": ["wow", "happy"],
                          "bg": (first_src.get("thumbnail") or {}).get("bg") or next((sc.get("bg") for c in first_src["chapters"] for sc in c["scenes"] if sc.get("bg")), "sunburst"),
                          "badge": "{DK} DAKİKA", "outfit": "none"},
            "description": {
                "greeting_emoji": "".join(dict.fromkeys(h for h in heroes if not h.startswith("@")))[:6] or "🌟",
                "hook": ", ".join(t.split(":")[0].rstrip("!?") for t in short) + ": " + "{DK} dakika boyunca Ada ve Uras'la birlikte öğreniyoruz!",
                "intro": "Ada, Uras, Anne ve Baba ile " + ", ".join(t.split(":")[0].rstrip("!?") for t in short) + " konularını öğreniyor ve bilmeceleri çözüyoruz.",
                "bullets": [f"🎬 {t}" for t in topics],
                "question": "❓ Her bölümün içinde minik sorular var, çocuğunuzla birlikte cevaplayın!",
                "parent_note": "Video 2-5 yaş için hazırlandı. Aynı konuları tekrar izlemek öğrenmeyi güçlendirir. Soru anlarında videoyu durdurup cevabı çocuğunuza söyletin. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor.",
            },
            "hashtags": ["çocukvideoları", "pitişler", "okulöncesi", "eğiticivideo", "çizgifilm", "eğiticiçizgifilm"],
            "tags": ["eğitici çizgi film", "çocuk videoları {DK} dakika", "okul öncesi eğitim", "pitişler", "ada ve uras"] + [t.lower() for t in short][:6],
            "chapters": chapters,
        }
        ts = src[-1][1].get("thumbnail") or {}   # pazar kapağı: en yeni bölümün sahnesi ve arama yazısı (yeni kapak kuralları, 2026-12-24)
        if not seri and day.weekday() == 6 and (ts.get("scene") or ts.get("kare")):
            ep["thumbnail"] = {**ts, "badge": "{DK} DAKİKA"}
            print("KAPAK DEĞİŞMELİ: bu yalnız taslak, son bölümün kapağıyla aynı. Başka sahne ve başka yazı kur, yoksa denetçi onayı durur (kullanıcı, 2026-12-27).")
            if ts.get("kare"): ep["thumbnail"]["kare"] = {**ts["kare"], "replik": f"{src[-1][0].replace('-', '')}_{ts['kare']['replik']}"}
        if seri:
            ep.update(json.load(open(os.path.join(ROOT, "config", "seriler.json")))["_video"][seri])
        elif all(e.get("masal") for _, e in src):   # yalnız masallardan oluşan video: aranan masal adları + "Çizgi Film Masal", kapakta tek olay anı
            adlar = [re.sub(r"\s+Masalı$", "", s) for s in short]
            kuy = " | Çizgi Film Masal"
            while len(", ".join(adlar) + kuy.replace("{DK}", "20")) > 62 and len(adlar) > 2:
                adlar.pop()
            t0 = first_src.get("thumbnail") or {}
            ep.update(masal_gunu=True, title=", ".join(adlar) + kuy,
                      thumbnail={**t0, "style": "masal", "badge": "{DK} DAKİKA • " + f"{len(src)} MASAL"} if t0.get("scene") else ep["thumbnail"],
                      hashtags=["çocukmasalları", "masaldinle", "çizgifilmmasal", "uykuöncesimasallar", "pitişler"],
                      tags=["çizgi film masal", "çocuk masalları", "masal dinle", "uyku öncesi masallar", "türkçe masallar", "hayvan masalları", "pitişler"] + [s.lower() for s in short])
            ep["description"].update(hook=", ".join(adlar) + ": {DK} dakika çizgi film masal!",
                                     intro=f"Anne'nin sesinden {len(src)} masal: " + ", ".join(short) + ". Uyku öncesi ya da dinlenme saatinde birlikte izleyin.",
                                     question="❓ En çok hangi masalı sevdiniz? Çocuğunuzla birlikte anlatın!")
        # Shorts: her videodan bir soru, "Bil Bakalım" (yeni ses gerekmez; kullanıcı, 2026-12-23: her video için Shorts)
        soru, gorulen = [], set()
        for ci, ch in enumerate(chapters):
            if ch["gun"] in gorulen: continue
            for si, sc in enumerate(ch["scenes"]):
                if (sc.get("show") or {}).get("type") == "choice" and any(l.get("answer") for l in sc.get("lines", [])) and not any("dört soru" in l["text"].lower() or "üç soru" in l["text"].lower() for l in sc["lines"]):
                    soru.append([ci, si]); gorulen.add(ch["gun"]); break
        if soru:
            soru = soru[:4]
            ep["short"] = {"sahneler": soru, "hook": f"BİL BAKALIM|{len(soru)} SORU!", "cover": {"who": "ada", "word": "BİL BAKALIM!", "color": "#F7941D"},
                           "title": f"Bil Bakalım! {len(soru)} Soru 🧠 Çocuklar İçin Bilmece | Pitişler #shorts",
                           "description": {"greeting_emoji": "🧠⭐", "hook": f"Çocuklar için {len(soru)} eğlenceli soru!", "intro": "Bu haftanın videolarından sorular. Cevaplar videoda!",
                                           "bullets": [f"🎬 {t}" for t in short], "question": "❓ Kaç soruyu bildin?", "parent_note": "Video 2-5 yaş için hazırlandı. Cevabı önce çocuğunuza söyletin."},
                           "hashtags": ["shorts", "çocuklariçinbilmece", "çocukvideoları", "pitişler"]}
        json.dump(ep, open(os.path.join(out_dir, "episode.json"), "w"), ensure_ascii=False, indent=1)
        print(f"Hafta sonu derlemesi ({days_tr}): {len(chapters)} bölüm, tahmini {total / 60:.1f} dk, kaynaklar: {', '.join(d for d, _ in src)}")
        print("Başlık:", ep["title"], f"({len(ep['title'])} karakter)")
        for d, e, ci, ch, sec in picked:
            print(f"  {d} · {ch['title']} ({sec / 60:.1f} dk)")
        return
    head, tail = "Tekrar Bölümü 🌟 ", f" | {dk} Dakika Eğitici Çizgi Film | Pitişler"
    names, first_titles = list(dict.fromkeys(c["title"].replace("Şarkı: ", "") for c in chapters)), ""
    for n in names:
        cand = (first_titles + " • " + n) if first_titles else n
        if len(head + cand + tail) > 100:
            break
        first_titles = cand
    ep = {
        "type": "compilation",
        "date": date,
        "title": head + first_titles + tail,
        "intro_title": topics[0] if topics else "Pitişler",
        "thumbnail": {"title": "|".join(t.split(":")[0].replace("ı", "I").replace("i", "İ").upper()[:16] for t in topics[:2]),
                      "badge": "{DK} DAKİKA • " + f"{len(chapters)} BÖLÜM", "emoji": list(dict.fromkeys(emojis))[:4]},
        "description": {
            "greeting_emoji": "🌟📺",
            "intro": "Bu hafta Ada, Uras, Anne ve Baba ile neler öğrendik? Haftanın en sevilen bölümleri tek videoda!",
            "bullets": [f"🎬 {t}" for t in topics],
            "question": "❓ Her bölümün içinde minik sorular var, çocuğunuzla birlikte cevaplayın!",
            "parent_note": "Video 2-5 yaş için hazırlandı. Haftanın bölümlerini bir arada izlemek tekrar yoluyla öğrenmeyi güçlendirir. Soru anlarında videoyu durdurup cevabı çocuğunuza söyletin.",
        },
        "hashtags": ["çocukvideoları", "pitişler", "okulöncesi", "eğiticivideo", "çizgifilm", "eğiticiçizgifilm"],
        "tags": ["çocuk videoları 20 dakika", "eğitici çizgi film", "okul öncesi eğitim", "ada ve uras"]
                + [t.lower() for t in topics][:6],
        "chapters": chapters,
        "sources": [d for d, _ in src],
    }
    json.dump(ep, open(os.path.join(out_dir, "episode.json"), "w"), ensure_ascii=False, indent=1)
    print(f"Derleme: {len(chapters)} bölüm, tahmini {total / 60:.1f} dk, kaynaklar: {', '.join(d for d, _ in src)}")
    for d, e, ci, ch, sec in picked:
        print(f"  {d} · {ch['title']} ({sec / 60:.1f} dk)")


if __name__ == "__main__":
    main()
    # Eski bölümdeki mantık hatası yeni videoya taşınmaz (kullanıcı, 2026-12-24)
    import mantik_denetim
    _p = next(x for x in sys.argv[1:] if x[:2] == "20")
    if mantik_denetim.yazdir(json.load(open(os.path.join(EP, _p, "episode.json")))):
        print("DÜZELT: yalnız YENİ videonun episode.json'ında sahneyi düzelt (boy, yön, araçta görünen yolcu; ses aynı kalır, 0 kredi), kaynak bölümlere dokunma. Düzelmeden denetçi onayı yazılmaz.")

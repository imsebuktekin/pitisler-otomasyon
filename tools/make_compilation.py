"""Hafta sonu derlemeleri (yeni seslendirme yok, 0 kredi):
  - Cumartesi: o haftanın iki MASALI (SALI + ÇARŞAMBA) + arşivden İKİ masal, 15-20 dakika (kullanıcı, 2026-12-23: masal stratejisi)
  - Pazar:     o haftanın PAZARTESİ-CUMA 5 bölümünün tamamı (kullanıcı, 2026-12-05)
Bölümler baştan sona birleştirilir; yalnızca aradaki "Bugün Neler Öğrendik" vedaları (sonuncusu hariç) ve
tekrar eden şarkılar çıkarılır.

Kullanım: python3 tools/make_compilation.py 2026-12-05            (hafta sonu modu, tarihe göre günler otomatik)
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


def arsiv_masallari(day, haric, adet=2):
    """Cumartesi videosuna arşivden masal seçer (kullanıcı, 2026-12-23): en uzun süredir cumartesiye girmemiş olanlar önce, eşitlikte çok izlenen önce.
    Son 14 gün içinde cumartesiye girmiş masal tekrar kullanılmaz; yeterli masal yoksa olanla yetinilir."""
    sp = os.path.join(ROOT, "config", "video_stats.json")
    izl = {x["date"]: x["views"] for x in json.load(open(sp)).get("videos", {}).values() if x.get("kind") == "long"} if os.path.exists(sp) else {}
    son = {}
    for d in sorted(os.listdir(EP)):   # masal -> en son girdiği cumartesi
        p = os.path.join(EP, d, "episode.json")
        if d < day.isoformat() and os.path.exists(p) and dt.date.fromisoformat(d).weekday() == 5:
            for s in json.load(open(p)).get("sources", []):
                son[s] = d
    sinir = (day - dt.timedelta(days=14)).isoformat()
    aday = []
    for d in sorted(os.listdir(EP)):
        p = os.path.join(EP, d, "episode.json")
        if d in haric or d >= day.isoformat() or not os.path.exists(p) or not os.path.exists(os.path.join(EP, d, "published.json")):
            continue
        e = json.load(open(p))
        if e.get("masal") and e.get("type") != "compilation" and son.get(d, "") <= sinir:
            aday.append((son.get(d, ""), -izl.get(d, 0), d, e))
    aday.sort(key=lambda x: x[:3])
    return [(d, e) for _, _, d, e in aday[:adet]]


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
    weekend = "--hedef" not in sys.argv and day.weekday() in (5, 6)
    if weekend:
        week = [(day - dt.timedelta(days=o)).isoformat() for o in ((5, 4, 3, 2, 1) if day.weekday() == 5 else (6, 5, 4, 3, 2))]
        # Paz: haftanın 5 günü (Pzt-Cum) | Cmt: haftanın iki masalı, Salı + Çarşamba (kullanıcı, 2026-12-18; cuma artık yaratıcılık günü)
        want = [week[1], week[2]] if day.weekday() == 5 else week
        src = []
        for d in want:
            p = os.path.join(EP, d, "episode.json")
            if os.path.exists(p):
                src.append((d, json.load(open(p))))
            else:
                print(f"UYARI: {d} bölümü yok, derlemeye alınmadı")
        if day.weekday() == 5:
            src += arsiv_masallari(day, {d for d, _ in src}, 4 - len(src))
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
        if weekend and day.weekday() == 5 and ci == 0 and d != src[0][0]:   # ikinci ve sonraki masallarda yeniden "Merhaba, bugün masal zamanı" denmez
            ls = ch["scenes"][0].get("lines", [])
            if len(ls) > 1 and ls[0]["text"].startswith("Merhaba") and "dinleyece" not in ls[0]["text"]:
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
    days_tr = "Haftanın iki masalı + arşiv" if day.weekday() == 5 else "Pazartesiden cumaya"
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
        tail = " | {DK} Dakika Eğitici Çizgi Film | Pitişler"
        joined = " • ".join(short)
        if len(joined + tail.replace("{DK}", "20")) > 100:
            # Hepsi sığmıyorsa her konunun ilk kelimesi (ör. pazar: "Kar, Hayvanlar, Taşıtlar, Renkler ve Trenler"); hiçbir konu düşmesin
            def kw(t):
                w = re.sub(r"[^\w]", "", t.split()[0])
                return w[:-1] if w.endswith(("leri", "ları")) else w
            ks = list(dict.fromkeys(kw(t) for t in short))
            joined = (", ".join(ks[:-1]) + " ve " + ks[-1]) if len(ks) > 1 else ks[0]
        def th_line(t):
            words = t.split()
            if len(t) <= 16:
                return t
            w = words[0].rstrip(",:!?")
            w = w[:-1] if w.endswith(("LERİ", "LARI")) else w
            return w[:16] + "!"   # uzun adı yarıda kesme: ilk kelime + ünlem ("HAYVANLAR!", "RENKLER!")
        order = short[::-1] if day.weekday() == 6 else short   # pazar: en yeni konular kapakta
        th_lines = [th_line(t.replace("ı", "I").replace("i", "İ").upper()) for t in order[:2]]
        first_src = src[0][1]
        ep = {
            "type": "compilation", "date": date, "sources": [d for d, _ in src],
            "title": joined + tail,
            "intro_title": short[0],
            "thumbnail": {"title": "|".join(th_lines), "hero": (heroes[::-1] if day.weekday() == 6 else heroes)[0], "props": (heroes[::-1] if day.weekday() == 6 else heroes)[1:3], "mood": ["wow", "happy"],
                          "bg": (first_src.get("thumbnail") or {}).get("bg") or next((sc.get("bg") for c in first_src["chapters"] for sc in c["scenes"] if sc.get("bg")), "sunburst"),
                          "badge": "{DK} DAKİKA • " + f"{len(src)} KONU", "outfit": "none"},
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
        if day.weekday() == 5:   # cumartesi masal videosu: aranan masal adları + "Çizgi Film Masal", kapakta tek olay anı
            adlar = [re.sub(r"\s+Masalı$", "", s) for s in short]
            kuy = " | {DK} Dakika Çizgi Film Masal | Pitişler"
            while len(", ".join(adlar) + kuy) > 98 and len(adlar) > 2:
                adlar.pop()
            t0 = first_src.get("thumbnail") or {}
            ep.update(masal_gunu=True, title=", ".join(adlar) + kuy,
                      thumbnail={**t0, "style": "masal", "badge": "{DK} DAKİKA • " + f"{len(src)} MASAL"} if t0.get("scene") else ep["thumbnail"],
                      hashtags=["çocukmasalları", "masaldinle", "çizgifilmmasal", "uykuöncesimasallar", "pitişler"],
                      tags=["çizgi film masal", "çocuk masalları", "masal dinle", "uyku öncesi masallar", "türkçe masallar", "hayvan masalları", "pitişler"] + [s.lower() for s in short])
            ep["description"].update(hook=", ".join(adlar) + ": {DK} dakika çizgi film masal!",
                                     intro=f"Anne'nin sesinden {len(src)} masal: " + ", ".join(short) + ". Uyku öncesi ya da dinlenme saatinde birlikte izleyin.",
                                     question="❓ En çok hangi masalı sevdiniz? Çocuğunuzla birlikte anlatın!")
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

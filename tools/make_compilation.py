"""Cumartesi: haftanın derlemesi (~20 dk). Yeni seslendirme yok; haftanın bölümlerinden kısımlar alınır.

Kullanım: python3 tools/make_compilation.py 2026-12-05 [--hedef 20] [--gun 7]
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
    if not src:
        sys.exit("Bu hafta derlenecek bölüm yok")
    # Her bölümden sırayla birer kısım al (çeşitlilik), hedef süreye ulaşınca dur
    pools = [[(d, e, ci, ch) for ci, ch in enumerate(e["chapters"]) if not ch["title"].startswith(SKIP)] for d, e in reversed(src)]
    picked, total, used_songs = [], 8.0 + 5.0, set()
    while any(pools) and total < target - 30:
        for pool in pools:
            if not pool or total >= target - 30:
                continue
            d, e, ci, ch = pool.pop(0)
            songs = {sc.get("audio") for sc in ch["scenes"] if sc.get("audio")}
            if songs and (d, tuple(songs)) in used_songs:
                continue
            sec = chapter_seconds(os.path.join(EP, d), ch)
            if total + sec > target + 60:
                continue
            used_songs.add((d, tuple(songs)))
            picked.append((d, e, ci, ch, sec))
            total += sec
    # Hikâye akışı bozulmasın diye kaynak bölüm ve bölüm sırasına göre diz
    picked.sort(key=lambda x: (x[0], x[2]))
    out_dir = os.path.join(EP, date)
    os.makedirs(os.path.join(out_dir, "audio"), exist_ok=True)
    chapters = []
    for d, e, ci, ch, sec in picked:
        ch = json.loads(json.dumps(ch))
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
    head, tail = "Haftanın Derlemesi 🌟 ", " | 20 Dakika Eğitici Çizgi Film | Pitişler"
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
        "intro_title": "Haftanın Derlemesi",
        "thumbnail": {"line1": "HAFTANIN", "line2": "DERLEMESİ", "pill": "Bu Haftanın En Güzelleri!",
                      "badge": "{DK} DAKİKA • " + f"{len(chapters)} BÖLÜM", "emoji": list(dict.fromkeys(emojis))[:4]},
        "description": {
            "greeting_emoji": "🌟📺",
            "intro": "Bu hafta Ada, Uras, Anne ve Baba ile neler öğrendik? Haftanın en sevilen bölümleri ve şarkıları tek videoda!",
            "bullets": [f"🎬 {t}" for t in topics],
            "question": "❓ Her bölümün içinde minik sorular var, çocuğunuzla birlikte cevaplayın!",
            "parent_note": "Video 2-5 yaş için hazırlandı. Haftanın bölümlerini bir arada izlemek tekrar yoluyla öğrenmeyi güçlendirir. Soru anlarında videoyu durdurup cevabı çocuğunuza söyletin.",
        },
        "hashtags": ["haftanınderlemesi", "çocukvideoları", "pitişler", "okulöncesi", "eğiticivideo", "çizgifilm", "çocukşarkıları"],
        "tags": ["pitişler derleme", "çocuk videoları 20 dakika", "eğitici çizgi film", "okul öncesi eğitim", "çocuk şarkıları", "ada ve uras"]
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

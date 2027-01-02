"""Oynatma listesi yardımcıları.

python3 tools/playlists.py add <anahtar> <video_id> [<video_id> ...]   -> listeye ekler (liste yoksa oluşturur), tekrarı engeller
python3 tools/playlists.py show                                         -> listeleri ve video sayılarını gösterir
python3 tools/playlists.py audit                                        -> kanaldaki her videonun uygun listelerde olduğunu denetler, eksikleri ekler
python3 tools/playlists.py sync                                         -> config'deki liste adlarını YouTube'a yazar + bütün masalları "Çocuk Masalları" listesine toplar

Kurallar (kullanıcı, 2026-12-03): her uzun video, Shorts ve derleme alakalı en az bir konu listesinde olmalı; uygun liste yoksa yeni liste
açılır; listeler mümkün olduğunca uzun tutulur (geniş konu listeleri, derlemeler kaynak bölümlerin bütün konu listelerine de eklenir,
her uzun video ve derleme "tum_bolumler" listesine girer).
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_api as Y

CFG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config", "playlists.json")


def load():
    return json.load(open(CFG))


def save(c):
    json.dump(c, open(CFG, "w"), ensure_ascii=False, indent=1)


KEYWORDS = {
    "hayvanlar": ["hayvan", "köpek", "kedi", "inek", "tavşan", "kuş", "çiftlik", "penguen", "ayı", "aslan", "kemik"],
    "tasitlar": ["taşıt", "araba", "itfaiye", "ambulans", "polis", "otobüs", "tren", "uçak", "gemi", "kepçe", "kamyon", "kar küreme"],
    "sayilar": ["sayı", "sayalım", "1'den", "1’den", "rakam", "saymayı"],
    "renkler": ["renk", "kırmızı", "sarı", "mavi", "yeşil", "turuncu", "mor"],
    "sekiller": ["şekil", "daire", "kare", "üçgen"],
    "vucut": ["vücud", "göz", "kulak", "burun"],
    "meyve_sebze": ["meyve", "sebze", "elma", "muz"],
    "aliskanliklar": ["diş", "el yıka", "uyku", "banyo", "rutin", "alışkanlık", "fırçala"],
    "duygular": ["duygu", "mutlu", "üzgün", "kızgın"],
    "kis": ["kış", "kar yağ", "kardan", "kartopu"],
    "masallar": ["masal"],
    "dikkat": ["dikkat", "güvenli", "emniyet", "yürüyen merdiven", "asansör", "karşıdan karşıya"],
}


def guess(text):
    t = (text or "").lower()
    return [k for k, words in KEYWORDS.items() if any(w in t for w in words)]


def episode_keys(ep, episodes_dir=None):
    """Bir bölümün konu listeleri. Derlemede: kaynak bölümlerin bütün konu listeleri + derlemeler."""
    if ep.get("type") == "compilation":
        keys, all_tales = [], True
        for d in ep.get("sources", []):
            f = os.path.join(episodes_dir or "", d, "episode.json")
            if os.path.exists(f):
                se = json.load(open(f))
                all_tales = all_tales and bool(se.get("masal"))
                keys += episode_keys(se)
        if not all_tales:  # "Çocuk Masalları" listesine yalnızca tamamı masal olan video girer (pazar karışık derlemesi girmez)
            keys = [k for k in keys if k not in ("masallar", "dikkat")]   # dikkat listesi de yalnız kendi konusundadır (kullanıcı, 2026-12-23)
        return list(dict.fromkeys(keys + ["derlemeler"]))
    keys = list(ep.get("playlists") or [])
    if ep.get("masal") and "masallar" not in keys:
        keys.insert(0, "masallar")  # her masal "Çocuk Masalları" listesine girer (kullanıcı, 2026-12-10)
    if ep.get("yaratici") and "yaratici" not in keys:
        keys.insert(0, "yaratici")  # cuma yaratıcılık videoları "Yaratıcı Videolar" listesine girer (kullanıcı, 2026-12-18)
    if not keys:
        keys = guess(ep.get("title", "") + " " + " ".join(c["title"] for c in ep.get("chapters", []) if "şarkı" not in c["title"].lower()))[:3]
    return keys


def new_topic(ep):
    """Uygun konu listesi yoksa yeni bir liste tanımı ekler ve anahtarını döndürür."""
    import re
    topic = re.split(r"[|:?!–-]", ep.get("title", "Pitişler"))[0]
    topic = re.sub(r"[^\w\s'’]", "", topic).strip() or "Pitişler Bölümleri"
    key = "konu_" + re.sub(r"\W+", "_", topic.lower()).strip("_")[:30]
    c = load()
    if key not in c:
        d = (ep.get("description") or {}).get("intro", "")
        c[key] = {"title": f"{topic} | Pitişler", "description": (d + " 2-5 yaş için eğitici çizgi film.").strip(), "id": ""}
        save(c)
        print("Yeni konu listesi tanımlandı:", c[key]["title"])
    return key


def ensure(key):
    c = load()
    if key not in c or key.startswith("_"):
        raise SystemExit(f"Bilinmeyen oynatma listesi anahtarı: {key}")
    if not c[key].get("id"):
        existing = Y.list_playlists()
        c[key]["id"] = existing.get(c[key]["title"]) or Y.create_playlist(c[key]["title"], c[key]["description"])
        save(c)
        print(f"Liste hazır: {c[key]['title']} ({c[key]['id']})")
    return c[key]["id"]


def add(key, video_ids):
    pid = ensure(key)
    have = set(Y.playlist_video_ids(pid))
    for vid in video_ids:
        if vid and vid not in have:
            Y.add_to_playlist(pid, vid)
            have.add(vid)
            print(f"  + {key} <- {vid}")


def sync_titles():
    """config/playlists.json'daki ad ve açıklamaları YouTube'daki listelere yazar (ad değiştirmek için)."""
    c = load()
    live = {pid: t for t, pid in Y.list_playlists().items()}
    for k, v in c.items():
        if k.startswith("_") or not v.get("id"):
            continue
        if live.get(v["id"]) != v["title"]:
            Y.update_playlist(v["id"], v["title"], v.get("description", ""))
            print(f"Liste adı güncellendi: {live.get(v['id'])} -> {v['title']}")


def collect_tales(episodes_dir=None):
    """Yayınlanmış bütün masalları (uzun + Shorts) ve masal derlemelerini "masallar" listesine ekler (kullanıcı, 2026-12-10)."""
    ed = episodes_dir or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "episodes")
    ids = []
    for d in sorted(os.listdir(ed)):
        pe, pp = os.path.join(ed, d, "episode.json"), os.path.join(ed, d, "published.json")
        if not (os.path.exists(pe) and os.path.exists(pp)):
            continue
        ep, pub = json.load(open(pe)), json.load(open(pp))
        if "masallar" in episode_keys(ep, ed):
            ids += [pub.get("long"), pub.get("short")]
    add("masallar", [i for i in ids if i])


def en_iyi_masal_basa():
    """En çok izlenen uzun masal "Çocuk Masalları" listesinin başında durur (kullanıcı, 2026-12-23: masal stratejisi)."""
    kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    V = json.load(open(os.path.join(kok, "config", "video_stats.json"))).get("videos", {})
    aday = []
    for v, x in V.items():
        p = os.path.join(kok, "episodes", x["date"], "episode.json")
        if x.get("kind") == "long" and os.path.exists(p) and json.load(open(p)).get("masal"):
            aday.append((x["views"], v))
    pid = load().get("masallar", {}).get("id")
    if aday and pid:
        v = max(aday)[1]
        try:
            print("Masal listesi başı:", v, "taşındı" if Y.move_to_top(pid, v) else "zaten başta")
        except SystemExit as e:
            print("Masal listesi sıralanamadı:", str(e)[:200])


def audit():
    """Kanaldaki her videoyu denetler: uzun videolar tum_bolumler + konu listesinde, Shorts shorts + konu listesinde olmalı."""
    import re
    c = load()
    member = {}
    for k, v in c.items():
        if not k.startswith("_") and v.get("id"):
            for vid in Y.playlist_video_ids(v["id"]):
                member.setdefault(vid, set()).add(k)
    topic_keys = set(KEYWORDS) | {k for k in c if k.startswith("konu_")}
    for v in Y.my_videos():
        if "espanol" in member.get(v["id"], set()) or v["snippet"].get("defaultAudioLanguage") == "es":
            continue  # İspanyolca sürüm yalnız kendi listesinde durur
        if v["status"]["privacyStatus"] != "public" and not v["status"].get("publishAt"):
            continue
        m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", v["contentDetails"]["duration"])
        secs = int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0) if m else 0
        is_short = "#shorts" in v["snippet"]["title"].lower() or 0 < secs <= 61
        if not secs and not is_short:
            continue  # YouTube henüz işlemedi (süre 0): yanlış listeye girmesin, sonraki denetimde ele alınır
        have = member.get(v["id"], set())
        need = set()
        if not (have & topic_keys) and not (have & {"derlemeler"}):
            g = guess(v["snippet"]["title"] + " " + v["snippet"].get("description", "")[:300])[:2]
            need |= set(g or [new_topic({"title": v["snippet"]["title"]})])
        need.add("shorts" if is_short else "tum_bolumler")
        for k in sorted(need - have):
            add(k, [v["id"]])
    print("Denetim bitti")


if __name__ == "__main__":
    if sys.argv[1] == "add":
        add(sys.argv[2], sys.argv[3:])
    elif sys.argv[1] == "audit":
        audit()
    elif sys.argv[1] == "sync":
        sync_titles()
        collect_tales()
        en_iyi_masal_basa()
        # "olustur": true olan listeler video beklemeden şimdi oluşturulur (ör. Yaratıcı Videolar, kullanıcı 2026-12-18)
        for k, v in load().items():
            if not k.startswith("_") and v.get("olustur") and not v.get("id"):
                ensure(k)
        # Elle yüklenen videolar: config'de listenin "videos" alanına yazılır (ör. süper kahraman şarkıları, kullanıcı 2026-12-16)
        for k, v in load().items():
            if not k.startswith("_") and v.get("videos"):
                add(k, v["videos"])
            # Yanlışlıkla eklenen videolar: "cikar" alanındakiler listeden çıkarılır (2026-12-18: Karga Shorts'u Süper Kahraman listesinden)
            if not k.startswith("_") and v.get("id") and v.get("cikar"):
                for vid in v["cikar"]:
                    if Y.remove_from_playlist(v["id"], vid):
                        print(f"  - {k} -> {vid} çıkarıldı")
        audit()   # her video mutlaka bir konu listesinde olsun (kullanıcı kuralı)
    elif sys.argv[1] == "show":
        for k, v in load().items():
            if not k.startswith("_"):
                n = len(Y.playlist_video_ids(v["id"])) if v.get("id") else 0
                print(f"{k:14} {n:3} video  {v['id'] or '(henüz yok)':36} {v['title']}")

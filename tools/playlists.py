"""Oynatma listesi yardımcıları.

python3 tools/playlists.py add <anahtar> <video_id> [<video_id> ...]   -> listeye ekler (liste yoksa oluşturur), tekrarı engeller
python3 tools/playlists.py show                                         -> listeleri ve video sayılarını gösterir
python3 tools/playlists.py audit                                        -> kanaldaki her videonun uygun listelerde olduğunu denetler, eksikleri ekler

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
}


def guess(text):
    t = (text or "").lower()
    return [k for k, words in KEYWORDS.items() if any(w in t for w in words)]


def episode_keys(ep, episodes_dir=None):
    """Bir bölümün konu listeleri. Derlemede: kaynak bölümlerin bütün konu listeleri + derlemeler."""
    if ep.get("type") == "compilation":
        keys = []
        for d in ep.get("sources", []):
            f = os.path.join(episodes_dir or "", d, "episode.json")
            if os.path.exists(f):
                keys += episode_keys(json.load(open(f)))
        return list(dict.fromkeys(keys + ["derlemeler"]))
    keys = list(ep.get("playlists") or [])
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
    elif sys.argv[1] == "show":
        for k, v in load().items():
            if not k.startswith("_"):
                n = len(Y.playlist_video_ids(v["id"])) if v.get("id") else 0
                print(f"{k:14} {n:3} video  {v['id'] or '(henüz yok)':36} {v['title']}")

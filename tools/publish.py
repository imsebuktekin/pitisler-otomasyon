"""Bölümü YouTube'a yükler: uzun video 11:00'de, Shorts 18:00'de (Türkiye saati) yayına girer.

Kullanım: python3 tools/publish.py episodes/2026-12-01 [--now]
  --now : zamanlamadan hemen herkese açık yayınla (deneme için)
Gereken ortam değişkenleri: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (ya da yerel kimlik dosyaları)
"""
import datetime as dt, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_api as Y

TR = dt.timezone(dt.timedelta(hours=3))
SUB = "🔔 Yeni videoları kaçırmamak için Pitişler'e abone olun!"
MAX_LINKS = 18
UPDATE_OLD = 15  # her gün açıklaması güncellenecek eski video sayısı (kota dostu)


def ts(sec):
    sec = int(sec)
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}" if sec >= 3600 else f"{sec // 60}:{sec % 60:02d}"


def short_title(t):
    return t.replace("#shorts", "").split(" | ")[0].strip()


def link_block(links):
    out = []
    for i, (title, vid) in enumerate(links[:MAX_LINKS]):
        lead = "👉 Yeni Videomuz" if i == 0 else "👉 Videomuz"
        out.append(f'{lead} "{short_title(title)}" Yayında! Hemen İzle: https://www.youtube.com/watch?v={vid}')
    return "\n---\n".join(out)


def build_description(d, chapters, links, hashtags):
    # İlk ~150 karakter arama sonucunda görünür: "Merhaba!" + anahtar kelime ve videonun vaadi (hook), sonra karşılama
    if d.get("hook"):
        L = [f"Merhaba! {d['hook']} {d.get('greeting_emoji', '🌈')}", f"Pitişler kanalına hoş geldin! {d['intro']}", ""]
    else:
        L = [f"Merhaba! Pitişler kanalına hoş geldin! {d.get('greeting_emoji', '🌈')}", d["intro"], ""]
    if d.get("method"):  # "Neden bu yöntem?" — ebeveyne güven veren kısa öğretim yaklaşımı (MusBaby'den uyarlandı)
        L += [d["method"], ""]
    L += d["bullets"]
    if d.get("question"):
        L.append(d["question"])
    L.append("")
    if chapters:
        L.append("⏱️ Bölümler")
        for i, c in enumerate(chapters):
            # Zaman damgaları Google aramasına benzer (kullanıcı, 2026-12-19): bölümün "ara" alanı, yoksa başlığı
            L.append(f"{'0:00' if i == 0 else ts(c['start'])} {c.get('ara') or c['title']}")
        L.append("")
    L += [f"👨‍👩‍👧 Ebeveynlere not: {d['parent_note']}", "", SUB, ""]
    if links:
        L += [link_block(links), ""]
    L.append(" ".join(h if h.startswith("#") else "#" + h for h in hashtags))
    return "\n".join(L)[:4900]


def replace_links(desc, links):
    lines = desc.split("\n")
    first = next((i for i, l in enumerate(lines) if l.startswith("👉")), None)
    tag = max((i for i, l in enumerate(lines) if l.strip().startswith("#")), default=None)
    block = link_block(links).split("\n")
    if first is not None:
        end = tag if tag is not None and tag > first else len(lines)
        while end > first and not lines[end - 1].strip():
            end -= 1
        lines = lines[:first] + block + lines[end:]
    elif tag is not None:
        lines = lines[:tag] + block + [""] + lines[tag:]
    else:
        lines += ["", *block]
    return "\n".join(lines)[:4900]


def schedule(date, hour, now_flag):
    when = dt.datetime.fromisoformat(date).replace(hour=hour, tzinfo=TR)
    if now_flag or dt.datetime.now(TR) > when - dt.timedelta(minutes=15):
        return None  # hemen yayınla
    return when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main():
    ep_dir = sys.argv[1].rstrip("/")
    now_flag = "--now" in sys.argv
    ep = json.load(open(os.path.join(ep_dir, "episode.json")))
    b = os.path.join(ep_dir, "build")
    tl = json.load(open(os.path.join(b, "timeline_long.json")))
    # {DK} yer tutucularını gerçek video süresiyle doldur (başlık, açıklama, etiketler)
    ep = json.loads(json.dumps(ep, ensure_ascii=False).replace("{DK}", str(round(tl["duration"] / 60))))
    state_f = os.path.join(ep_dir, "published.json")
    state = json.load(open(state_f)) if os.path.exists(state_f) else {}
    # --replace: bölüm yeniden kurulduysa eski videoları (uzun + Shorts) sil ve yenilerini yükle (kullanıcı onayıyla, 2026-12-07)
    if "--replace" in sys.argv and state:
        for k in ("long", "short"):
            if state.get(k):
                Y.delete_video(state[k])
                print(f"Eski video silindi ({k}): {state[k]}")
        state = {}
        os.remove(state_f)

    existing = [v for v in Y.my_videos() if v["id"] not in state.values()]
    live = [(v["snippet"]["title"], v["id"]) for v in existing
            if v["status"]["privacyStatus"] == "public" or v["status"].get("publishAt")]

    # 1) Uzun video
    if "long" not in state:
        desc = build_description(ep["description"], tl["chapters"], live, ep["hashtags"])
        at = schedule(ep["date"], 11, now_flag)
        v = Y.upload_video(os.path.join(b, "long.mp4"), ep["title"], desc, ep["tags"], privacy="public", publish_at=at)
        state["long"] = v["id"]
        json.dump(state, open(state_f, "w"), indent=1)
        print("Uzun video yüklendi:", v["id"], "yayın:", at or "hemen")
        try:
            Y.set_thumbnail(v["id"], os.path.join(b, "thumbnail.jpg"))
            print("Kapak ayarlandı")
        except SystemExit as e:
            print("Kapak ayarlanamadı:", e)

    # 2) Shorts
    sh = ep.get("short")
    if sh and "short" not in state and os.path.exists(os.path.join(b, "short.mp4")):
        links = [(ep["title"], state["long"])] + live
        desc = build_description(sh["description"], None, links, sh["hashtags"])
        at = schedule(ep["date"], 18, now_flag)
        v = Y.upload_video(os.path.join(b, "short.mp4"), sh["title"], desc, sh.get("tags", ep["tags"]), privacy="public", publish_at=at)
        state["short"] = v["id"]
        json.dump(state, open(state_f, "w"), indent=1)
        print("Shorts yüklendi:", v["id"], "yayın:", at or "hemen")

    # 3) Uzun videonun açıklamasına Shorts'u ekle
    if state.get("short"):
        links = [(sh["title"], state["short"])] + live
        Y.update_description(state["long"], build_description(ep["description"], tl["chapters"], links, ep["hashtags"]))

    # 4) Eski videoların bağlantı listesini güncelle (en yeni videolar başta)
    new = [(ep["title"], state["long"])] + ([(sh["title"], state["short"])] if state.get("short") else [])
    allv = new + live
    for v in existing[:UPDATE_OLD]:
        others = [x for x in allv if x[1] != v["id"]]
        nd = replace_links(v["snippet"].get("description", ""), others)
        if nd != v["snippet"].get("description", ""):
            Y.update_description(v["id"], nd)
    print("Eski videoların bağlantıları güncellendi")

    # 5) Oynatma listeleri (kural: her video alakalı listede; uygun liste yoksa yeni liste; listeler mümkün olduğunca uzun)
    try:
        import playlists as PL
        keys = PL.episode_keys(ep, os.path.dirname(ep_dir))
        if not [k for k in keys if k != "derlemeler"]:
            keys = [PL.new_topic(ep)] + keys
        has_song = any(sc.get("audio") for c in ep.get("chapters", []) for sc in c["scenes"])
        for k in dict.fromkeys(keys):
            PL.add(k, [state["long"]] + ([state["short"]] if state.get("short") else []))
        PL.add("tum_bolumler", [state["long"]])                 # kanalın en uzun listesi: bütün uzun videolar ve derlemeler
        if has_song and ep.get("type") != "compilation":
            PL.add("sarkilar", [state["long"]])
        if state.get("short"):
            PL.add("shorts", [state["short"]])
        print("Oynatma listeleri güncellendi:", ", ".join(dict.fromkeys(keys + ["tum_bolumler"])))
        PL.audit()                                              # kanalda listesiz video kalmasın
    except SystemExit as e:
        print("Oynatma listesi güncellenemedi:", e)


if __name__ == "__main__":
    main()

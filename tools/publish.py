"""Bölümü YouTube'a yükler: uzun video 11:00'de (perşembenin ikinci videosu EP["saat"]=13 ile 13:00'te), Shorts 17:00'de (Türkiye saati) yayına girer.

Kullanım: python3 tools/publish.py episodes/2026-12-01 [--now]
  --now : zamanlamadan hemen herkese açık yayınla (deneme için)
Gereken ortam değişkenleri: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (ya da yerel kimlik dosyaları)
"""
import datetime as dt, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_api as Y

TR = dt.timezone(dt.timedelta(hours=3))
ESKI_SUB = "🔔 Yeni videoları kaçırmamak için Pitişler'e abone olun!"
SUB = "🔔 Tek tıkla abone ol: https://www.youtube.com/channel/UCGptFHf2vCEwt7xs3-o304Q?sub_confirmation=1"   # kullanıcı, 2026-12-24
MAX_LINKS = 18
UPDATE_OLD = 15  # her gün açıklaması güncellenecek eski video sayısı (kota dostu)


def ts(sec):
    sec = int(sec)
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}" if sec >= 3600 else f"{sec // 60}:{sec % 60:02d}"


def short_title(t):
    return t.replace("#shorts", "").split(" | ")[0].strip()


def masal_mi(t):
    return "masal" in t.replace("I", "ı").replace("İ", "i").lower() and "#shorts" not in t.lower()


def alakali(title, links):
    """Masal videosunun altında önce öbür masallar listelenir: izleyen aile masaldan masala geçsin (kullanıcı, 2026-12-23: masal stratejisi)."""
    return sorted(links, key=lambda x: not masal_mi(x[0])) if masal_mi(title) or ("masal" in title.lower() and "#shorts" in title.lower()) else links


def link_block(links):
    out = []
    for i, (title, vid) in enumerate(links[:MAX_LINKS]):
        lead = "👉 Masalımız" if masal_mi(title) else "👉 Yeni Videomuz" if i == 0 else "👉 Videomuz"
        out.append(f'{lead} "{short_title(title)}" Yayında! Hemen İzle: https://www.youtube.com/watch?v={vid}')
    return "\n---\n".join(out)


def build_description(d, chapters, links, hashtags):
    # İlk ~150 karakter arama sonucunda görünür: "Merhaba!" + anahtar kelime ve videonun vaadi (hook), sonra karşılama
    if d.get("hook"):
        L = [f"Merhaba! {d['hook']} {d.get('greeting_emoji', '🌈')}", f"Pitişler kanalına hoş geldin! {d['intro']}", "", SUB, ""]
    else:
        L = [f"Merhaba! Pitişler kanalına hoş geldin! {d.get('greeting_emoji', '🌈')}", d["intro"], "", SUB, ""]
    if d.get("method"):  # "Neden bu yöntem?" — ebeveyne güven veren kısa öğretim yaklaşımı (MusBaby'den uyarlandı)
        L += [d["method"], ""]
    L += d["bullets"]
    if d.get("question"):
        L.append(d["question"])
    L.append("")
    if chapters:
        L.append("⏱️ Bölümler")
        for i, c in enumerate([c for c in chapters if not c.get("gizli")]):   # arkadaki eski öykülerin her biri tek damga
            # Zaman damgaları Google aramasına benzer (kullanıcı, 2026-12-19): bölümün "ara" alanı, yoksa başlığı
            L.append(f"{'0:00' if i == 0 else ts(c['start'])} {c.get('ara') or c['title']}")
        L.append("")
    L += [f"👨‍👩‍👧 Ebeveynlere not: {d['parent_note']}", ""]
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


def schedule(date, hour, now_flag, minute=0):
    when = dt.datetime.fromisoformat(date).replace(hour=hour, minute=minute, tzinfo=TR)
    if now_flag or dt.datetime.now(TR) > when - dt.timedelta(minutes=15):
        return None  # hemen yayınla
    return when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def baska_dil_ids(kok):
    """İspanyolca sürümlerin video kimlikleri (episodes/es-*): Türkçe açıklamalara ve listelere karışmaz (kullanıcı, 2027-01-01)."""
    out = set()
    for d in os.listdir(kok):
        pp = os.path.join(kok, d, "published.json")
        if d.startswith("es-") and os.path.exists(pp):
            out |= {v for v in json.load(open(pp)).values() if isinstance(v, str)}
    return out


def build_description_es(d, chapters, links, hashtags):
    L = [f"¡Hola! {d['hook']} {d.get('greeting_emoji', '🌈')}"] + ([d["intro"]] if d.get("intro") else []) + ["", "🔔 Suscríbete con un clic: https://www.youtube.com/channel/UCGptFHf2vCEwt7xs3-o304Q?sub_confirmation=1", ""]
    if d.get("method"):
        L += [d["method"], ""]
    L += d["bullets"] + ([d["question"]] if d.get("question") else []) + [""]
    if chapters:
        L += ["⏱️ Capítulos"] + [f"{'0:00' if i == 0 else ts(c['start'])} {c.get('ara') or c['title']}" for i, c in enumerate(chapters)] + [""]
    L += [f"👨‍👩‍👧 Para los padres: {d['parent_note']}", ""]
    for t, vid in links:
        L += [f'👉 "{short_title(t)}": https://www.youtube.com/watch?v={vid}', ""]
    L.append(" ".join("#" + h for h in hashtags))
    return "\n".join(L)[:4900]


def yayinla_es(ep, ep_dir, b, tl, state, state_f, now_flag):
    """İspanyolca sürüm: saat EP["saat"] (19:00), Shorts 5 dk sonra; Türkçe videolarla bağlantı kurulmaz; yalnız kendi oynatma listesi."""
    saat, sh = int(ep.get("saat", 19)), ep.get("short")
    if "long" not in state:
        v = Y.upload_video(os.path.join(b, "long.mp4"), ep["title"], build_description_es(ep["description"], tl["chapters"], [], ep["hashtags"]), ep["tags"],
                           publish_at=schedule(ep["date"], saat, now_flag), dil="es")
        state["long"] = v["id"]; json.dump(state, open(state_f, "w"), indent=1); print("Uzun video yüklendi:", v["id"])
        try:
            Y.set_thumbnail(v["id"], os.path.join(b, "thumbnail.jpg")); print("Kapak ayarlandı")
        except SystemExit as e:
            print("Kapak ayarlanamadı:", e)
    if sh and "short" not in state and os.path.exists(os.path.join(b, "short.mp4")):
        v = Y.upload_video(os.path.join(b, "short.mp4"), sh["title"], build_description_es(sh["description"], None, [(ep["title"], state["long"])], sh["hashtags"]),
                           sh.get("tags", ep["tags"]), publish_at=schedule(ep["date"], saat, now_flag, 5), dil="es")
        state["short"] = v["id"]; json.dump(state, open(state_f, "w"), indent=1); print("Shorts yüklendi:", v["id"])
        ilgili_video_yaz(ep, sh, state)
    if state.get("short"):
        Y.update_description(state["long"], build_description_es(ep["description"], tl["chapters"], [(sh["title"], state["short"])], ep["hashtags"]))
    try:
        import playlists as PL
        PL.add("espanol", [state["long"]] + ([state["short"]] if state.get("short") else []))
    except SystemExit as e:
        print("Oynatma listesi güncellenemedi:", e)


def ilgili_video_yaz(ep, sh, state):
    """YouTube API'sinde Shorts'un "İlgili video" alanı yok (2026-12-23'te bakıldı): Studio'da elle seçilir. Liste en yeni başta."""
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "ILGILI_VIDEO.md")
    bas = "# Shorts → ilgili video (YouTube Studio'da elle seçilir)\nBağlantıyı aç → \"İlgili video\" → sağdaki uzun videoyu seç → Kaydet. Yapınca kutuyu işaretle.\n\n"
    eski = open(p).read().split("\n\n", 1)[-1] if os.path.exists(p) else ""
    open(p, "w").write(bas + f"- [ ] {ep['date']} [{short_title(sh['title'])}](https://studio.youtube.com/video/{state['short']}/edit) → **{short_title(ep['title'])}** (https://youtu.be/{state['long']})\n" + eski)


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

    if ep.get("dil") == "es":
        return yayinla_es(ep, ep_dir, b, tl, state, state_f, now_flag)

    yabanci = baska_dil_ids(os.path.dirname(ep_dir))
    existing = [v for v in Y.my_videos() if v["id"] not in state.values() and v["id"] not in yabanci]
    live = [(v["snippet"]["title"], v["id"]) for v in existing
            if v["status"]["privacyStatus"] == "public" or v["status"].get("publishAt")]

    # 1) Uzun video
    if "long" not in state:
        desc = build_description(ep["description"], tl["chapters"], alakali(ep["title"], live), ep["hashtags"])
        at = schedule(ep["date"], int(ep.get("saat", 11)), now_flag)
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
        links = [(ep["title"], state["long"])] + alakali(ep["title"], live)   # Shorts: ilk bağlantı hep kendi uzun videosu
        desc = build_description(sh["description"], None, links, sh["hashtags"])
        at = schedule(ep["date"], 17 if ep["date"] >= "2026-12-25" else 18, now_flag)   # 17:00 (kullanıcı, 2026-12-23)
        v = Y.upload_video(os.path.join(b, "short.mp4"), sh["title"], desc, sh.get("tags", ep["tags"]), privacy="public", publish_at=at)
        state["short"] = v["id"]
        json.dump(state, open(state_f, "w"), indent=1)
        print("Shorts yüklendi:", v["id"], "yayın:", at or "hemen")
        ilgili_video_yaz(ep, sh, state)

    # 3) Uzun videonun açıklamasına Shorts'u ekle
    if state.get("short"):
        links = [(sh["title"], state["short"])] + live
        links = alakali(ep["title"], links)
        Y.update_description(state["long"], build_description(ep["description"], tl["chapters"], links, ep["hashtags"]))

    # 4) Eski videoların bağlantı listesini güncelle (en yeni videolar başta)
    new = [(ep["title"], state["long"])] + ([(sh["title"], state["short"])] if state.get("short") else [])
    allv = new + live
    SAHIP = {}
    kok = os.path.dirname(ep_dir)
    for d in os.listdir(kok):
        pp = os.path.join(kok, d, "published.json")
        if os.path.exists(pp):
            p = json.load(open(pp))
            if p.get("short") and p.get("long"):
                SAHIP[p["short"]] = p["long"]
    for v in existing[:UPDATE_OLD]:
        others = alakali(v["snippet"]["title"], [x for x in allv if x[1] != v["id"]])
        kendi = next((x for x in allv if x[1] == SAHIP.get(v["id"])), None)   # eski Shorts: kendi uzun videosu başta kalsın
        if kendi:
            others = [kendi] + [x for x in others if x != kendi]
        nd = replace_links(v["snippet"].get("description", "").replace(ESKI_SUB, SUB), others)   # eski videolara da tek tık abone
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
        PL.en_iyi_masal_basa()
        PL.audit()                                              # kanalda listesiz video kalmasın
    except SystemExit as e:
        print("Oynatma listesi güncellenemedi:", e)


if __name__ == "__main__":
    main()

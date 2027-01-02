"""Pitişler YouTube yardımcıları: token yenileme, video yükleme, kapak, açıklama ve kanal güncelleme.

Kimlik bilgileri ortam değişkenlerinden (GitHub Actions secrets) ya da yerel dosyalardan okunur:
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
"""
import json, os, sys, urllib.parse, urllib.request, urllib.error

API = "https://www.googleapis.com/youtube/v3"


def _creds():
    cid, sec, rt = os.environ.get("YT_CLIENT_ID"), os.environ.get("YT_CLIENT_SECRET"), os.environ.get("YT_REFRESH_TOKEN")
    if not (cid and sec and rt):
        base = os.environ.get("YT_CRED_DIR", ".")
        c = json.load(open(os.path.join(base, ".oauth_client.json")))
        c = c.get("web") or c.get("installed")
        cid, sec = c["client_id"], c["client_secret"]
        rt = json.load(open(os.path.join(base, ".yt_refresh.json")))["refresh_token"]
    return cid, sec, rt


def access_token():
    cid, sec, rt = _creds()
    data = urllib.parse.urlencode(dict(client_id=cid, client_secret=sec, refresh_token=rt, grant_type="refresh_token")).encode()
    return json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", data))["access_token"]


def _req(method, url, token, body=None, headers=None, raw=None):
    h = {"Authorization": "Bearer " + token}
    h.update(headers or {})
    data = raw
    if body is not None:
        data = json.dumps(body).encode()
        h["Content-Type"] = "application/json; charset=UTF-8"
    r = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        resp = urllib.request.urlopen(r)
        txt = resp.read()
        return resp, (json.loads(txt) if txt else {})
    except urllib.error.HTTPError as e:
        raise SystemExit(f"YouTube API hatası {e.code}: {e.read().decode()[:800]}")


# "Nursery rhymes" (kullanıcı, 2027-01-01): her video açıklamasına ve etiketlerine 5 dil için eklenir.
NURSERY = ["nursery rhymes"] + [d + " nursery rhymes" for d in ("turkish", "spanish", "russian", "arabic", "german")]
NURSERY_SATIR = " | ".join(t[0].upper() + t[1:] for t in NURSERY)


def nursery_baslik(title):
    """Yüklenen başlıklarda "| Pitişler" yerine "| Nursery Rhymes" yazar (kullanıcı, 2027-01-01; 2 Ocak'tan itibaren). Yoksa sona (#shorts'tan önce) ekler; 100 karakteri aşacaksa eklemez."""
    if "| Nursery Rhymes" in title:
        return title
    bas, _, kuyruk = title.partition(" #")
    bas = bas.replace("| Pitişler", "").rstrip()
    yeni = bas + " | Nursery Rhymes" + (" #" + kuyruk if kuyruk else "")
    return yeni if len(yeni) <= 100 else title


def nurseryli(description, tags):
    """Açıklamanın sonuna nursery rhymes satırını, etiketlerin başına nursery etiketlerini koyar (iki kez eklemez; YouTube sınırları: 5000 ve 500 karakter)."""
    d = description or ""
    if NURSERY_SATIR not in d:
        d = d[:4998 - len(NURSERY_SATIR)].rstrip() + "\n\n" + NURSERY_SATIR
    t, n = [], 0
    for e in NURSERY + [x for x in (tags or []) if x.lower() not in NURSERY]:
        u = len(e) + (3 if " " in e else 1)   # boşluklu etiket tırnakla sayılır
        if n + u <= 480:
            t.append(e); n += u
    return d, t


def upload_video(path, title, description, tags, privacy="public", publish_at=None, category="27", made_for_kids=True, dil="tr"):
    tok = access_token()
    title, (description, tags) = nursery_baslik(title), nurseryli(description, tags)
    status = {"privacyStatus": privacy, "selfDeclaredMadeForKids": made_for_kids, "embeddable": True, "license": "youtube"}
    if publish_at:  # zamanlanmış yayın: private + publishAt
        status.update(privacyStatus="private", publishAt=publish_at)
    meta = {"snippet": {"title": title[:100], "description": description[:5000], "tags": tags, "categoryId": category,
                        "defaultLanguage": dil, "defaultAudioLanguage": dil}, "status": status}
    size = os.path.getsize(path)
    resp, _ = _req("POST", "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", tok, meta,
                   {"X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    loc = resp.headers["Location"]
    with open(path, "rb") as f:
        _, v = _req("PUT", loc, tok, headers={"Content-Type": "video/mp4", "Content-Length": str(size)}, raw=f.read())
    return v


def set_thumbnail(video_id, jpg):
    tok = access_token()
    with open(jpg, "rb") as f:
        _, r = _req("POST", f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={video_id}", tok,
                    headers={"Content-Type": "image/jpeg"}, raw=f.read())
    return r


def get_video(video_id):
    tok = access_token()
    _, r = _req("GET", f"{API}/videos?part=snippet,status,contentDetails,processingDetails&id={video_id}", tok)
    return (r.get("items") or [None])[0]


def update_description(video_id, description):
    """Mevcut başlık/etiket/kategoriyi koruyarak yalnızca açıklamayı değiştirir."""
    tok = access_token()
    v = get_video(video_id)
    sn = v["snippet"]
    description, tags = nurseryli(description, sn.get("tags", []))
    body = {"id": video_id, "snippet": {"title": sn["title"], "categoryId": sn["categoryId"], "description": description,
                                         "tags": tags, "defaultLanguage": sn.get("defaultLanguage", "tr"),
                                         "defaultAudioLanguage": sn.get("defaultAudioLanguage", "tr")}}
    _, r = _req("PUT", f"{API}/videos?part=snippet", tok, body)
    return r


def my_videos():
    tok = access_token()
    _, ch = _req("GET", f"{API}/channels?part=contentDetails,brandingSettings&mine=true", tok)
    up = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    _, pl = _req("GET", f"{API}/playlistItems?part=contentDetails&maxResults=50&playlistId={up}", tok)
    ids = [i["contentDetails"]["videoId"] for i in pl.get("items", [])]
    if not ids:
        return []
    _, vs = _req("GET", f"{API}/videos?part=snippet,status,contentDetails&id={','.join(ids)}", tok)
    return sorted(vs["items"], key=lambda v: v["snippet"]["publishedAt"], reverse=True)


def update_channel(description=None, keywords=None):
    tok = access_token()
    _, ch = _req("GET", f"{API}/channels?part=brandingSettings&mine=true", tok)
    item = ch["items"][0]
    bs = item["brandingSettings"]
    if description is not None:
        bs["channel"]["description"] = description
    if keywords is not None:
        bs["channel"]["keywords"] = keywords
    bs["channel"]["defaultLanguage"] = "tr"
    bs["channel"]["country"] = bs["channel"].get("country", "TR")
    _, r = _req("PUT", f"{API}/channels?part=brandingSettings", tok, {"id": item["id"], "brandingSettings": {"channel": bs["channel"]}})
    return r


if __name__ == "__main__":
    print(json.dumps([{"id": v["id"], "title": v["snippet"]["title"], "privacy": v["status"]["privacyStatus"]} for v in my_videos()], ensure_ascii=False, indent=1))


# ---------------- Oynatma listeleri ----------------
def list_playlists():
    tok = access_token()
    _, r = _req("GET", f"{API}/playlists?part=snippet&mine=true&maxResults=50", tok)
    return {p["snippet"]["title"]: p["id"] for p in r.get("items", [])}


def create_playlist(title, description):
    tok = access_token()
    _, r = _req("POST", f"{API}/playlists?part=snippet,status", tok,
                {"snippet": {"title": title[:150], "description": description[:5000], "defaultLanguage": "tr"},
                 "status": {"privacyStatus": "public"}})
    return r["id"]


def update_playlist(playlist_id, title, description):
    tok = access_token()
    _, r = _req("PUT", f"{API}/playlists?part=snippet", tok,
                {"id": playlist_id, "snippet": {"title": title[:150], "description": description[:5000], "defaultLanguage": "tr"}})
    return r


def playlist_video_ids(playlist_id):
    tok = access_token()
    ids, page = [], ""
    while True:
        try:
            _, r = _req("GET", f"{API}/playlistItems?part=contentDetails&maxResults=50&playlistId={playlist_id}{page}", tok)
        except SystemExit as e:
            if "playlistNotFound" in str(e) and not ids:
                return []  # YouTube boş listeyi "bulunamadı" diye döndürüyor
            raise
        ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
        if not r.get("nextPageToken"):
            return ids
        page = "&pageToken=" + r["nextPageToken"]


def remove_from_playlist(playlist_id, video_id):
    """Videoyu listeden çıkarır (listedeki bütün kopyaları). Çıkarılan öğe sayısını döndürür."""
    tok = access_token()
    n, page = 0, ""
    while True:
        _, r = _req("GET", f"{API}/playlistItems?part=contentDetails&maxResults=50&playlistId={playlist_id}{page}", tok)
        for i in r.get("items", []):
            if i["contentDetails"]["videoId"] == video_id:
                _req("DELETE", f"{API}/playlistItems?id={i['id']}", tok)
                n += 1
        if not r.get("nextPageToken"):
            return n
        page = "&pageToken=" + r["nextPageToken"]


def add_to_playlist(playlist_id, video_id, position=None):
    tok = access_token()
    sn = {"playlistId": playlist_id, "resourceId": {"kind": "youtube#video", "videoId": video_id}}
    if position is not None:
        sn["position"] = position
    _, r = _req("POST", f"{API}/playlistItems?part=snippet", tok, {"snippet": sn})
    return r


def move_to_top(playlist_id, video_id):
    """Videoyu listenin başına alır; zaten baştaysa dokunmaz. Taşındıysa True."""
    tok, page, sira = access_token(), "", 0
    while True:
        _, r = _req("GET", f"{API}/playlistItems?part=contentDetails&maxResults=50&playlistId={playlist_id}{page}", tok)
        for i in r.get("items", []):
            if i["contentDetails"]["videoId"] == video_id:
                if sira == 0:
                    return False
                _req("PUT", f"{API}/playlistItems?part=snippet", tok, {"id": i["id"], "snippet": {"playlistId": playlist_id, "position": 0, "resourceId": {"kind": "youtube#video", "videoId": video_id}}})
                return True
            sira += 1
        if not r.get("nextPageToken"):
            return False
        page = "&pageToken=" + r["nextPageToken"]


def update_title(video_id, title):
    tok = access_token()
    sn = get_video(video_id)["snippet"]
    description, tags = nurseryli(sn.get("description", ""), sn.get("tags", []))
    body = {"id": video_id, "snippet": {"title": title[:100], "categoryId": sn["categoryId"], "description": description,
                                         "tags": tags, "defaultLanguage": sn.get("defaultLanguage", "tr"),
                                         "defaultAudioLanguage": sn.get("defaultAudioLanguage", "tr")}}
    _, r = _req("PUT", f"{API}/videos?part=snippet", tok, body)
    return r


def delete_video(video_id):
    """Videoyu kanaldan siler (geri alınamaz). Önce bütün oynatma listelerinden çıkarır."""
    tok = access_token()
    for pid in list_playlists().values():
        page = ""
        while True:
            try:
                _, r = _req("GET", f"{API}/playlistItems?part=contentDetails&maxResults=50&playlistId={pid}{page}", tok)
            except SystemExit:
                break
            for it in r.get("items", []):
                if it["contentDetails"]["videoId"] == video_id:
                    _req("DELETE", f"{API}/playlistItems?id={it['id']}", tok)
            if not r.get("nextPageToken"):
                break
            page = "&pageToken=" + r["nextPageToken"]
    _req("DELETE", f"{API}/videos?id={video_id}", tok)

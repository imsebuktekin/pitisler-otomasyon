"""Yayındaki bütün videoların açıklamasına ve etiketlerine nursery rhymes ekler (kullanıcı, 2027-01-01). Eklenmiş olanı atlar.

python3 tools/nursery_ekle.py [en_cok]   # her güncelleme 50 kota birimi; günlük yüklemelere yer kalsın diye sınırlıdır
"""
import sys
import youtube_api as Y

sinir = int(sys.argv[1]) if len(sys.argv) > 1 else 60
tok = Y.access_token()
_, ch = Y._req("GET", f"{Y.API}/channels?part=contentDetails&mine=true", tok)
liste = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
ids = Y.playlist_video_ids(liste)
vs = []
for i in range(0, len(ids), 50):
    _, r = Y._req("GET", f"{Y.API}/videos?part=snippet&id={','.join(ids[i:i + 50])}", tok)
    vs += r["items"]
eksik = []
for v in sorted(vs, key=lambda v: v["snippet"]["publishedAt"], reverse=True):
    sn = v["snippet"]
    d, t = Y.nurseryli(sn.get("description", ""), sn.get("tags", []))
    if d != sn.get("description", "") or sorted(x.lower() for x in t) != sorted(x.lower() for x in sn.get("tags", [])):
        eksik.append(v)
print(f"Toplam {len(vs)} video, eklenecek {len(eksik)}")
for v in eksik[:sinir]:
    Y.update_description(v["id"], v["snippet"].get("description", ""))
    print("Eklendi:", v["id"], v["snippet"]["title"])
print(f"KALAN {max(0, len(eksik) - sinir)}")

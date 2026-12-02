"""Oynatma listesi yardımcıları.

python3 tools/playlists.py add <anahtar> <video_id> [<video_id> ...]   -> listeye ekler (liste yoksa oluşturur), tekrarı engeller
python3 tools/playlists.py show                                         -> listeleri ve video sayılarını gösterir
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_api as Y

CFG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config", "playlists.json")


def load():
    return json.load(open(CFG))


def save(c):
    json.dump(c, open(CFG, "w"), ensure_ascii=False, indent=1)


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


if __name__ == "__main__":
    if sys.argv[1] == "add":
        add(sys.argv[2], sys.argv[3:])
    elif sys.argv[1] == "show":
        for k, v in load().items():
            if not k.startswith("_"):
                n = len(Y.playlist_video_ids(v["id"])) if v.get("id") else 0
                print(f"{k:14} {n:3} video  {v['id'] or '(henüz yok)':36} {v['title']}")

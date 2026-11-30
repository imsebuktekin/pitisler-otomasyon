"""Şarkı kütüphanesi: yeni şarkıyı ekler, var olanı bölüme kopyalar, listeler. (Kredi tasarrufu: şarkılar tekrar kullanılır.)

python3 tools/song_library.py list
python3 tools/song_library.py use <slug> episodes/<tarih> [hedef_ad.mp3]   -> şarkıyı (ve kelime zamanlarını) bölüme kopyalar, sözleri yazdırır
python3 tools/song_library.py add <slug> "<Başlık>" "<tema1,tema2>" episodes/<tarih>/audio/song.mp3 "<söz1|söz2|...>"
"""
import json, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(ROOT, "assets", "songs")
IDX = os.path.join(LIB, "index.json")


def load():
    return json.load(open(IDX)) if os.path.exists(IDX) else []


def save(items):
    json.dump(items, open(IDX, "w"), ensure_ascii=False, indent=1)


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))


def main():
    cmd = sys.argv[1]
    items = load()
    if cmd == "list":
        for it in items:
            print(f"{it['slug']:28} {it['duration']:5.0f} sn  kullanım:{it.get('uses', 0):2}  son:{it.get('last_used', '-'):10}  tema: {', '.join(it['themes'])}  | {it['title']}")
    elif cmd == "use":
        slug, ep_dir = sys.argv[2], sys.argv[3].rstrip("/")
        name = sys.argv[4] if len(sys.argv) > 4 else "song.mp3"
        it = next(x for x in items if x["slug"] == slug)
        os.makedirs(os.path.join(ep_dir, "audio"), exist_ok=True)
        shutil.copy(os.path.join(LIB, slug + ".mp3"), os.path.join(ep_dir, "audio", name))
        w = os.path.join(LIB, slug + ".words.json")
        if os.path.exists(w):
            shutil.copy(w, os.path.join(ep_dir, "audio", os.path.splitext(name)[0] + ".words.json"))
        it["uses"] = it.get("uses", 0) + 1
        it["last_used"] = os.path.basename(ep_dir)
        save(items)
        print(json.dumps({"audio": name, "lyrics": it["lyrics"], "title": it["title"]}, ensure_ascii=False, indent=1))
    elif cmd == "add":
        slug, title, themes, src, lyrics = sys.argv[2:7]
        shutil.copy(src, os.path.join(LIB, slug + ".mp3"))
        w = os.path.splitext(src)[0] + ".words.json"
        if os.path.exists(w):
            shutil.copy(w, os.path.join(LIB, slug + ".words.json"))
        items = [x for x in items if x["slug"] != slug] + [{"slug": slug, "title": title, "themes": [t.strip() for t in themes.split(",")],
                 "lyrics": [l.strip() for l in lyrics.split("|")], "duration": round(dur(src), 1), "uses": 1,
                 "last_used": os.path.basename(os.path.dirname(os.path.dirname(src)))}]
        save(items)
        print("Kütüphaneye eklendi:", slug)


if __name__ == "__main__":
    main()

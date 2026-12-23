"""Kanal videolarının izlenme sayılarını config/video_stats.json dosyasına yazar.

Cumartesi derlemesi haftanın iki masalıdır: salı, çarşamba (kullanıcı, 2026-12-18); izlenme sayıları raporlama ve acil mod için tutulur.
GitHub Actions'ta .github/workflows/stats.yml ile çalışır (gizli değerler: YT_*).
"""
import datetime as dt, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
import youtube_api as Y

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "config", "video_stats.json")


def episode_ids():
    ids = {}
    ep = os.path.join(ROOT, "episodes")
    for d in sorted(os.listdir(ep)):
        p = os.path.join(ep, d, "published.json")
        if os.path.exists(p):
            for k, v in json.load(open(p)).items():
                if isinstance(v, str) and len(v) == 11:
                    ids[v] = (d, k)
    return ids


def fetch(ids):
    tok, out = Y.access_token(), {}
    ids = list(ids)
    for i in range(0, len(ids), 50):
        _, r = Y._req("GET", Y.API + "/videos?part=statistics&id=" + ",".join(ids[i:i + 50]), tok)
        for it in r.get("items", []):
            out[it["id"]] = (int(it["statistics"].get("viewCount", 0)), int(it["statistics"].get("likeCount", 0)))
    return out


def main():
    ids = episode_ids()
    views = fetch(ids)
    data = {"updated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "videos": {v: {"date": ids[v][0], "kind": ids[v][1], "views": n[0], "likes": n[1]} for v, n in sorted(views.items(), key=lambda x: ids[x[0]])}}
    # Ölçüm geçmişi: videolar aynı yaşta karşılaştırılsın (tools/seri_karsilastir.py); her video için ilk 45 gün tutulur
    eski = json.load(open(OUT)).get("videos", {}) if os.path.exists(OUT) else {}
    bugun = dt.date.today()
    for v, x in data["videos"].items():
        x["gecmis"] = dict(eski.get(v, {}).get("gecmis", {}))
        if (bugun - dt.date.fromisoformat(x["date"])).days <= 45:
            x["gecmis"][bugun.isoformat()] = x["views"]
    json.dump(data, open(OUT, "w"), ensure_ascii=False, indent=1)
    import kadro; kadro.main()   # aile / hayvan dengesi
    print(f"{len(views)} video yazıldı → {OUT}")


if __name__ == "__main__":
    main()

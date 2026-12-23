"""Aile / hayvan dengesi (kullanıcı, 2026-12-23): hafta içinde ikisi dengeli kullanılır, daha çok beğenilen tarafa ağırlık verilir.

python3 tools/kadro.py  -> son yayınların beğeni oranını karşılaştırır, bu haftanın ağırlığını yazar (config/kadro.json).
Bölümün kadrosu source.py'deki EP["kadro"] ("aile", "hayvan" ya da "karma") alanından, yoksa sahnedeki 3B oyunculardan bulunur.
Yalnız 3B aile döneminin (24 Aralık 2026 ve sonrası) bölümleri sayılır; pazar derlemesi sayılmaz.
"""
import datetime as dt, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAS, EN_AZ, AILE = "2026-12-24", 3, {k + m for k in ("@anne3", "@baba3", "@ada3", "@uras3") for m in ("", "_kis", "_bahar")}
oku = lambda p, v=None: json.load(open(p)) if os.path.exists(p) else v

def kadro(ep):
    if ep.get("kadro"): return ep["kadro"]
    K3 = oku(os.path.join(ROOT, "assets/sprites3d/katalog.json"), {}); emo = {e: k for k, v in K3.items() for e in v.get("emoji", [])}; a = h = 0
    for ch in ep.get("chapters", []):
        for sc in ch["scenes"]:
            n = len(sc.get("lines", []))
            for o in (sc.get("show") or {}).get("actors") or []:
                e = o.get("e", ""); k = emo.get(e.replace("\uFE0F", ""), e.lstrip("@"))
                if e in AILE: a += n
                elif K3.get(k, {}).get("tur") == "hayvan": h += n
    return "aile" if a > 2 * h and a else "hayvan" if h > 2 * a and h else "karma"

def main():
    st = oku(os.path.join(ROOT, "config/video_stats.json"), {"videos": {}})["videos"]; T = {k: dict(video=0, izlenme=0, begeni=0) for k in ("aile", "hayvan", "karma")}
    for v in st.values():
        if v["date"] < BAS or v["kind"] != "long" or "likes" not in v or dt.date.fromisoformat(v["date"][:10]).weekday() == 6: continue
        t = T[kadro(oku(os.path.join(ROOT, "episodes", v["date"], "episode.json"), {}))]; t["video"] += 1; t["izlenme"] += v["views"]; t["begeni"] += v["likes"]
    oran = {k: 100 * (t["begeni"] + 1) / (t["izlenme"] + 50) for k, t in T.items()}   # küçük sayılar tek başına karar vermesin
    A, H = T["aile"], T["hayvan"]; pay = 50
    if min(A["video"], H["video"]) >= EN_AZ:
        pay = round(min(70, max(30, 100 * oran["aile"] / (oran["aile"] + oran["hayvan"]))))   # az beğenilen de en az %30 kalır
        neden = f"100 izlenmede beğeni: aile {oran['aile']:.1f}, hayvan {oran['hayvan']:.1f}"
    else: neden = f"karşılaştırma için her taraftan en az {EN_AZ} video gerekir (şimdi aile {A['video']}, hayvan {H['video']}); eşit gidilir"
    json.dump({"aile": pay, "hayvan": 100 - pay, "neden": neden, "tablo": T}, open(os.path.join(ROOT, "config/kadro.json"), "w"), ensure_ascii=False, indent=1)
    print(f"Bu hafta ağırlık: aile %{pay}, hayvan %{100 - pay} ({neden})")

if __name__ == "__main__":
    main()

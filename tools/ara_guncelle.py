"""Eski videoların açıklamasındaki "⏱️ Bölümler" satırlarını Google aramasına benzer cümlelerle değiştirir
(kullanıcı, 2026-12-19). Cümleler config/ara_eski.json'da (bölüm tarihi -> bölüm başlığı -> arama cümlesi).
Yalnızca zaman damgası satırlarının metnini değiştirir; açıklamanın geri kalanına dokunmaz.
Kullanım: python3 tools/ara_guncelle.py [--dene]   (--dene: yalnızca yazdırır, YouTube'a yazmaz)"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_api as Y

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARA = json.load(open(os.path.join(ROOT, "config", "ara_eski.json")))
TS = re.compile(r"^(\d{1,2}:\d{2}(?::\d{2})?) (.+)$")
ACILIS = {"Masal Zamanı"}  # birden çok kaynakta olan açılış başlığı: sonraki satırın kaynağına bakılır


def yeni_satirlar(lines, sources):
    cand = lambda t: [s for s in sources if t in ARA.get(s, {})]
    out, cur = [], None
    for i, (ts, t) in enumerate(lines):
        c = cand(t)
        if len(c) == 1:
            cur = c[0]
            src = cur
        elif len(c) > 1:
            src = None
            if t in ACILIS:  # sonraki tek kaynaklı başlığı bul
                for _, t2 in lines[i + 1:]:
                    c2 = cand(t2)
                    if len(c2) == 1:
                        src = c2[0]; break
            if src is None and cur in c:
                src = cur
            if src is None:
                src = c[-1] if t not in ACILIS else c[0]
            cur = src
        else:
            src = None
        out.append((ts, ARA[src][t] if src else t))
    return out


def main():
    dene = "--dene" in sys.argv
    ed = os.path.join(ROOT, "episodes")
    for d in sorted(os.listdir(ed)):
        pe, pp = os.path.join(ed, d, "episode.json"), os.path.join(ed, d, "published.json")
        if not (os.path.exists(pe) and os.path.exists(pp)):
            continue
        ep, vid = json.load(open(pe)), json.load(open(pp)).get("long")
        if not vid:
            continue
        sources = ep.get("sources") or [d]
        v = Y.get_video(vid)
        if not v:
            print(f"{d} {vid}: video bulunamadı"); continue
        desc = v["snippet"].get("description", "")
        L = desc.split("\n")
        if "⏱️ Bölümler" not in L:
            print(f"{d} {vid}: bölüm listesi yok, atlandı"); continue
        i0 = L.index("⏱️ Bölümler") + 1
        i1 = i0
        while i1 < len(L) and TS.match(L[i1]):
            i1 += 1
        old = [TS.match(l).groups() for l in L[i0:i1]]
        new = yeni_satirlar(old, sources)
        if new == old:
            print(f"{d} {vid}: değişiklik yok"); continue
        L[i0:i1] = [f"{ts} {t}" for ts, t in new]
        print(f"== {d} {vid}")
        for (a, b), (_, c) in zip(old, new):
            print(f"   {a} {b}  ->  {c}" if b != c else f"   {a} {b}  (aynı)")
        if not dene:
            Y.update_description(vid, "\n".join(L))
            print("   güncellendi")


if __name__ == "__main__":
    main()

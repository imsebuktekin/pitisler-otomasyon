"""Pazartesi serilerini aynı yaşta karşılaştırır: her uzun videonun yayından 14 gün sonraki izlenmesi (config/seriler.json, video_stats.json "gecmis").
Kullanım: python3 tools/seri_karsilastir.py [yaş gün, varsayılan 14]"""
import datetime as dt, json, os, statistics as st, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def yasta(v, yas):
    """İzlenmenin yayından `yas` gün sonraki değeri: en yakın ölçüm, en çok 2 gün sapma."""
    g0 = dt.date.fromisoformat(v["date"])
    a = [(abs((dt.date.fromisoformat(d) - g0).days - yas), n) for d, n in v.get("gecmis", {}).items()]
    a = [x for x in a if x[0] <= 2]
    return min(a)[1] if a else None


def main(yas=14):
    S = json.load(open(os.path.join(ROOT, "config", "seriler.json")))
    V = [v for v in json.load(open(os.path.join(ROOT, "config", "video_stats.json")))["videos"].values() if v["kind"] == "long"]
    sonuc = {}
    for ad, gunler in S.items():
        if ad.startswith("_"):
            continue
        n = {v["date"]: yasta(v, yas) for v in V if v["date"] in gunler}
        dolu = [x for x in n.values() if x is not None]
        print(f"{ad}: {len(dolu)}/{len(gunler)} bölüm ölçüldü", n, "ortanca", st.median(dolu) if dolu else "-")
        if len(dolu) == len(gunler):
            sonuc[ad] = st.median(dolu)
    if len(sonuc) < 2:
        print("Karar için erken: iki seride de bütün bölümler", yas, "günlük olmalı.")
        return
    (a, x), (b, y) = sorted(sonuc.items(), key=lambda k: -k[1])[:2]
    print(f"Önde: {a} ({x:.0f}) / {b} ({y:.0f})" + ("; fark %20'den az, BERABERE say: ikisini dönüşümlü sürdür" if x < 1.2 * y else "; bu konudan devam et"))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 14)

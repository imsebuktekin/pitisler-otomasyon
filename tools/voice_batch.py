"""Karakter başına toplu seslendirme.

1) python3 tools/voice_batch.py prompts episodes/<tarih>
   -> her karakter için tek bir metin (replikler arası [long pause]) : build/voice_<kim>.txt
2) Metinleri ElevenLabs ile seslendir, build/voice_<kim>.mp3 olarak kaydet.
3) python3 tools/voice_batch.py split episodes/<tarih>
   -> sessizliklerden bölüp audio/<replik_id>.mp3 dosyalarını yazar.
      Replik sayısı tutmazsa o karakteri raporlar (tek tek üretilmesi gerekir).
"""
import json, os, re, subprocess, sys

SEP = "\n\n[long pause]\n\n"            # eleven_v4 duraksama etiketi
SEP_FLASH = "\n\n<break time=\"1.5s\" />\n\n"  # eleven_flash_v2_5 / multilingual_v2 duraksaması
MAX_CHARS = 1200  # tek çağrıda güvenli uzunluk
MAX_LINES = 10    # az replikli gruplar sessizlikten kusursuz bölünür; ücretli yazıya dökme gerekmez


def load(ep_dir):
    ep = json.load(open(os.path.join(ep_dir, "episode.json")))
    by = {}
    for c in ep["chapters"]:
        for s in c["scenes"]:
            for l in s.get("lines", []):
                if not os.path.exists(os.path.join(ep_dir, "audio", l["id"] + ".mp3")):
                    by.setdefault(l["who"], []).append(l)
    return by


def batches(lines):
    out, cur, n = [], [], 0
    for l in lines:
        if cur and (n + len(l["say"]) > MAX_CHARS or len(cur) >= MAX_LINES):
            out.append(cur); cur, n = [], 0
        cur.append(l); n += len(l["say"]) + len(SEP)
    if cur:
        out.append(cur)
    return out


def prompts(ep_dir):
    b = os.path.join(ep_dir, "build"); os.makedirs(b, exist_ok=True)
    plan, models = {}, {}
    for who, lines in load(ep_dir).items():
        groups = {}
        for l in lines:  # model başına ayrı grup (tasarruf modunda yetişkinler hızlı model)
            groups.setdefault(l.get("model", "eleven_v4"), []).append(l)
        bts = [bt for g in groups.values() for bt in batches(g)]
        for k, bt in enumerate(bts):
            name = f"{who}_{k}"
            sep = SEP if bt[0].get("model", "eleven_v4") == "eleven_v4" else SEP_FLASH
            open(os.path.join(b, f"voice_{name}.txt"), "w").write(sep.join(l["say"] for l in bt))
            plan[name] = [l["id"] for l in bt]
            models[name] = bt[0].get("model", "eleven_v4")
    json.dump(plan, open(os.path.join(b, "voice_plan.json"), "w"), indent=1)
    json.dump(models, open(os.path.join(b, "voice_models.json"), "w"), indent=1)
    for k, v in plan.items():
        print(k, len(v), "replik,", len(open(os.path.join(b, f"voice_{k}.txt")).read()), "karakter, model:", models[k])


def silences(f, noise, d):
    out = subprocess.run(["ffmpeg", "-i", f, "-af", f"silencedetect=noise={noise}dB:d={d}", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return list(zip(st, en))


def align(f, total, ids, ep_dir):
    """Sessizlikleri, metin uzunluğuna göre beklenen replik sınırlarıyla sırayla eşleştirir (dinamik programlama)."""
    ep = json.load(open(os.path.join(ep_dir, "episode.json")))
    txt = {l["id"]: l["text"] for c in ep["chapters"] for s in c["scenes"] for l in s.get("lines", [])}
    w = [len(re.sub(r"[^\wçğıöşüÇĞİÖŞÜ]", "", txt[i])) + 4 for i in ids]
    cand = [g for g in silences(f, -40, 0.25) if g[0] > 0.2 and g[1] < total - 0.2]
    n, m = len(ids) - 1, len(cand)
    if m < n:
        return None
    # beklenen konuşma süresi: toplam - aradaki sessizliklerin tahmini
    gap_est = sorted([e - s for s, e in cand], reverse=True)[:n]
    speech = total - sum(gap_est)
    exp, acc = [], 0.0
    for k in range(n):
        acc += w[k]
        exp.append(speech * acc / sum(w) + sum(gap_est) * (k + 0.5) / n)
    INF = float("inf")
    cost = [[INF] * m for _ in range(n)]
    back = [[-1] * m for _ in range(n)]
    for j in range(m):
        mid = (cand[j][0] + cand[j][1]) / 2
        cost[0][j] = abs(mid - exp[0]) - 3.0 * (cand[j][1] - cand[j][0])
    for k in range(1, n):
        best_prev, best_i = INF, -1
        for j in range(k, m):
            if cost[k - 1][j - 1] < best_prev:
                best_prev, best_i = cost[k - 1][j - 1], j - 1
            mid = (cand[j][0] + cand[j][1]) / 2
            cost[k][j] = best_prev + abs(mid - exp[k]) - 3.0 * (cand[j][1] - cand[j][0])
            back[k][j] = best_i
    j = min(range(m), key=lambda x: cost[n - 1][x])
    if cost[n - 1][j] == INF:
        return None
    pick = []
    for k in range(n - 1, -1, -1):
        pick.append(cand[j]); j = back[k][j]
    pick.reverse()
    # güvenlik: her parça beklenen uzunluğun makul aralığında mı?
    cuts = [0.0] + [(a + e) / 2 for a, e in pick] + [total]
    for k in range(len(ids)):
        d, e = cuts[k + 1] - cuts[k], speech * w[k] / sum(w)
        if d < 0.35 * e or d > 2.6 * e + 2.0:
            print(f"  hizalama şüpheli: {ids[k]} süre {d:.2f} beklenen {e:.2f}")
            return None
    print(f"  hizalama ile bölündü ({len(ids)} replik)")
    return pick


def split(ep_dir):
    b = os.path.join(ep_dir, "build")
    plan = json.load(open(os.path.join(b, "voice_plan.json")))
    os.makedirs(os.path.join(ep_dir, "audio"), exist_ok=True)
    failed = []
    for name, ids in plan.items():
        f = os.path.join(b, f"voice_{name}.mp3")
        if not os.path.exists(f):
            failed.append(name); continue
        total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
        best = None
        for d in [1.1, 1.0, 0.9, 1.2, 0.8, 1.3, 0.75, 1.4, 0.7, 1.5]:
            for noise in [-40, -35, -45]:
                gaps = [g for g in silences(f, noise, d) if g[0] > 0.05 and g[1] < total - 0.05]
                if len(gaps) == len(ids) - 1:
                    best = gaps; break
                # en uzun N-1 boşluğu seç (aradaki kısa duraksamalar elenir)
                if len(gaps) > len(ids) - 1:
                    top = sorted(sorted(gaps, key=lambda g: g[1] - g[0], reverse=True)[:len(ids) - 1])
                    # en kısa seçilen boşluk, elenen en uzun boşluktan belirgin uzun olmalı
                    rest = [g for g in gaps if g not in top]
                    if not rest or min(g[1] - g[0] for g in top) > 1.35 * max(g[1] - g[0] for g in rest):
                        best = top; break
            if best is not None:
                break
        if best is None:
            best = align(f, total, ids, ep_dir)
        if best is None:
            failed.append(name); print(f"{name}: bölünemedi ({len(ids)} replik)"); continue
        cuts = [0.0] + [(a + e) / 2 for a, e in best] + [total]
        for i, lid in enumerate(ids):
            subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", f, "-ss", f"{cuts[i]:.3f}", "-to", f"{cuts[i + 1]:.3f}", "-c:a", "libmp3lame", "-q:a", "2", os.path.join(ep_dir, "audio", lid + ".mp3")])
        print(f"{name}: {len(ids)} replik ayrıldı")
    if failed:
        print("TEK TEK ÜRETİLECEK:", json.dumps({n: plan[n] for n in failed}))
    return failed


if __name__ == "__main__":
    {"prompts": prompts, "split": split}[sys.argv[1]](sys.argv[2].rstrip("/"))

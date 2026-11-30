"""Toplu ses dosyasını, kelime zamanlı yazı dökümüne göre repliklere böler.

Kullanım: python3 tools/split_by_transcript.py episodes/<tarih> <grup_adı> <words.json>
  words.json: [{"text": "...", "start": sn, "end": sn}, ...]  (ElevenLabs Scribe çıktısı)
"""
import difflib, json, os, re, subprocess, sys

TR = str.maketrans("İIÂÎÛ", "iıaiu")


def norm(w):
    w = w.translate(TR).lower()
    w = re.sub(r"[^a-zçğıöşü0-9]", "", w)
    return re.sub(r"(.)\1{2,}", r"\1", w)  # "günaydııın" -> "günaydın" benzeri uzatmaları kısalt


def main(ep_dir, name, words_f):
    ep = json.load(open(os.path.join(ep_dir, "episode.json")))
    txt = {l["id"]: l["text"] for c in ep["chapters"] for s in c["scenes"] for l in s.get("lines", [])}
    ids = json.load(open(os.path.join(ep_dir, "build", "voice_plan.json")))[name]
    raw = json.load(open(words_f))
    raw = raw["words"] if isinstance(raw, dict) else raw
    words = [w for w in raw if w.get("type", "word") == "word" and norm(w["text"])]
    script, owner = [], []
    for k, i in enumerate(ids):
        for w in txt[i].split():
            if norm(w):
                script.append(norm(w)); owner.append(k)
    heard = [norm(w["text"]) for w in words]
    sm = difflib.SequenceMatcher(None, script, heard, autojunk=False)
    first, last = {}, {}
    for a, b, n in sm.get_matching_blocks():
        for x in range(n):
            k = owner[a + x]
            first.setdefault(k, b + x)
            last[k] = b + x
    matched = sum(n for _, _, n in sm.get_matching_blocks())
    print(f"{name}: {matched}/{len(script)} kelime eşleşti, {len(first)}/{len(ids)} replik bulundu")
    if len(first) < len(ids):
        missing = [ids[k] for k in range(len(ids)) if k not in first]
        print("Bulunamayan replikler:", missing)
        return False
    total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                           os.path.join(ep_dir, "build", f"voice_{name}.mp3")]))
    bounds = [0.0]
    for k in range(len(ids) - 1):
        e = words[last[k]]["end"]
        s = words[first[k + 1]]["start"]
        bounds.append((e + s) / 2 if s > e else e)
    bounds.append(total)
    for k, i in enumerate(ids):
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(ep_dir, "build", f"voice_{name}.mp3"),
                               "-ss", f"{bounds[k]:.3f}", "-to", f"{bounds[k + 1]:.3f}", "-c:a", "libmp3lame", "-q:a", "2",
                               os.path.join(ep_dir, "audio", i + ".mp3")])
    print(f"{name}: {len(ids)} replik yazı dökümüne göre ayrıldı")
    return True


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]) else 1)

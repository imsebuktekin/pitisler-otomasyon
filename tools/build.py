"""Bölüm klasöründen zaman çizelgesi ve ses miksajı üretir.

Kullanım: python3 tools/build.py episodes/2026-12-01
Çıktı:    <bölüm>/build/timeline_long.json, mix_long.wav, timeline_short.json, mix_short.wav
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 25
GAP = 0.38          # replikler arası doğal boşluk
CHAPTER_CARD = 2.8  # bölüm başlık kartı
OUTRO = 5.0


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))


def trim(src, dst):
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
                               "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,"
                               "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse",
                               "-ar", "44100", "-ac", "1", dst])
    return dst


SFX = {
    "whoosh": "aevalsrc='0.25*sin(2*PI*(200+900*t)*t)*exp(-3*t)*(1-exp(-30*t))':d=0.7:s=44100",
    "pop": "aevalsrc='0.45*sin(2*PI*(300+2200*t)*t)*exp(-25*t)':d=0.18:s=44100",
    "tick": "aevalsrc='0.35*sin(2*PI*1200*t)*exp(-40*t)':d=0.12:s=44100",
    "ding": "aevalsrc='0.3*(sin(2*PI*1318*t)+0.6*sin(2*PI*1975*t))*exp(-5*t)':d=0.9:s=44100",
}


def mix(clips, sfx, total, out, music_off=(), bg=True):
    """clips: [(dosya, başlangıç, hız)], sfx: [(tür, zaman)]"""
    inputs, filt, labels = [], [], []
    for i, (f, st, tempo) in enumerate(clips):
        inputs += ["-i", f]
        af = f"atempo={tempo}," if tempo != 1 else ""
        filt.append(f"[{i}]{af}aformat=channel_layouts=stereo,adelay={int(st * 1000)}:all=1[c{i}]")
        labels.append(f"[c{i}]")
    n = len(clips)
    for j, (k, st) in enumerate(sfx):
        inputs += ["-f", "lavfi", "-i", SFX[k]]
        filt.append(f"[{n + j}]aformat=channel_layouts=stereo,adelay={int(st * 1000)}:all=1,volume=0.6[s{j}]")
        labels.append(f"[s{j}]")
    bgf = os.path.join(ROOT, "assets/music/bg.mp3")
    if bg and os.path.exists(bgf):
        inputs += ["-stream_loop", "-1", "-i", bgf]
        vol = "volume=0.11"
        for a, b in music_off:
            vol += f",volume=enable='between(t,{a:.2f},{b:.2f})':volume=0"
        filt.append(f"[{n + len(sfx)}]aformat=channel_layouts=stereo,atrim=0:{total},{vol},afade=t=out:st={max(0, total - 2)}:d=2[bg]")
        labels.append("[bg]")
    filt.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0,atrim=0:{total},alimiter=limit=0.95[out]")
    script = os.path.join(os.path.dirname(out), os.path.basename(out) + ".filter")
    open(script, "w").write(";".join(filt))
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex_script", script, "-map", "[out]", "-ar", "44100", "-ac", "2", out])


def scene_lines(ep_dir, scene, t, tempo=1.0):
    """Sahnedeki replikleri t anından itibaren yerleştirir."""
    lines, clips = [], []
    if scene.get("audio"):  # şarkı
        f = os.path.join(ep_dir, "audio", scene["audio"])
        d = dur(f)
        clips.append((f, t, 1.0))
        return [], clips, t + d + 0.4, [(t, t + d)]
    for ln in scene["lines"]:
        src = os.path.join(ep_dir, "audio", ln["id"] + ".mp3")
        f = trim(src, os.path.join(ep_dir, "build", "trim", ln["id"] + ".wav"))
        d = dur(f) / tempo
        lines.append({**ln, "start": round(t, 3), "end": round(t + d, 3)})
        clips.append((f, t, tempo))
        t += d + GAP + float(ln.get("pause", 0))
    return lines, clips, t + 0.5, []


def build_long(ep_dir, ep):
    os.makedirs(os.path.join(ep_dir, "build", "trim"), exist_ok=True)
    segs, clips, sfx, off = [], [], [], []
    jingle = os.path.join(ROOT, "assets/music/jingle.mp3")
    jd = min(dur(jingle), 9.0) if os.path.exists(jingle) else 5.0
    segs.append({"type": "intro", "start": 0, "end": jd, "title": ep.get("intro_title", ep["title"])})
    if os.path.exists(jingle):
        clips.append((jingle, 0, 1.0))
    off.append((0, jd))
    t = jd
    chapters = []
    for ci, ch in enumerate(ep["chapters"]):
        chapters.append({"title": ch["title"], "start": round(t, 2)})
        segs.append({"type": "chapter", "start": t, "end": t + CHAPTER_CARD, "title": ch["title"], "emoji": ch.get("emoji")})
        sfx.append(("whoosh", t + 0.05))
        t += CHAPTER_CARD
        for sc in ch["scenes"]:
            st = t
            lines, cl, t, o = scene_lines(ep_dir, sc, t)
            clips += cl
            off += o
            segs.append({"type": "scene", "start": st, "end": t, "scene": sc, "lines": lines, "chapter": ci})
            show = sc.get("show") or {}
            if show.get("type") in ("items", "count"):
                n = len(show.get("items", [])) or show.get("n", 0)
                for ln in [l for l in lines if l.get("reveal")][:n] or lines[1:n + 1]:
                    sfx.append(("pop", ln["start"]))
            if show.get("type") == "choice":
                ans = next((l for l in lines if l.get("answer")), None)
                if ans:
                    sfx += [("tick", ans["start"] - 2.4 + i * 0.8) for i in range(3)] + [("ding", ans["start"])]
    segs.append({"type": "outro", "start": t, "end": t + OUTRO})
    if os.path.exists(jingle):
        clips.append((jingle, t + 0.3, 1.0))
    off.append((t, t + OUTRO))
    total = round(t + OUTRO, 2)
    out = os.path.join(ep_dir, "build", "mix_long.wav")
    mix(clips, sfx, total, out, off)
    tl = {"mode": "long", "fps": FPS, "duration": total, "audio": out, "segments": segs, "chapters": chapters}
    json.dump(tl, open(os.path.join(ep_dir, "build", "timeline_long.json"), "w"), ensure_ascii=False, indent=1)
    return tl


def build_short(ep_dir, ep):
    sh = ep.get("short")
    if not sh:
        return None
    ch = ep["chapters"][sh["chapter"]]
    scs = [ch["scenes"][i] for i in sh.get("scenes", range(len(ch["scenes"])))]
    t, segs, clips, sfx, off = 0.3, [], [], [], []
    tempo = sh.get("tempo", 1.05)
    for sc in scs:
        st = t
        lines, cl, t, o = scene_lines(ep_dir, sc, t, tempo)
        clips += cl
        off += o
        segs.append({"type": "scene", "start": st, "end": t, "scene": sc, "lines": lines})
        show = sc.get("show") or {}
        if show.get("type") == "choice":
            ans = next((l for l in lines if l.get("answer")), None)
            if ans:
                sfx += [("tick", ans["start"] - 2.4 + i * 0.8) for i in range(3)] + [("ding", ans["start"])]
    segs.append({"type": "outro", "start": t, "end": t + 3.0})
    sfx.append(("ding", t + 0.1))
    total = round(t + 3.0, 2)
    out = os.path.join(ep_dir, "build", "mix_short.wav")
    mix(clips, sfx, total, out, off)
    tl = {"mode": "short", "fps": 30, "duration": total, "audio": out, "segments": segs, "hook": sh["hook"]}
    json.dump(tl, open(os.path.join(ep_dir, "build", "timeline_short.json"), "w"), ensure_ascii=False, indent=1)
    return tl


if __name__ == "__main__":
    ep_dir = sys.argv[1].rstrip("/")
    ep = json.load(open(os.path.join(ep_dir, "episode.json")))
    L = build_long(ep_dir, ep)
    print(f"Uzun video: {L['duration'] / 60:.1f} dk, {len(L['chapters'])} bölüm")
    for c in L["chapters"]:
        print(f"  {int(c['start'] // 60)}:{int(c['start'] % 60):02d} {c['title']}")
    S = build_short(ep_dir, ep)
    if S:
        print(f"Shorts: {S['duration']:.1f} sn")

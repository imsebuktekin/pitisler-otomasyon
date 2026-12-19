"""Binbir Hikaye video kurgusu: görseller + İbrahim anlatımı -> uzun video ve Shorts.

Kullanım: python3 binbirhikaye/tools/make_video.py binbirhikaye/videos/<klasör>
Gerekli dosyalar (klasörde):
  plan.json      : bölümler, görsel zamanlaması, Shorts planı ve altyazılar
  audio/<id>.mp3 : bölüm sesleri, audio/short.mp3
  img/<ad>.png   : 16:9 görseller (gpt-image-2.5-sunburst, kanal stili)
Çıktı: build/long.mp4, build/short.mp4
Görseller yavaş yakınlaşma/kaydırma (Ken Burns) ve yumuşak geçişle gösterilir.
"""
import json, os, subprocess, sys

FPS = 30
GAP = 0.7      # bölümler arası sessizlik (sn)
XF = 0.8       # görsel geçiş süresi (sn)


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def kenburns(img, seconds, out, W, H, k):
    """Tek görselden hareketli klip. Dikeyde (Shorts) görsel yatay olarak kaydırılır."""
    n = int(round(seconds * FPS))
    if H > W:  # 16:9 görseli 9:16 kareye: yüksekliğe ölçekle, yatay kaydır
        sw = int(H * 16 / 9) // 2 * 2
        a, b = (0.15, 0.85) if k % 2 == 0 else (0.85, 0.15)
        x = f"(iw-ow)*({a}+({b}-{a})*n/{max(n - 1, 1)})"
        vf = f"scale={sw}:{H},crop={W}:{H}:{x}:0,setsar=1,fps={FPS}"
    else:
        z0, z1 = (1.0, 1.12) if k % 2 == 0 else (1.12, 1.0)
        z = f"{z0}+({z1}-{z0})*on/{max(n - 1, 1)}"
        px = ["iw/2-(iw/zoom/2)", "iw/2-(iw/zoom/2)+on*0.15", "iw/2-(iw/zoom/2)-on*0.15"][k % 3]
        vf = (f"scale={W * 2}:{H * 2},zoompan=z='{z}':x='{px}':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},setsar=1")
    run(["ffmpeg", "-y", "-loop", "1", "-i", img, "-vf", vf, "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "18", "-pix_fmt", "yuv420p", out])


def assemble(shots, W, H, audio, out, build, tag, ass=None):
    """shots: [(görsel, süre)]; ardışık klipleri xfade ile birleştirir, sesi ekler."""
    clips = []
    for i, (img, d) in enumerate(shots):
        c = os.path.join(build, f"{tag}_{i:02d}.mp4")
        kenburns(img, d + (XF if i < len(shots) - 1 else 0), c, W, H, i)
        clips.append((c, d))
    inputs, fc, prev, t = [], [], "0:v", 0.0
    for c, _ in clips:
        inputs += ["-i", c]
    for i in range(1, len(clips)):
        t += clips[i - 1][1]
        fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={XF}:offset={t:.3f}[v{i}]")
        prev = f"v{i}"
    last = prev
    fc.append(f"[{last}]fade=t=in:st=0:d=0.6,fade=t=out:st={sum(d for _, d in clips) - 1.0:.3f}:d=1.0"
              + (f",ass={ass}" if ass else "") + "[vout]")
    run(["ffmpeg", "-y", *inputs, "-i", audio, "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", f"{len(clips)}:a",
         "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS),
         "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out])


def ass_time(s):
    return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"


def write_ass(caps, path, W, H):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,DejaVu Serif,78,&H00FFFFFF,&H00FFFFFF,&H00100A06,&H96000000,-1,0,0,0,100,100,0,0,1,6,3,2,80,80,560,1
Style: Gold,DejaVu Serif,82,&H0041A4D9,&H0041A4D9,&H00100A06,&H96000000,-1,1,0,0,100,100,0,0,1,6,3,2,80,80,560,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [f"Dialogue: 0,{ass_time(a)},{ass_time(b)},{st},,0,0,0,,{{\\fad(120,120)}}{t}" for a, b, t, st in caps]
    open(path, "w", encoding="utf-8").write(head + "\n".join(lines) + "\n")


def mix_ambience(narr, amb, d, starts, out):
    """İsteğe bağlı ses tasarımı (korku bölümleri): anlatımın altına döngülü ortam sesi ve
    belirli anlara efekt ekler. plan["ambience"] = {"bed": "sfx/x.mp3", "bed_volume": 0.12,
    "hits": [["sfx/y.mp3", "s1", 12.3, 0.8], ...]}  (hit: dosya, bölüm, bölüm içi sn, ses)."""
    L = dur(narr)
    ins = ["-i", narr, "-stream_loop", "-1", "-i", os.path.join(d, amb["bed"])]
    fl = f"[1:a]volume={amb.get('bed_volume', 0.12)},atrim=0:{L:.3f},afade=t=in:d=2,afade=t=out:st={max(L - 3, 0):.3f}:d=3[bed];"
    mix = ["[0:a]", "[bed]"]
    for k, (f, sec, at, vol) in enumerate(amb.get("hits", [])):
        ins += ["-i", os.path.join(d, f)]
        ms = int((starts[sec] + at) * 1000)
        fl += f"[{k + 2}:a]volume={vol},adelay={ms}|{ms}[h{k}];"
        mix.append(f"[h{k}]")
    fl += "".join(mix) + f"amix=inputs={len(mix)}:duration=first:normalize=0[out]"
    run(["ffmpeg", "-y", *ins, "-filter_complex", fl, "-map", "[out]", "-ar", "44100", "-ac", "2", out])


def main():
    d = sys.argv[1].rstrip("/")
    plan = json.load(open(os.path.join(d, "plan.json")))
    build = os.path.join(d, "build"); os.makedirs(build, exist_ok=True)
    img = lambda n: os.path.join(d, "img", n + ".png")

    only_short = "--short-only" in sys.argv  # uzun videoyu yeniden derlemeden yalnızca Shorts
    # --- uzun video: bölüm sesleri araya boşluk koyarak birleştirilir
    shots, parts, chapters, t = [], [], [], 0.0
    starts = {}
    for i, sec in enumerate([] if only_short else plan["sections"]):
        a = os.path.join(d, "audio", sec["id"] + ".mp3")
        L = dur(a)
        span = L + (GAP if i < len(plan["sections"]) - 1 else 1.2)
        chapters.append({"start": round(t, 2), "title": sec["chapter"]})
        starts[sec["id"]] = t
        cuts = sec["images"]  # [[görsel, başlangıç_sn], ...] bölüm içinde
        for j, (name, st) in enumerate(cuts):
            en = cuts[j + 1][1] if j + 1 < len(cuts) else span
            shots.append((img(name), en - st))
        parts.append((a, span))
        t += span
    if not only_short:
        concat = os.path.join(build, "narration.wav")
        fl = "".join(f"[{i}:a]apad=whole_dur={s:.3f}[a{i}];" for i, (_, s) in enumerate(parts))
        ins = sum([["-i", a] for a, _ in parts], [])
        run(["ffmpeg", "-y", *ins, "-filter_complex", fl + "".join(f"[a{i}]" for i in range(len(parts))) + f"concat=n={len(parts)}:v=0:a=1[out]",
             "-map", "[out]", "-ar", "44100", "-ac", "2", concat])
        if "ambience" in plan:
            mixed = os.path.join(build, "narration_mix.wav")
            mix_ambience(concat, plan["ambience"], d, starts, mixed)
            concat = mixed
        assemble(shots, 1920, 1080, concat, os.path.join(build, "long.mp4"), build, "L")
        json.dump(chapters, open(os.path.join(build, "chapters.json"), "w"), ensure_ascii=False, indent=1)
    else:
        chapters = json.load(open(os.path.join(build, "chapters.json")))

    # --- Shorts: dikey, altyazılı (plan'da "short" yoksa atlanır)
    if "short" not in plan:
        print("Uzun:", round(dur(os.path.join(build, "long.mp4")), 1), "sn | Shorts: yok")
        for c in chapters:
            print(f"{int(c['start'] // 60)}:{int(c['start'] % 60):02d} {c['title']}")
        return
    sh = plan["short"]
    a = os.path.join(d, "audio", "short.mp3")
    L = dur(a) + 0.8
    cuts = sh["images"]
    sshots = [(img(n), (cuts[j + 1][1] if j + 1 < len(cuts) else L) - st) for j, (n, st) in enumerate(cuts)]
    ass = os.path.join(build, "short.ass")
    write_ass([(c[0], c[1], c[2], c[3] if len(c) > 3 else "Cap") for c in sh["captions"]], ass, 1080, 1920)
    padded = os.path.join(build, "short.wav")
    run(["ffmpeg", "-y", "-i", a, "-af", f"apad=whole_dur={L:.3f}", "-ar", "44100", "-ac", "2", padded])
    assemble(sshots, 1080, 1920, padded, os.path.join(build, "short.mp4"), build, "S", ass=ass)
    print("Uzun:", round(dur(os.path.join(build, "long.mp4")), 1), "sn | Shorts:", round(dur(os.path.join(build, "short.mp4")), 1), "sn")
    for c in chapters:
        print(f"{int(c['start'] // 60)}:{int(c['start'] % 60):02d} {c['title']}")


if __name__ == "__main__":
    main()

"""Videodaki anlatımın son bölümündeki videoya özgü cümleyi yeni seslendirilmiş parça ile değiştirir.
Kullanım: python3 podcast_splice.py video_klasoru anlatim.wav kesim_sn yeni.mp3 cikti.wav
  [--tempo 0.972] [--gap-at SN --gap 0.5] [--bed sfx/ambiyans.mp3 --bed-vol 0.5]
kesim_sn: son bölümün başından itibaren, değiştirilecek cümleden önceki duraklamanın içi."""
import argparse, json, os, subprocess
ap = argparse.ArgumentParser()
for x in ("dir", "narr", "cut", "fix", "out"): ap.add_argument(x)
ap.add_argument("--tempo", type=float, default=1.0)
ap.add_argument("--gap-at", type=float); ap.add_argument("--gap", type=float, default=0.5)
ap.add_argument("--bed"); ap.add_argument("--bed-vol", type=float, default=0.5)
a = ap.parse_args()
dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
T = json.load(open(os.path.join(a.dir, "build", "chapters.json")))[-1]["start"] + float(a.cut)
L = (dur(a.fix) + (a.gap if a.gap_at is not None else 0)) / a.tempo + 1.2  # yeni kuyruğun süresi
ins = ["-i", a.narr, "-i", a.fix]
fl = f"[0:a]atrim=0:{T:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={T - 0.08:.3f}:d=0.08[h];"
fx = "[1:a]aresample=44100,aformat=channel_layouts=stereo"
if a.gap_at is not None:
    fl += f"{fx},asplit[f1][f2];[f1]atrim=0:{a.gap_at},apad=pad_dur={a.gap}[g1];[f2]atrim=start={a.gap_at},asetpts=PTS-STARTPTS[g2];[g1][g2]concat=n=2:v=0:a=1[fj];"
    fx = "[fj]anull"
fx += (f",atempo={a.tempo}" if a.tempo != 1.0 else "") + f",apad=whole_dur={L:.3f}[t0];"
fl += fx
if a.bed:
    ins += ["-stream_loop", "-1", "-i", os.path.join(a.dir, a.bed)]
    fl += (f"[2:a]aresample=44100,aformat=channel_layouts=stereo,volume={a.bed_vol},atrim=0:{L:.3f},"
           f"afade=t=out:st={L - 2.5:.3f}:d=2.5[bd];[t0][bd]amix=inputs=2:duration=first:normalize=0[t];")
else:
    fl += "[t0]anull[t];"
fl += "[h][t]concat=n=2:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", fl, "-map", "[o]", "-ar", "44100", "-ac", "2", a.out], check=True)
print(a.out, "kesim", round(T, 2), "sn, yeni süre", round(dur(a.out), 1))

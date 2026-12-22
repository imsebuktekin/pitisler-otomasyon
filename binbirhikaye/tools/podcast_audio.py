"""Binbir Hikaye podcast ses dosyası: parçaları birleştirir, Spotify için -14 LUFS'a
iki geçişli loudnorm ile normalize eder, 320 kbps MP3 + ID3 etiketleri + kapak yazar.
Kullanım: python3 podcast_audio.py cikti.mp3 "Başlık" sira_no kapak.jpg parca1 [parca2 ...]"""
import json, subprocess, sys

out, title, track, cover, parts = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5:]
GAP = 0.8  # parçalar arası sessizlik (sn)
ins, fl = [], ""
for i, p in enumerate(parts):
    ins += ["-i", p]
    fl += f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo,apad=pad_dur={GAP if i < len(parts) - 1 else 1.5}[p{i}];"
fl += "".join(f"[p{i}]" for i in range(len(parts))) + f"concat=n={len(parts)}:v=0:a=1,adelay=500|500[c]"
LN = "loudnorm=I=-14:TP=-1.5:LRA=11"
r = subprocess.run(["ffmpeg", "-hide_banner", *ins, "-filter_complex", fl + f";[c]{LN}:print_format=json[o]",
                    "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True)
m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
ln2 = (f"{LN}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
       f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
n = len(parts)
subprocess.run(["ffmpeg", "-y", "-v", "error", *ins, "-i", cover, "-filter_complex",
                fl + f";[c]{ln2},aresample=44100[o];[{n}:v]scale=1400:1400[cv]",
                "-map", "[o]", "-map", "[cv]", "-c:a", "libmp3lame", "-b:a", "320k", "-ar", "44100",
                "-c:v", "mjpeg", "-disposition:v", "attached_pic", "-id3v2_version", "3",
                "-metadata", f"title={title}", "-metadata", "artist=Binbir Hikaye",
                "-metadata", "album=Binbir Hikaye", "-metadata", f"track={track}",
                "-metadata", "genre=Podcast", "-metadata", "language=tur",
                "-metadata:s:v", "title=Album cover", "-metadata:s:v", "comment=Cover (front)", out], check=True)
print(out, "giriş", m["input_i"], "LUFS ->", -14)

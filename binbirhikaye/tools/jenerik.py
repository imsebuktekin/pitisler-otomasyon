"""Videonun başına ve sonuna kanal jeneriğini (lamba logosu + müzik ve zil) ekler.
Kullanım: python3 jenerik.py giris.mp4 cikti.mp4   (açılış 6,5 sn, kapanış 8 sn)"""
import os, subprocess as s, sys
T = os.path.dirname(os.path.abspath(__file__)); M = T + "/../assets/jenerik/muzik.mp3"
g, o = sys.argv[1:3]; A, K = 6.5, 8.0
P = [s.Popen(["node", T + "/jenerik.js", str(d), f"{o}.{i}.mp4"]) for i, d in ((1, A), (2, K))]
assert not any([p.wait() for p in P])
ses = lambda i, d, n: (f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo,apad,atrim=0:{d},aecho=0.9:0.75:180|370|640:0.3|0.22|0.15,"
                       f"volume=2dB,alimiter=limit=0.8:level=0,atrim=0:{d},afade=t=out:st={d-1}:d=1,asetpts=N/SR/TB[{n}];")
s.run(["ffmpeg", "-v", "error", "-y", "-i", f"{o}.1.mp4", "-i", g, "-i", f"{o}.2.mp4", "-i", M, "-i", M, "-filter_complex",
       ses(3, A, "a") + ses(4, K, "c") + "[1:a]aresample=44100,aformat=channel_layouts=stereo[b];[0:v]setsar=1[x];[1:v]setsar=1[y];[2:v]setsar=1[z];"
       "[x][a][y][b][z][c]concat=n=3:v=1:a=1[v][o]", "-map", "[v]", "-map", "[o]", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", o], check=True)
for i in (1, 2): os.remove(f"{o}.{i}.mp4")

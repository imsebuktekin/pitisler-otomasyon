#!/usr/bin/env python3
"""Tek, sabit geri sayım kaydı (kullanıcı, 2027-01-02: "321 bitmeden cevabı veriyor, bazen gecikiyor").
Seslendirme motoru geri sayımı bazen eksik üretiyor; bu yüzden üç sözcük sağlam bir kayıttan kesilip tam 0,8 sn arayla dizilir.
Ekrandaki 3-2-1 ve tık sesi aynı anlara kilitlenir (tools/build.py "sayim"). Kullanım: python3 tools/sayim.py <kaynak.mp3> <cikis.mp3> bas-son bas-son bas-son"""
import subprocess, sys
ADIM, PAY = 0.8, 0.03
src, out, parca = sys.argv[1], sys.argv[2], [tuple(map(float, p.split("-"))) for p in sys.argv[3:6]]
f = "".join(f"[0]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,areverse,afade=t=in:d=0.05,areverse,adelay={int((PAY + i * ADIM) * 1000)}[p{i}];" for i, (a, b) in enumerate(parca))
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", f + "[p0][p1][p2]amix=inputs=3:normalize=0,asetpts=N/SR/TB", "-ar", "44100", "-ac", "1", "-b:a", "160k", out])

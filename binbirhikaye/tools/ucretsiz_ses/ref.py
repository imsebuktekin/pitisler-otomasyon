import librosa,glob,json,numpy as np
from f0 import canli
from concurrent.futures import ThreadPoolExecutor as P
B="/home/user/pitisler-otomasyon/binbirhikaye/"
fs=sorted(glob.glob(B+"videos/2026-12-19*/audio/s*.mp3")+glob.glob(B+"podcast/src/bahe/p*.mp3")+glob.glob(B+"podcast/src/sahmeran/p*.mp3")+glob.glob(B+"podcast/src/ferhat/p*.mp3"))
R=[]
def g(f):
    y,sr=librosa.load(f,sr=16000)
    return [(round(c[0],2),round(c[1]),round(c[2],1),f[len(B):],t) for t in range(0,int(len(y)/sr)-11,5) for c in [canli(y[t*sr:(t+11)*sr],sr)]]
with P(4) as p:
    for x in p.map(g,fs): R+=x
print("ElevenLabs ort. canlilik",np.mean([x[0] for x in R]))
for x in sorted(R)[::-1][:12]: print(x)
o=[canli(*librosa.load(json.load(open(f"out/{i}.json"))[1],sr=16000))[0] for i in range(12)]
print("ilk ornek",np.mean(o),[round(v,1) for v in o]);print("ref",canli(*librosa.load("ref.wav",sr=16000)))

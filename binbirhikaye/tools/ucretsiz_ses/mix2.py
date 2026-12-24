import json,sys,numpy as np,soundfile as sf,subprocess
from metin import S
from f0 import canli
b=int(sys.argv[1]);out=sys.argv[2];HIZ=float(sys.argv[3]) if len(sys.argv)>3 else 0.99  # kanal temposu (~18 harf/sn konuşma), kullanıcı onayladı (24 Aralık 2026)
o=[];sr=24000;tut=[];cl=[]
import parselmouth;from parselmouth.praat import call
def canlandir(y,sr,k=1.15):
    snd=parselmouth.Sound(y,sr);m=call(snd,"To Manipulation",.01,65,320);pt=call(m,"Extract pitch tier")
    if call(pt,"Get number of points")<3: return y
    med=float(np.median([call(pt,"Get value at index",j+1) for j in range(call(pt,"Get number of points"))]))
    call(pt,"Formula",f"{med}*(self/{med})^{k}");call([pt,m],"Replace pitch tier")
    return call(m,"Get resynthesis (overlap-add)").values[0]
G=dict(g=.9,v=1.12,m=1.0,b=1.0)  # gerilim alçak, vurucu güçlü
for i,(bb,d,t,p) in enumerate(S):
    if bb!=b: continue
    y,sr=sf.read(json.load(open(f"out2/{i}.json"))[4]);y=canlandir(y,sr);cl.append(canli(y,sr)[0])
    y=y*(.1*G[d]/np.sqrt((y**2).mean()));n=400;y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n)
    o+=[y,np.zeros(int(p/1.15*HIZ*sr))]
sf.write("m.wav",np.concatenate(o),sr)
subprocess.run(["ffmpeg","-v","error","-y","-i","m.wav","-af",f"aresample=44100,atempo={HIZ},acompressor=threshold=-18dB:ratio=2:attack=15:release=150,loudnorm=I=-18:TP=-2","-ar","44100","-ac","2","-b:a","192k",out],check=True)
print(b,"sure",round(sf.info(out).duration,1) if out.endswith("wav") else "","canlilik",round(np.mean(cl),1))

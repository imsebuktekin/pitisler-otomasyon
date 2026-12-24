import librosa,re,json,numpy as np
from metin import S
def r(f,n):
    y,sr=librosa.load(f,sr=16000);iv=librosa.effects.split(y,top_db=32,frame_length=1024,hop_length=256)
    # 0.18 sn altındaki boşluklar konuşma sayılır
    t=0;e=None
    for a,b in iv:
        if e is not None and (a-e)/sr<.18: t+=(b-e)/sr
        else: t+=(b-a)/sr
        e=b
    return round(n/t,1),round(n/(len(y)/sr),1)
B="/home/user/pitisler-otomasyon/binbirhikaye/videos/2026-12-19-nusaybin-cinleri/"
v=[r(B+f"audio/{q['id']}.mp3",len(re.sub(r"\[.*?\]\s*","",q["text"]))) for q in json.load(open(B+"script.json"))["long"]]
print("Nusaybin (konusma, toplam):",v,np.mean(v,0))
n=sum(len(t)+1 for b,_,t,_ in S if b==1);print("yeni",r("bolum1.wav",n))

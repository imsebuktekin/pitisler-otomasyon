import sys,re,json,os,difflib,torch,torchaudio as ta,librosa,logging,warnings,numpy as np
warnings.filterwarnings("ignore");logging.disable(50)
_l=torch.load
torch.load=lambda *a,**k:_l(*a,**{**k,"map_location":"cpu"})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
from faster_whisper import WhisperModel
from f0 import canli
from metin import S
import copy
torch.set_num_threads(4)
m=C.from_pretrained(device="cpu");W=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=4)
# duyguya göre: örnek kayıt, canlılık, tempo serbestliği
D=dict(g=("refA.wav",.6,.35),v=("refB.wav",.8,.35),m=("refB.wav",.7,.4),b=("refB.wav",.6,.4))
cond={}
for k,(r,e,_) in D.items(): m.prepare_conditionals(r,exaggeration=e);cond[k]=m.conds
num=[("bin sekiz yüz otuz üç","1833 "),("bin sekiz yüz yirmi altı","1826 "),("sekiz yüz","800"),("altmış sekizinci","68"),("altı ekim","6 ekim"),("ikinci mahmud","2 mahmut"),("takvimi vekayi","takvimi vekayi"),("yedi yıl","7 yıl")]
def N(t):
    t=t.replace("İ","i").replace("I","ı").lower().replace("î","i").replace("â","a")
    for a,b in num: t=t.replace(a,b)
    return re.sub(r"\s+"," ",re.sub(r"[^a-zçğıöşü0-9 ]","",t)).strip()
def kirp(y,t,sr):
    iv=librosa.effects.split(y,top_db=38);s0=iv[0][0];e=iv[0][1]
    for a,b in iv[1:]:
        if (a-e)/sr>.25 and (e-s0)/sr>.8*len(t)/18: break
        e=b
    return y[max(0,s0-500):e+1800]

b,d,t,p=S[55];r,e,cf=D[d];m.conds=cond[d]
for n,k in enumerate(["Karakonjolos!","karakoncoloz!","Karakon Coloz!","Karakoncolos adında bir yaratık!"]):
    for seed in (1,2):
        torch.manual_seed(seed);w=m.generate("Zemheri gecelerinde gelir, ve sizi adınızla çağırır. "+k,language_id="tr",exaggeration=e,cfg_weight=cf,temperature=.7)[0].numpy()
        f=f"out2/55d_{n}{seed}.wav";y=kirp(w,"x"*70,m.sr);ta.save(f,torch.tensor(y)[None],m.sr)
        h=" ".join(x.text for x in W.transcribe(librosa.resample(y,orig_sr=m.sr,target_sr=16000),language="tr",beam_size=5)[0]);print("##",k,seed,round(canli(y,m.sr)[0],1),round(len(y)/m.sr,1),h,f,flush=True)

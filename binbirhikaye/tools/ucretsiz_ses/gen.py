import sys,re,json,difflib,torch,torchaudio as ta,librosa,logging,warnings
warnings.filterwarnings("ignore");logging.disable(50)
_l=torch.load
torch.load=lambda *a,**k:_l(*a,**{**k,"map_location":"cpu"})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
from faster_whisper import WhisperModel
torch.set_num_threads(4)
S=json.load(open("s.json"));k,n=int(sys.argv[1]),int(sys.argv[2])
m=C.from_pretrained(device="cpu");W=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
N=lambda t:re.sub(r"[^a-zçğıöşü0-9 ]","",t.replace("İ","i").replace("I","ı").lower().replace("bin sekiz yüz otuz üç","1833"))
for i,(t,p) in enumerate(S):
    if (i!=k if n==0 else i%n!=k): continue
    best=None
    for seed in range(4):
        torch.manual_seed(100+seed)
        w=m.generate(t,language_id="tr",audio_prompt_path="ref.wav",exaggeration=.4,cfg_weight=.3,temperature=.65)
        f=f"out/{i}_{seed}.wav";ta.save(f,w,m.sr)
        h=" ".join(x.text for x in W.transcribe(f,language="tr",beam_size=3)[0])
        r=difflib.SequenceMatcher(None,N(t).split(),N(h).split()).ratio()*.5+difflib.SequenceMatcher(None,N(t),N(h)).ratio()*.5
        d=w.shape[-1]/m.sr
        if best is None or r>best[0]+.005: best=(r,f,h,d)
        if r>.985: break
    json.dump(best,open(f"out/{i}.json","w"));print(i,round(best[0],2),round(len(t)/best[3],1),best[2],flush=True)

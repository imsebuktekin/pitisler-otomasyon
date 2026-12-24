import sys,time,torch,torchaudio as ta
_l=torch.load
torch.load=lambda *a,**k:_l(*a,**{**k,"map_location":"cpu"})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4)
m=C.from_pretrained(device="cpu")
T=["Yıl bin sekiz yüz otuz üç. Tırnova'da güneş batıyor... ve insanlar kapılarını sürgülüyor. Çünkü haftalardır, karanlık çöktüğünde evlere bir şey giriyor.",
"Sabah kalktıklarında unu yağa, yağı bala karışmış buluyorlar. Yüklükteki yorganlar, yastıklar didiklenmiş, odaya saçılmış.",
"Mezarlar açıldı. Gözleri açıktı. Kan çanağı gibi, kıpkırmızı."]
for i,t in enumerate(T):
    s=time.time();torch.manual_seed(7)
    w=m.generate(t,language_id="tr",audio_prompt_path="ref.wav",exaggeration=.45,cfg_weight=.4,temperature=.7)
    ta.save(f"d{i}.wav",w,m.sr);print(i,w.shape[-1]/m.sr,time.time()-s,flush=True)

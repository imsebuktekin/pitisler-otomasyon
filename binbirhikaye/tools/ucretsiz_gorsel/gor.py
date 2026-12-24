import sys,os,time,torch,gc
from PIL import Image
from diffusers import Flux2KleinPipeline
from sahneler import P,STIL,OLCU
torch.set_num_threads(4);T=torch.bfloat16;V="/home/user/pitisler-otomasyon/binbirhikaye/videos/"
W,H=1024,576
if sys.argv[1]=="metin":
    p=Flux2KleinPipeline.from_pretrained("m",transformer=None,vae=None,torch_dtype=T)
    with torch.no_grad():
        E={k:p.encode_prompt(prompt=s+" "+STIL)[0] for k,(r,s) in P.items() if not sys.argv[2:] or k in sys.argv[2:]}
    torch.save(E,"E2.pt" if sys.argv[2:] else "E.pt");print("metin tamam",len(E))
else:
    E={**torch.load("E.pt"),**torch.load("E2.pt")};p=Flux2KleinPipeline.from_pretrained("m",text_encoder=None,tokenizer=None,torch_dtype=T);p.set_progress_bar_config(disable=True)
    os.makedirs("o",exist_ok=True);ref=sys.argv[1]=="ref";tohum=int(sys.argv[2])
    for k in (sys.argv[3:] or P):
        f=f"o/{k}_{'r' if ref else 'n'}{tohum}.png"
        if os.path.exists(f): continue
        t=time.time();a=dict(image=Image.open(V+P[k][0]+".png").convert("RGB").resize((512,288))) if ref else {}
        with torch.no_grad(): im=p(prompt_embeds=E[k],width=OLCU.get(k,(W,H))[0],height=OLCU.get(k,(W,H))[1],num_inference_steps=4,generator=torch.Generator().manual_seed(tohum),**a).images[0]
        im.save(f);print(k,round(time.time()-t),flush=True)

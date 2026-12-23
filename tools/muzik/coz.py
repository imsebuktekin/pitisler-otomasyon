import sys,os,time,torch,soundfile as sf
torch.set_num_threads(4)
from diffusers import AutoencoderOobleck
R=os.path.dirname(os.path.abspath(__file__))
v=AutoencoderOobleck.from_pretrained(R+"/repo/checkpoints/vae").eval()
C,O=384,32
for ad in sys.argv[1:]:
    t=time.time();z=torch.load(f"{R}/cikti/{ad}.pt");n=z.shape[-1];o=[];h=1920
    with torch.inference_mode():
        for a in range(0,n,C-2*O):
            b=min(n,a+C-2*O);s=max(0,a-O);w=v.decode(z[...,s:min(n,b+O)]).sample;o.append(w[...,(a-s)*h:(a-s)*h+(b-a)*h].clone())
    x=torch.cat(o,-1)[0];x=x/x.abs().max()*.89;sf.write(f"{R}/cikti/{ad}.flac",x.T.numpy(),48000);print(ad,x.shape[-1]/48000,round(time.time()-t),flush=True)

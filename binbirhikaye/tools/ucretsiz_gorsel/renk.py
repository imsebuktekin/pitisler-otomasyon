import sys,glob,numpy as np
from PIL import Image,ImageFilter
from skimage import color
V="/home/user/pitisler-otomasyon/binbirhikaye/videos/"
def st(f):
    a=color.rgb2lab(np.asarray(Image.open(f).convert("RGB").resize((512,288)))/255.);return a
R=[st(f) for f in glob.glob(V+"2026-12-19*/img/h*.png")]
Q=np.linspace(0,100,101)
RL=np.mean([np.percentile(a[...,0],Q) for a in R],0)
def split(a):  # gölge/ışık için ayrı renk ortalaması
    L=a[...,0].ravel();o=[]
    for lo,hi in((0,15),(15,35),(35,60),(60,101)):
        m=(L>=lo)&(L<hi);o.append(a.reshape(-1,3)[m,1:].mean(0) if m.sum()>200 else [np.nan]*2)
    return np.array(o)
RC=np.nanmean([split(a) for a in R],0)
def renk(im,g=.65):
    a=color.rgb2lab(np.asarray(im.convert("RGB"))/255.);L=a[...,0]
    L2=np.interp(L,np.maximum.accumulate(np.percentile(L,Q)+np.arange(101)*1e-6),RL)
    c=split(a);d=np.where(np.isnan(c),0,RC-np.nan_to_num(c));x=[7,25,47,80]
    for k in(0,1): a[...,k+1]+=g*np.interp(L,x,d[:,k])
    a[...,0]=(1-g)*L+g*L2
    return Image.fromarray((np.clip(color.lab2rgb(a),0,1)*255).astype("uint8"))
if __name__=="__main__":
    for f in sys.argv[1:]: renk(Image.open(f)).save(f.replace("o/","r/"))

import glob,re
from PIL import Image,ImageFilter,ImageDraw
D="/home/user/pitisler-otomasyon/binbirhikaye/videos/2026-12-24-cadi-avcisi/img/"
sec={}
for f in sorted(glob.glob("r/*_n[345].png")+["r/shorts_kapak_n6.png"],key=lambda f:f[-5]): sec[re.sub(r"_n\d.png","",f[2:])]=f
for k,f in sec.items():
    im=Image.open(f).convert("RGB");W,H=im.size
    if k=="c13_tahta":
        # kenarlı şapkayı aynı siluet renginde sarığa çevir
        m=Image.new("L",(480,320),0);d=ImageDraw.Draw(m);d.ellipse((148,80,336,178),fill=255);d.ellipse((190,58,290,120),fill=255)
        m=m.resize((120,80),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6));im.paste((24,42,50),(440,100),m)
    if k in("c01_kasaba","c12_pazarlik","c32_karakoncolos"): im=im.crop((int(W*.035),0,int(W*.965),int(H*.93)))
    if k=="shorts_kapak":
        im.crop((0,335,576,911)).resize((1400,1400),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2)).save(D+"podcast_kapak.png")
        im.resize((1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.8,60,2)).save(D+k+".png");continue
    im.resize((1280,720),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,60,2)).save(D+k+".png")
print(len(sec))
Image.open(D+"c13_tahta.png").crop((500,80,800,330)).resize((900,750)).save("t.png")

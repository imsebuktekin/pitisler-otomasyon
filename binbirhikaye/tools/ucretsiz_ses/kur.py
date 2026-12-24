# Bölüm seslerini ve plan.json'u kurar: cümle başlangıçları ölçülür, görseller cümleye bağlanır.
import json,re,subprocess,numpy as np,soundfile as sf,sys
from metin import S
D="/home/user/pitisler-otomasyon/binbirhikaye/videos/2026-12-24-cadi-avcisi/";HIZ=.99
G={1:{0:"c01_kasaba",1:"c02_kapi",2:"c03_kiler",3:"c04_yorgan",4:"c05_comlek",5:"c06_agirlik",7:"kapak2",8:"c07_gazete"},
2:{0:"c01_kasaba",1:"c08_kacis",2:"c09_meclis",4:"c10_hortlak",5:"c11_nikola",6:"c12_pazarlik",7:"c13_tahta"},
3:{0:"c14_yuruyus",1:"c15_cevirme",3:"c16_iki_mezar",5:"c17_yeniceri",7:"c25_kisla",8:"c18_kazma"},
4:{0:"c19_acilan",2:"c20_gozler",3:"c11_nikola",4:"c21_kazan",6:"kapak1",7:"c09_meclis",8:"c22_ates",9:"c23_naip"},
5:{0:"c24_matbaa",1:"c07_gazete",2:"c26_padisah",3:"c25_kisla",4:"c27_tarihci",5:"kapak3",6:"c27_tarihci",8:"c01_kasaba",9:"c28_edirne",10:"c29_bilim",12:"c30_bos_sokak"},
6:{0:"c30_bos_sokak",1:"c31_kulkedi",2:"c07_gazete",3:"c22_ates",4:"c32_karakoncolos",6:"c02_kapi"},
7:{0:"c07_gazete",1:"c11_nikola",2:"c15_cevirme",3:"c19_acilan",4:"c22_ates"}}
B=["Osmanlı'da cadı ne demek? Tırnova cadısı olayı nedir?","Cadıcı Nikola kimdir, cadı avcısı ne yapardı?","Osmanlı'da cadı nasıl bulunurdu?","Tırnova'da yeniçeri mezarları neden açıldı?","Takvim-i Vekayi cadı haberini neden yayımladı?","Karakoncolos nedir, Evliya Çelebi ne diyor?"]
ALT=[["Yıl 1833. Osmanlı'nın","RESMÎ GAZETESİ*","bir haber yayımladı:","TIRNOVA'DA CADI TÜREDİ!*"],["Kasaba, 800 kuruşa","bir CADI AVCISI tuttu!*"],["Avcı mezarlıkta bir tahtayı","parmağında çevirdi.","Ve tahta, İKİ YENİÇERİNİN*","mezarına bakarak durdu!"],["Mezarlar açıldı.","GÖZLERİ AÇIKTI!*"],["Peki devlet bu haberi","neden bastı?","Cevabı BİNBİR HİKAYE kanalında!*"]]
plan=dict(sections=[]);tum={}
for b in range(1,8):
    t=0;bas=[];son=[]
    subprocess.run([sys.executable,"mix2.py",str(b),f"b{b}.wav"],check=True)
    for i,(bb,d,c,p) in enumerate(S):
        if bb!=b: continue
        n=sf.info(json.load(open(f"out2/{i}.json"))[4]);L=n.frames/n.samplerate
        bas.append(t/HIZ);son.append((t+L)/HIZ);t+=L+int(p/1.15*HIZ*24000)/24000
    x=sf.info(f"b{b}.wav").duration;assert abs(x-t/HIZ)<.3,(b,x,t/HIZ)
    ad="short" if b==7 else f"s{b}"
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"b{b}.wav","-af","volume=4dB,alimiter=limit=0.84:level=false","-b:a","192k",f"{D}audio/{ad}.mp3"],check=True)
    im=[[g,round(max(bas[k]-.35,0),2) if k else 0] for k,g in G[b].items()]
    if b<7: plan["sections"].append(dict(id=ad,chapter=B[b-1],images=im))
    else:
        cap=[]
        for k,pc in enumerate(ALT):
            w=[len(q)+3 for q in pc];u=bas[k]
            for q,ww in zip(pc,w):
                e=u+(son[k]-bas[k])*ww/sum(w);cap.append([round(u,2),round(e-.03,2),q.rstrip("*")]+(["Gold"] if q[-1]=="*" else []));u=e
        plan["short"]=dict(images=im,captions=cap)
    tum[ad]=bas
plan["ambience"]=dict(bed="sfx/ambiyans.mp3",bed_volume=.6,hits=[["sfx/kapi.mp3","s1",round(tum["s1"][2]-1.6,2),.7]])
json.dump(plan,open(D+"plan.json","w"),ensure_ascii=False,indent=1)

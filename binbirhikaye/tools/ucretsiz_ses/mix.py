import json,numpy as np,librosa,soundfile as sf
S=json.load(open("s.json"));o=[]
for i,(t,p) in enumerate(S):
    f=json.load(open(f"out/{i}.json"))[1]
    if i==0: f="out/0_2.wav"
    y,sr=librosa.load(f,sr=24000);iv=librosa.effects.split(y,top_db=38)
    print(i,round(len(y)/sr,2),[(round(a/sr,2),round(b/sr,2)) for a,b in iv])
    L=[iv[0]];s0=iv[0][0]
    for a in iv[1:]:
        if (a[0]-L[-1][1])/sr>.25 and (L[-1][1]-s0)/sr>.8*len(t.replace("bin sekiz yüz otuz üç","binsekizotuz"))/17: break
        L.append(a)
    print("   son",round(L[-1][1]/sr,2));y=y[max(0,s0-600):L[-1][1]+1900];y=y*(.1/np.sqrt((y**2).mean()))
    n=480;y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n)
    o+=[y,np.zeros(int(p*sr))]
sf.write("ham.wav",np.concatenate(o),sr)

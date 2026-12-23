import soundfile as sf,numpy as np,sys,subprocess
from scipy.signal import resample_poly
BPM=dict(ogretici=118,masal=112,yaratici=124,y1=108,y2=116)
for a in sys.argv[1:]:
    x,sr=sf.read(f"cikti/{a}.flac");m=x.mean(1);w=m[:len(m)//4800*4800].reshape(-1,4800);r=20*np.log10(np.sqrt((w**2).mean(1))+1e-6);md=np.median(r)
    sm=np.array([np.sqrt(np.mean(10**(r[i:i+20]/10))) for i in range(len(r)-20)]);ok=np.where(20*np.log10(sm)>md-5)[0];s0,s1=ok[0]/10,(ok[-1]+20)/10
    F=2.0;olc=240/BPM[a.split("_")[0]]
    y=np.log1p(30*np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(m,2048)[::960]*np.hanning(2048)))[:,:300]);y=(y-y.mean(1,keepdims=True))/(y.std(1,keepdims=True)+1e-6);fr=50
    best=(-9,)
    for s in np.arange(s0,s0+12,.1):
        A=y[int(s*fr):int((s+F)*fr)]
        for n in range(int((s1-F-s)//olc),23,-1):
            for d in(-.04,-.02,0,.02,.04):
                e=s+n*olc+d;B=y[int(e*fr):int(e*fr)+len(A)]
                if len(B)==len(A):
                    k=(A*B).mean()+.004*n
                    if k>best[0]:best=(k,s,e,n)
    k,s,e,n=best;i,j,f=int(s*sr),int(e*sr),int(F*sr);t=np.linspace(0,np.pi/2,f)[:,None];o=x[i:j].copy();o[:f]=x[i:i+f]*np.sin(t)+x[j:j+f]*np.cos(t)
    sf.write(f"cikti/{a}_d.wav",o,sr);subprocess.run(["ffmpeg","-v","error","-y","-i",f"cikti/{a}_d.wav","-af","loudnorm=I=-15:TP=-1:LRA=9,aresample=44100","-c:a","libvorbis","-q:a","6",f"cikti/bg_{a}.ogg"],check=True)
    print(a,"govde",s0,s1,"dongu",round(s,1),round(e,1),n,"olcu benzerlik",round(k-.004*n,2),flush=True)

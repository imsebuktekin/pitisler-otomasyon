import librosa,numpy as np
def canli(y,sr):
    if sr!=16000: y=librosa.resample(y,orig_sr=sr,target_sr=16000)
    f=librosa.yin(y,fmin=65,fmax=320,sr=16000,frame_length=1024,hop_length=256)
    r=librosa.feature.rms(y=y,frame_length=1024,hop_length=256)[0][:len(f)]
    v=r>r.max()*.12; f=f[:len(v)][v]; s=12*np.log2(f/np.median(f)); s=s[abs(s)<9]
    return float(np.percentile(s,90)-np.percentile(s,10)), float(np.median(f)), float(20*np.log10(r[v]+1e-9).std())

"""Videonun başına kanal açılışı, sonuna abone kapanışı ekler (sesli).
Kullanım: python3 jenerik.py giris.mp4 cikti.mp4"""
import os,subprocess as s,sys
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));J=K+"/assets/jenerik/";F=K+"/podcast/src/fix/"
def kart(ad,ses,sure,out,ters):
    n=int(sure*30);z=f"1.12-0.12*on/{n}" if ters else f"1+0.12*on/{n}"
    s.run(["ffmpeg","-v","error","-y","-i",J+"zemin.png","-loop","1","-t",str(sure),"-i",J+ad+".png","-i",F+ses,"-stream_loop","-1","-i",J+"ambiyans.mp3","-filter_complex",
    f"[0:v]scale=3840:2160,zoompan=z='{z}':x='(iw-iw/zoom)*.8':y='(ih-ih/zoom)/2':d={n}:s=1920x1080:fps=30,format=yuv420p[b];[1:v]fps=30,format=rgba,fade=in:st=0.5:d=0.9:alpha=1[y];"
    f"[b][y]overlay=0:0,fade=in:d=0.6,fade=out:st={sure-.7}:d=0.7,setsar=1,format=yuv420p[v];"
    f"[2:a]aresample=44100,aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.5,aresample=44100,adelay=700|700,apad[a];[3:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.6[m];"
    f"[a][m]amix=2:duration=shortest:normalize=0,atrim=0:{sure},afade=in:d=0.6,afade=out:st={sure-.9}:d=0.9[o]",
    "-map","[v]","-map","[o]","-t",str(sure),"-c:v","libx264","-preset","fast","-crf","16","-c:a","pcm_s16le",out],check=True)
if __name__=="__main__":
    g,o=sys.argv[1:3];kart("acilis","giris.mp3",6.5,o+".1.mov",False);kart("kapanis","kapanis.mp3",8.5,o+".2.mov",True)
    s.run(["ffmpeg","-v","error","-y","-i",o+".1.mov","-i",g,"-i",o+".2.mov","-filter_complex","[1:v]setsar=1[v];[1:a]aresample=44100,aformat=channel_layouts=stereo[a];[0:v][0:a][v][a][2:v][2:a]concat=n=3:v=1:a=1[x][y]",
    "-map","[x]","-map","[y]","-c:v","libx264","-preset","fast","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",o],check=True)
    os.remove(o+".1.mov");os.remove(o+".2.mov")

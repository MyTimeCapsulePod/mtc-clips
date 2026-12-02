"""assemble2: like assemble.py but ALSO keeps the other speaker's laughs/sounds (energy-gated, boosted).
usage: assemble2.py NAME START END [cut_a-cut_b ...]"""
import json, subprocess, sys, numpy as np
W="/tmp/claude-0/work/dig29/"
name=sys.argv[1]; A=float(sys.argv[2]); B=float(sys.argv[3])
S=json.load(open(W+"stuart.words.json"))
def load(f,sr=48000):
    r=subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(sr),"-"],capture_output=True).stdout
    return np.frombuffer(r,dtype=np.float32).copy()
SR=48000
def bursts(x,lo,hi,thr_db,minlen,pad):
    h=SR//20; i0=int(lo*SR)//h; i1=int(hi*SR)//h
    out=[];cur=None
    for i in range(i0,i1):
        seg=x[i*h:(i+1)*h]
        db=20*np.log10(np.sqrt((seg**2).mean())+1e-9) if len(seg) else -180
        t=i*h/SR
        if db>thr_db:
            if cur is None: cur=[t,t+0.05]
            else: cur[1]=t+0.05
        elif cur is not None and t-cur[1]>0.25:  # bridge short dips
            out.append(cur);cur=None
    if cur: out.append(cur)
    return [[a-pad,b+pad] for a,b in out if b-a>=minlen]
mk=load(W+"mike.m4a"); st=load(W+"stuart.m4a")
LO,HI=A-3,B+3
mwin=bursts(mk,A-0.2,B+0.7,-68,0.12,0.15)
swin=[[a-0.22,b+0.18] for a,b,w in S if A-0.05<=a and b<=B+0.35 and a<B]
swin+=bursts(st,A-0.2,B+0.7,-55,0.12,0.12)
def merge(ws,gap):
    ws=sorted([list(w) for w in ws]);out=[]
    for s,e in ws:
        if out and s-out[-1][1]<gap: out[-1][1]=max(out[-1][1],e)
        else: out.append([s,e])
    return out
swin=merge(swin,0.05); mwin=merge(mwin,0.05)
win=merge(swin+mwin,0.9)
win[0][0]=A-0.18
TAIL=0.6
win[-1][1]=B+TAIL
cuts=[tuple(map(float,a.split("-"))) for a in sys.argv[4:]]
def sub(ws):
    for cs,ce in cuts:
        new=[]
        for s,e in ws:
            if ce<=s or cs>=e: new.append([s,e]); continue
            if cs>s: new.append([s,cs])
            if ce<e: new.append([ce,e])
        ws=new
    return ws
win=sub(win)
print(len(win),"segments total %.1fs"%sum(e-s for s,e in win))
for s,e in win: print(f"  {s:.2f}-{e:.2f}")
print("mike windows:",[(round(a,2),round(b,2)) for a,b in mwin])
# gate windows, clipped to end of last Stuart word
sg=sub(swin); mg=sub(mwin)
for g in (sg,mg):
    g[:]=[[s,min(e,B+0.12)] for s,e in g if s<B+0.12]
def gate_expr(ws):
    return "+".join(f"between(t,{s-LO:.3f},{e-LO:.3f})" for s,e in ws)
# Mike: per-burst gain to a target level in numpy (no gating noise)
mp=np.zeros_like(mk)
for s,e in mg:
    a,b=max(int(s*SR),0),int(e*SR); seg=mk[a:b]
    if len(seg)<10: continue
    rms=np.sqrt((seg**2).mean())+1e-9
    tgt=10**(-26/20)   # louder than before so laughs are heard; Stuart sits at -18 LUFS
    g=min(tgt/rms,10**(38/20))
    f=np.ones(len(seg)); k=min(int(0.03*SR),len(seg)//2); f[:k]=np.linspace(0,1,k); f[-k:]=np.linspace(1,0,k)
    mp[a:b]=np.tanh(seg*g*f*1.0)
import wave
def wr(fn,x):
    w=wave.open(fn,"wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());w.close()
wr(W+name+"_mike_proc.wav",mp)
n=len(win)
fc=f"[0:a]atrim={LO}:{HI},asetpts=PTS-STARTPTS,volume=enable='not({gate_expr(sg)})':volume=0,loudnorm=I=-18:TP=-2:LRA=9[g];"
fc+=f"[1:a]atrim={LO}:{HI},asetpts=PTS-STARTPTS[m];"
fc+="[g][m]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.89[mx];"
fc+=f"[mx]asplit={n}"+"".join(f"[g{i}]" for i in range(n))+";"
for i,(s,e) in enumerate(win):
    fc+=f"[g{i}]atrim={s-LO:.3f}:{e-LO:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.03,afade=t=out:st={max(e-s-0.03,0):.3f}:d=0.03[x{i}];"
fc+="".join(f"[x{i}]" for i in range(n))+f"concat=n={n}:v=0:a=1[o]"
subprocess.run(["ffmpeg","-y","-v","error","-i",W+"stuart.m4a","-i",W+name+"_mike_proc.wav","-filter_complex",fc,"-map","[o]","-ar","48000","-ac","1",W+name+"_mix.wav"],check=True)
vf="".join(f"[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS[v{i}];" for i,(s,e) in enumerate(win))
vf+="".join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1:a=0[v]"
subprocess.run(["ffmpeg","-y","-v","error","-i",W+"video.mp4","-i",W+name+"_mix.wav","-filter_complex",vf,"-map","[v]","-map","1:a","-c:v","libx264","-preset","veryfast","-crf","16","-r","25","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest",W+name+"_assembled.mp4"],check=True)
print("done")

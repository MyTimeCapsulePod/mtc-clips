"""Assemble an active-speaker Dig clip source from per-person tracks (jump-cuts, gated + levelled audio).
usage: assemble.py NAME START END [--mike]   (START/END in recording seconds; END = end of last wanted word)"""
import json, subprocess, sys
W="/tmp/claude-0/work/dig29/"
name=sys.argv[1]; A=float(sys.argv[2]); B=float(sys.argv[3])
S=json.load(open(W+"stuart.words.json"))
words=[(a,b) for a,b,w in S if A-0.05<=a and b<=B+0.35 and a<B]
# windows: pad each word, merge if gap < 0.9
PADS,PADE=0.22,0.18
win=[]
for a,b in words:
    s,e=a-PADS,b+PADE
    if win and s-win[-1][1]<0.9: win[-1][1]=max(win[-1][1],e)
    else: win.append([s,e])
win[0][0]=A-0.18
TAIL=0.6
win[-1][1]=B+TAIL
cuts=[tuple(map(float,a.split("-"))) for a in sys.argv[4:]]
for cs,ce in cuts:
    new=[]
    for s,e in win:
        if ce<=s or cs>=e: new.append([s,e]); continue
        if cs>s: new.append([s,cs])
        if ce<e: new.append([ce,e])
    win=new
print(len(win),"segments", "total %.1fs"%sum(e-s for s,e in win))
for s,e in win: print(f"  {s:.2f}-{e:.2f}")
# gate windows (audio open) - tight on last word so trailing words don't leak
gate=[[s,e] for s,e in win]
gate[-1][1]=B+0.12
lo=win[0][0]-3; hi=win[-1][1]+3
ex="+".join(f"between(t,{s-lo:.3f},{e-lo:.3f})" for s,e in gate)
parts=[]
n=len(win)
fc=f"[0:a]atrim={lo}:{hi},asetpts=PTS-STARTPTS,volume=enable='not({ex})':volume=0,loudnorm=I=-18:TP=-2:LRA=9[g];"
fc+=f"[g]asplit={n}"+"".join(f"[g{i}]" for i in range(n))+";"
for i,(s,e) in enumerate(win):
    fc+=f"[g{i}]atrim={s-lo:.3f}:{e-lo:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.03,afade=t=out:st={max(e-s-0.03,0):.3f}:d=0.03[x{i}];"
fc+="".join(f"[x{i}]" for i in range(n))+f"concat=n={n}:v=0:a=1[o]"
subprocess.run(["ffmpeg","-y","-v","error","-i",W+"stuart.m4a","-filter_complex",fc,"-map","[o]","-ar","48000","-ac","1",W+name+"_mix.wav"],check=True)
vf="".join(f"[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS[v{i}];" for i,(s,e) in enumerate(win))
vf+="".join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1:a=0[v]"
subprocess.run(["ffmpeg","-y","-v","error","-i",W+"video.mp4","-i",W+name+"_mix.wav","-filter_complex",vf,"-map","[v]","-map","1:a","-c:v","libx264","-preset","veryfast","-crf","16","-r","25","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest",W+name+"_assembled.mp4"],check=True)
print("done")

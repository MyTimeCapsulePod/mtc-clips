"""usage: asm.py NAME A B [cut_a-cut_b ...]  (source seconds). Builds NAME_mix.wav and NAME_src.mp4 (full gallery frame + mixed audio)."""
import subprocess, sys, re, numpy as np, wave
SR=48000
name=sys.argv[1]; A=float(sys.argv[2]); B=float(sys.argv[3])
cuts=[tuple(map(float,a.split('-'))) for a in sys.argv[4:]]
mi=np.load('pierre.npy'); mk=np.load('mike.npy')
seg=lambda x:x[int(A*SR):int(B*SR)]
def wr(fn,x):
    w=wave.open(fn,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());w.close()
wr(f'{name}_pierre_raw.wav',seg(mi))
r=subprocess.run(['ffmpeg','-nostats','-i',f'{name}_pierre_raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
gain=-18-I
print('pierre LUFS',I,'gain dB',round(gain,1))
g=10**(gain/20)
mix=seg(mi)*g + seg(mk)*g
# keep list of windows (relative to A), minus cuts
keep=[[0.0,B-A]]
for cs,ce in cuts:
    cs-=A; ce-=A; new=[]
    for s,e in keep:
        if ce<=s or cs>=e: new.append([s,e]); continue
        if cs>s: new.append([s,cs])
        if ce<e: new.append([ce,e])
    keep=new
parts=[];fade=int(0.02*SR)
for s,e in keep:
    x=mix[int(s*SR):int(e*SR)].copy()
    f=min(fade,len(x)//2)
    x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    parts.append(x)
out=np.concatenate(parts)
# soft limiter
out=np.tanh(out*0.9)/np.tanh(0.9)*0.95 if np.abs(out).max()>0.95 else out
wr(f'{name}_mix.wav',out)
print('keep',[(round(s+A,2),round(e+A,2)) for s,e in keep],'dur',round(len(out)/SR,2))
n=len(keep)
vf=''.join(f"[0:v]trim={s+A:.3f}:{e+A:.3f},setpts=PTS-STARTPTS[v{i}];" for i,(s,e) in enumerate(keep))
vf+=''.join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1:a=0[v]"
subprocess.run(['ffmpeg','-y','-v','error','-i','video.mp4','-i',f'{name}_mix.wav','-filter_complex',vf,'-map','[v]','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','16','-r','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',f'{name}_src.mp4'],check=True)
print('built',f'{name}_src.mp4')

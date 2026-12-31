import soundfile as sf,numpy as np,librosa,json
x,sr=sf.read('../theme.wav'); bar=60/112*4; s=int((.07+70*bar-.03)*sr); L=int(32.0*sr)
y=x[s:s+L].copy(); y=np.pad(y,((0,L-len(y)),(0,0))); f=int(.006*sr); y[:f]*=np.linspace(0,1,f)[:,None]
sf.write('mix.wav',y,sr)
S=librosa.feature.melspectrogram(y=librosa.resample(y.mean(1),orig_sr=sr,target_sr=24000),sr=24000,hop_length=800,n_fft=2048,n_mels=30,fmin=60,fmax=7000)
D=np.clip((librosa.power_to_db(S,ref=np.max(S,axis=1,keepdims=True))+34)/34,0,1); json.dump(np.round(D.T,3).tolist(),open('bands.json','w'))
r=[round(float(20*np.log10(np.sqrt((y[i:i+sr//2]**2).mean())+1e-6))) for i in range(0,L-sr//2,sr//2)]; print(r)

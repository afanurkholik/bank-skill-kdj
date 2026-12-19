import numpy as np, json, wave
w=wave.open('/root/work/audio16k.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.0; hop=int(0.05*sr)
n=len(x)//hop; rms=np.array([np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2))+1e-9 for i in range(n)])
db=20*np.log10(rms); thr=np.percentile(db,10)+8
sil=db<thr; gaps=[]; i=0
while i<n:
    if sil[i]:
        j=i
        while j<n and sil[j]: j+=1
        if (j-i)*0.05>=0.35: gaps.append((round(i*0.05,2),round(j*0.05,2)))
        i=j
    else: i+=1
json.dump(gaps,open('/root/work/gaps.json','w')); print(len(gaps), 'thr',round(thr,1)); print(gaps)

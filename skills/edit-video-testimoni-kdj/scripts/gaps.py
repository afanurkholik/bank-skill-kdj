import numpy as np, wave, sys, json
w=wave.open(sys.argv[1]); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=int(0.05*sr)
r=np.array([np.sqrt(np.mean(x[i:i+hop]**2)+1e-12) for i in range(0,len(x)-hop,hop)]); db=20*np.log10(r)
th=np.percentile(db,10)+8; print('th',round(th,1))
sil=db<th; gaps=[]; i=0
while i<len(sil):
  if sil[i]:
    j=i
    while j<len(sil) and sil[j]: j+=1
    if (j-i)*0.05>=0.35: gaps.append((round(i*0.05,2),round(j*0.05,2)))
    i=j
  else: i+=1
print(gaps); json.dump(gaps,open('gaps.json','w')); np.save('db.npy',db)

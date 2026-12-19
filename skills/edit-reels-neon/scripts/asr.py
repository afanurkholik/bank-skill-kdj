import numpy as np, json, wave, sherpa_onnx
M='/root/work/sherpa-onnx-whisper-turbo/'
w=wave.open('/root/work/audio16k.wav'); sr=16000; x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
dur=len(x)/sr
gaps=json.load(open('/root/work/gaps.json'))
mg=[]
for a,b in gaps:
    if mg and a-mg[-1][1]<0.15: mg[-1]=(mg[-1][0],b)
    else: mg.append((a,b))
regs=[]; t=0
for a,b in mg:
    if a-t>0.2: regs.append((t,a))
    t=b
if dur-t>0.3: regs.append((t,dur))
hop=800; rms=np.array([np.sqrt(np.mean(x[i:i+hop]**2)) for i in range(0,len(x),hop)])
def split(a,b):
    if b-a<=8: return [(a,b)]
    lo,hi=int((a+3)/0.05),int((b-3)/0.05)
    k=lo+int(np.argmin(rms[lo:hi])); m=k*0.05
    return split(a,m)+split(m,b)
R=[]
for a,b in regs: R+=split(a,b)
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'turbo-encoder.int8.onnx',decoder=M+'turbo-decoder.int8.onnx',tokens=M+'turbo-tokens.txt',language='id',task='transcribe',num_threads=2)
out=[]
for a,b in R:
    s=rec.create_stream(); s.accept_waveform(sr,x[int(max(0,a-0.1)*sr):int(min(dur,b+0.1)*sr)]); rec.decode_stream(s)
    out.append([round(a,2),round(b,2),s.result.text.strip()]); print(out[-1],flush=True)
json.dump(out,open('/root/work/asr.json','w'),ensure_ascii=False,indent=0)

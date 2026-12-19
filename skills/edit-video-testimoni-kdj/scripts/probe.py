import os, sherpa_onnx, numpy as np, wave, sys, json
M=os.path.expanduser("~/vedit/") + "sherpa-onnx-whisper-turbo/"
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+"turbo-encoder.int8.onnx",decoder=M+"turbo-decoder.int8.onnx",tokens=M+"turbo-tokens.txt",language="id",task="transcribe",num_threads=2)
w=wave.open(os.path.expanduser("~/vedit/") + "work/a16.wav"); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=int(0.01*sr); e=np.array([20*np.log10(np.sqrt(np.mean(x[i:i+hop]**2))+1e-9) for i in range(0,len(x)-hop,hop)])
def valleys(a,b,n=10):
    seg=e[int(a*100):int(b*100)]; sm=np.convolve(seg,np.ones(5)/5,'same')
    idx=[i for i in range(2,len(sm)-2) if sm[i]==min(sm[i-2:i+3])]
    idx=sorted(idx,key=lambda i:sm[i])[:n]
    return sorted([(round(a+i/100,2),round(float(sm[i]),1)) for i in idx])
def tr(a,b):
    s=rec.create_stream(); s.accept_waveform(sr,x[int(a*sr):int(b*sr)]); rec.decode_stream(s); return s.result.text
for line in sys.argv[1:]:
    if line.startswith('v'):
        a,b=map(float,line[1:].split(':')); print('V',a,b,valleys(a,b))
    else:
        a,b=map(float,line.split(':')); print('T',a,b,'|',tr(a,b))

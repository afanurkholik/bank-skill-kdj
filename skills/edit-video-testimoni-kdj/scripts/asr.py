import os, sherpa_onnx, numpy as np, wave, json, sys
M=os.path.expanduser("~/vedit/") + "sherpa-onnx-whisper-turbo/"
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+"turbo-encoder.int8.onnx",decoder=M+"turbo-decoder.int8.onnx",tokens=M+"turbo-tokens.txt",language="id",task="transcribe",num_threads=4)
w=wave.open("a16.wav"); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
dur=len(x)/sr; gaps=json.load(open("gaps.json"))
regs=[]; t0=0
for a,b in gaps:
    if a-t0>0.2: regs.append((t0,a))
    t0=b
if dur-t0>0.3: regs.append((t0,dur))
out=[]
for a,b in regs:
    s=rec.create_stream(); s.accept_waveform(sr,x[int(max(0,a-0.1)*sr):int(min(dur,b+0.1)*sr)]); rec.decode_stream(s)
    out.append([a,b,s.result.text.strip()]); print(round(a,2),round(b,2),out[-1][2],flush=True)
json.dump(out,open("asr.json","w"),ensure_ascii=False,indent=0)

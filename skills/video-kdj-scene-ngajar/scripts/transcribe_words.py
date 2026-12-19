import sys, subprocess, json, numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
for name in sys.argv[1:]:
    src=f'/mnt/user-data/uploads/KDJ/{name}.MOV'
    raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(x,language='id',word_timestamps=True,beam_size=3,vad_filter=True)
    out=[];txt=open(f'/root/vedit/work/tr/{name}.txt','w')
    for s in segs:
        out.append([s.start,s.end,s.text,[[w.start,w.end,w.word] for w in s.words]])
        txt.write(f"[{int(s.start//60)}:{s.start%60:04.1f}] {s.text.strip()}\n"); txt.flush()
    json.dump(out,open(f'/root/vedit/work/tr/{name}.json','w'))
    print('done',name,flush=True)

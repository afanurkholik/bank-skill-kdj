import json, subprocess, sys
out=sys.argv[1]
tl=json.load(open('build/timeline.json')); segd=tl['segd']; cta=tl['cta_start']; T=tl['total']
ss=[sum(segd[:i]) for i in range(7)]
inp=["-i","vo/eleven.mp3"]; fl=["[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.0[vo]"]
n=1
inp+=["-ss","4.0","-i","assets/music.mp3"]; mi=n; n+=1
fl.append(f"[{mi}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{T:.3f},volume='if(lt(t,{cta:.3f}),0.13,0.13+0.32*min((t-{cta:.3f})/0.6,1))':eval=frame,afade=t=out:st={T-1.3:.3f}:d=1.3[mus]")
sfx=[("assets/impact.mp3",0.0,0.55)]+[("assets/whoosh_simple.mp3",max(0,s-0.12),0.45) for s in ss[1:]]+[("assets/ding.mp3",cta,0.5),("assets/pop.mp3",0.45,0.3),("assets/pop.mp3",1.42,0.3),("assets/pop.mp3",2.12,0.4)]
labels=[]
for f,t,g in sfx:
    inp+=["-i",f]; ms=int(t*1000)
    fl.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={ms}|{ms}[s{n}]"); labels.append(f"[s{n}]"); n+=1
fl.append("[vo][mus]"+"".join(labels)+f"amix=inputs={2+len(labels)}:normalize=0,atrim=0:{T:.3f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
cmd=["ffmpeg","-y","-loglevel","error"]+inp+["-i","build/video_noaudio.mp4","-filter_complex",";".join(fl),"-map",f"{n}:v","-map","[a]",
     "-c:v","libx264","-preset","medium","-b:v","4000k","-maxrate","4800k","-bufsize","9000k","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out]
subprocess.run(cmd,check=True)

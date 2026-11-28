import subprocess, sys, os, json
S=sys.argv[1]; exec(open(S+"/gen/spec.py").read())
R=S+"/raw"; P=S+"/parts"; os.makedirs(P+"/seg",exist_ok=True)
SERIF="/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
def run(c):
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
def ts(x): h=int(x//3600); m=int(x%3600//60); s=x%60; return f"{h}:{m:02d}:{s:05.2f}"
HDR="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Inter,42,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,2.4,1.2,2,40,40,150,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
AOUT=["-c:a","aac","-b:a","160k","-ar","48000","-ac","2"]
VOUT=["-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-r","30"]
segs=[]; timeline=[]; t=0
for i,item in enumerate(SEQ):
    import hashlib; out=f"{P}/seg/"+hashlib.md5((repr(item)+("flip2" if "raw2" in repr(item) else "")).encode()).hexdigest()[:12]+".mp4"
    if item[0]=="CARD":
        if not os.path.exists(out):
            run(["ffmpeg","-nostdin","-y","-i",f"{P}/{item[1]}","-vf","fps=30,format=yuv420p","-af","aresample=48000,volume=0.8"]+VOUT+AOUT+[out])
        kind="card"
    elif item[0]=="PHOTO":
        d=item[2]
        if not os.path.exists(out):
            run(["ffmpeg","-nostdin","-y","-loop","1","-i",f"{R}/{item[1]}","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t",str(d),
                 "-vf",f"scale=1080:1440,zoompan=z='1+0.0008*on':d={int(d*30)}:s=1080x1440:fps=30,pad=1080:1920:0:240:color=0x14100e,fade=in:0:10,fade=out:st={d-0.4}:d=0.4,format=yuv420p"]+VOUT+AOUT+["-shortest",out])
        kind="card"
    elif item[0]=="AUDIO":
        _,au,a,b,img,name,subs=item; d=b-a
        ass=out[:-4]+".ass"
        with open(ass,"w") as f:
            f.write(HDR)
            for s_,e_,tx in subs:
                s0=max(0,s_-a); e0=min(d-0.05,e_-a)
                if e0>s0: f.write(f"Dialogue: 0,{ts(s0)},{ts(e0)},Default,,0,0,0,,{tx}\n")
        nf=int(d*30)
        vf=["scale=2160:2880","crop=1620:2880",f"zoompan=z='1+0.07*on/{nf}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30",
            "eq=saturation=0.9:brightness=-0.02","colorbalance=rs=0.04:bs=-0.04","vignette=angle=PI/4.5"]
        if name:
            al="if(lt(t,0.4),t/0.4,if(lt(t,3.4),1,if(lt(t,4.0),(4.0-t)/0.6,0)))"
            vf+=[f"drawbox=x=80:y=1497:w=320:h=3:color=white@0.85:t=fill:enable='lt(t,4)'",
                 f"drawtext=fontfile={SERIF}:text='{name}':x=80:y=1405:fontsize=78:fontcolor=white:alpha='{al}':shadowcolor=black@0.6:shadowx=2:shadowy=2"]
        vf+=[f"subtitles={ass}","fade=in:st=0:d=0.3",f"fade=out:st={d-0.3:.3f}:d=0.3","format=yuv420p"]
        if not os.path.exists(out):
            run(["nice","ffmpeg","-nostdin","-y","-loop","1","-framerate","30","-i",f"{S}/raw2/{img}","-ss",str(a),"-t",str(d),"-i",f"{S}/raw2/{au}",
                 "-vf",",".join(vf),"-af",f"loudnorm=I=-17:TP=-2,aresample=48000,afade=in:st=0:d=0.2,afade=out:st={d-0.3:.3f}:d=0.3","-t",f"{d:.3f}","-map","0:v","-map","1:a"]+VOUT+AOUT+[out])
        kind="clip"
    else:
        _,src,a,b,sp,sad,name,subs=item
        d=(b-a)/sp
        ass=out[:-4]+".ass"
        with open(ass,"w") as f:
            f.write(HDR)
            for s,e,tx in subs:
                s0=max(0,(s-a)/sp); e0=min(d-0.05,(e-a)/sp)
                if e0>s0: f.write(f"Dialogue: 0,{ts(s0)},{ts(e0)},Default,,0,0,0,,{tx}\n")
        vf=(["hflip"] if "raw2" in src else [])+["scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos","crop=1080:1920","fps=30",f"setpts=(PTS-STARTPTS)/{sp}"]
        if sad: vf+=["eq=saturation=0.86:contrast=1.04:brightness=0.01","colorbalance=rs=0.05:gs=0.01:bs=-0.05:rm=0.03:bm=-0.03","vignette=angle=PI/4.5"]
        else: vf+=["eq=saturation=1.04","colorbalance=rm=0.02:bm=-0.02"]
        if name:
            al="if(lt(t,0.4),t/0.4,if(lt(t,3.4),1,if(lt(t,4.0),(4.0-t)/0.6,0)))"
            vf+=[f"drawbox=x=80:y=1497:w=320:h=3:color=white@0.85:t=fill:enable='lt(t,4)'",
                 f"drawtext=fontfile={SERIF}:text='{name}':x=80:y=1405:fontsize=78:fontcolor=white:alpha='{al}':shadowcolor=black@0.6:shadowx=2:shadowy=2"]
        vf+=[f"subtitles={ass}",f"fade=in:st=0:d=0.25",f"fade=out:st={d-0.25:.3f}:d=0.25","format=yuv420p"]
        af=f"atempo={sp},loudnorm=I=-17:TP=-2:LRA=9,aresample=48000,afade=in:st=0:d=0.2,afade=out:st={d-0.25:.3f}:d=0.25"
        if not os.path.exists(out):
            run(["nice","ffmpeg","-nostdin","-y","-ss",str(a),"-t",str(b-a),"-i",f"{R}/{src}","-vf",",".join(vf),"-af",af,"-t",f"{d:.3f}"]+VOUT+AOUT+[out])
        kind="clip"
    dd=dur(out); timeline.append((kind,t,t+dd)); t+=dd; segs.append(out)
    print(i,kind,round(dd,2),flush=True)
open(P+"/list.txt","w").write("".join(f"file '{s}'\n" for s in segs))
json.dump(timeline,open(P+"/timeline.json","w"))
print("TOTAL",t)

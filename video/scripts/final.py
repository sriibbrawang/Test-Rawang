import json, subprocess, sys
S=sys.argv[1]; P=S+"/parts"; out=sys.argv[2]
tl=json.load(open(P+"/timeline.json")); T=tl[-1][2]
subprocess.run(["python3","-I",S+"/gen/piano.py",P+"/piano_full.wav",str(T+1)],check=True)
# music louder on cards (no speech), soft under speech
cards="+".join(f"between(t,{a:.2f},{b:.2f})" for k,a,b in tl if k=="card")
vol=f"0.09+0.31*min(1,{cards})"
subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-f","concat","-safe","0","-i",P+"/list.txt","-i",P+"/piano_full.wav",
 "-filter_complex",f"[1:a]volume='{vol}':eval=frame,atrim=0:{T:.2f}[m];[0:a][m]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]",
 "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",out],check=True)
print("final",T)

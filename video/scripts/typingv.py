import subprocess, random, wave, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
exec(open(sys.argv[2]).read())
W,H,FPS=int(sys.argv[5]),int(sys.argv[6]),30
OUT=sys.argv[1]; random.seed(3); np.random.seed(3)
FONT=ImageFont.truetype("/usr/share/fonts/X11/Type1/c0419bt_.pfb",int(sys.argv[7]))
SIZE=FONT.size; CW=FONT.getlength("M"); LH=int(SIZE*1.45); MAXC=int((W*0.82 if W<H else 1400)//CW)
# ---- crumpled paper ----
ys,xs=np.mgrid[0:H,0:W].astype(np.float32)
h=np.zeros((H,W),np.float32)
for _ in range(28):
    a=random.uniform(0,np.pi); n=(np.cos(a),np.sin(a)); c=random.uniform(-300,W+300)
    d=xs*n[0]+ys*n[1]-c
    h+=random.uniform(2,6)*np.abs(d)/400*np.exp(-np.abs(d)/random.uniform(150,500))*random.choice([-1,1])
noise=Image.fromarray((np.random.rand(H//8,W//8)*255).astype(np.uint8)).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(10))
h+=np.array(noise,np.float32)/255*0.35
def box(a,r,ax):
    c=np.cumsum(np.pad(a,[(r+1,r) if k==ax else (0,0) for k in range(2)],mode='edge'),axis=ax)
    return (np.take(c,range(2*r+1,c.shape[ax]),axis=ax)-np.take(c,range(0,c.shape[ax]-2*r-1),axis=ax))/(2*r+1)
for _ in range(3): h=box(box(h,4,0),4,1)
gy,gx=np.gradient(h)
L=np.array([-0.6,-0.7,0.6]); L/=np.linalg.norm(L)
nz=np.ones_like(h)*0.12
norm=np.sqrt(gx**2+gy**2+nz**2)
shade=(-gx*L[0]-gy*L[1]+nz*L[2])/norm
shade=(shade-shade.mean())/shade.std()
fib=np.random.normal(0,1,(H,W)).astype(np.float32)
paper=np.array([236,226,205],np.float32)
lum=1+0.045*shade[...,None]+0.012*fib[...,None]
vy=((xs-W/2)/(W*0.75))**2+((ys-H/2)/(H*0.75))**2
lum*= (1-0.35*np.clip(vy,0,1))[...,None]
BG=Image.fromarray(np.clip(paper*lum,0,255).astype(np.uint8))
INK=(48,36,30)
def wrap(t):
    out=[]
    for para in t.split("\n"):
        line=""
        for w in para.split(" "):
            if not line: line=w
            elif len(line)+1+len(w)<=MAXC: line+=" "+w
            else: out.append(line); line=w
        out.append(line)
    return out
def layout(t,center):
    lines=wrap(t); y0=(H-len(lines)*LH)//2
    return [((W-FONT.getlength(l))/2 if center else (W-MAXC*CW)/2, y0+i*LH, l) for i,l in enumerate(lines)]
def render(pos,n,cursor,alpha=1.0):
    im=BG.copy()
    if alpha<=0: return im.tobytes()
    lay=Image.new("L",(W,H),0); dr=ImageDraw.Draw(lay)
    left=n; cur=None
    for x0,y,l in pos:
        s=l[:max(0,left)]
        if s: dr.text((x0,y),s,font=FONT,fill=255)
        if cur is None and left<=len(l): cur=(x0+FONT.getlength(s),y)
        left-=len(l)+1
    if cursor and cur: dr.rectangle([cur[0]+3,cur[1]+6,cur[0]+6,cur[1]+SIZE+4],fill=200)
    if alpha<1: lay=lay.point(lambda v:int(v*alpha))
    im.paste(Image.new("RGB",(W,H),INK),(0,0),lay)
    return im.tobytes()
proc=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","slow","-crf","22","-pix_fmt","yuv420p",OUT+".v.mp4"],stdin=subprocess.PIPE)
frame=0; clicks=[]; segs=[]
def emit(b,k=1):
    global frame
    for _ in range(k): proc.stdin.write(b); frame+=1
CPS=float(sys.argv[3]); HOLD=float(sys.argv[4])
emit(BG.tobytes(),int(float(sys.argv[8]) * FPS) if len(sys.argv)>8 else 6)
for pi,t in enumerate(PAGES):
    pos=layout(t, CENTER[pi])
    flat="\n".join(l for *_,l in pos); total=len(flat)
    t0=frame/FPS; times=[]; tc=t0
    for ch in flat:
        tc+=1/CPS
        if ch in ".": tc+=0.12
        times.append(tc)
    i=0
    while frame/FPS<times[-1]:
        while i<len(times) and times[i]<=frame/FPS: i+=1
        emit(render(pos,i,True))
    segs.append((t0,times[-1]))
    hold=int(HOLD*FPS)
    for k in range(hold): emit(render(pos,total,(k//12)%2==0))
    fd=10
    for k in range(fd): emit(render(pos,total,False,1-(k+1)/fd))
emit(BG.tobytes(),6)
proc.stdin.close(); proc.wait()
dur=frame/FPS; sr=44100; aud=np.zeros(int(dur*sr)+sr)
for (a0,a1) in segs:
    c=a0+0.05
    while c<a1-0.05:
        n=int(sr*0.05); tt=np.arange(n)/sr
        s_=(np.random.randn(n)*np.exp(-tt*180)*0.45+np.sin(2*np.pi*random.uniform(900,1300)*tt)*np.exp(-tt*350)*0.35)*random.uniform(0.07,0.11)
        p=int(c*sr); aud[p:p+n]+=s_
        c+=random.uniform(0.12,0.19)
# soften: simple lowpass
k=np.ones(6)/6; aud=np.convolve(aud,k,mode='same')
aud=aud[:int(dur*sr)]
with wave.open(OUT+".a.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(aud,-1,1)*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",OUT+".v.mp4","-i",OUT+".a.wav","-c:v","copy","-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",OUT])
print("dur",dur)

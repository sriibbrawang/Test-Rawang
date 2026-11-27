import subprocess, random, wave, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1920,1080,30
OUT=sys.argv[1]
random.seed(7)
PAGES=[
"Perjalanan yang panjang kini hampir ke penghujung jalan.",
"Kita bermula dengan bertatih, merangkak, berjalan dan akhirnya mampu berlari. Ada masanya kita tersungkur, jatuh, menangis teresak-esak. Ada ketika diherdik, dimaki dan ada juga saat dipuji. Sehinggalah tiba satu tahap, kita sudah mampu mengembangkan sayap dan terbang menuju ke destinasi yang seterusnya.",
"Pahit getir perjalanan hidup, mendengar luahan dan suara hati awak semua, sedikit sebanyak menyentuh hati kecil ini. Mungkin dari luar nampak kuat, tetapi hakikatnya ada sisi yang begitu rapuh. Terutamanya apabila mendengar setiap luahan, tawa dan tangisan kita semalam.",
"Pengalaman di sana merupakan antara pengalaman paling berharga dalam hidupku. Aku membina dan melakar perjalanan hidupku dengan jayanya, tidak lain dan tidak bukan kerana hadirnya setiap seorang daripada kamu di sisiku. Setiap daripada kamu membawa makna dan meninggalkan erti yang begitu mendalam dalam diriku.",
"Luahan demi luahan yang dikongsikan membuatkan aku semakin bersemangat untuk melangkah ke fasa seterusnya.",
"Walaupun mungkin selepas ini aku tidak lagi berada di sisi kamu semua, teruskan perjuangan. Berlapang dadalah, kerana sesungguhnya aku juga sedang belajar untuk berlapang dada dengan pilihan yang telah aku buat.",
"Kita sama-sama akan terus melangkah, melebarkan sayap masing-masing. Mungkin ada masanya kita jatuh tersungkur di tengah perjalanan. Tak mengapa, bersedihlah. Tetapi jangan terlalu lama. Kumpulkan semula kekuatan dan teruskan perjalanan. Sesungguhnya Allah tidak membebani seseorang melainkan sesuai dengan kemampuannya.",
"Aku sayang semua orang di sini. Kenangan bersama kalian akan sentiasa menjadi antara kenangan terindah dalam hidupku. Ingatlah, Allah sentiasa bersama kita, dalam keadaan suka mahupun duka.",
"Terima kasih, Ya Allah, kerana menghadirkan insan-insan ini dalam perjalanan hidupku.",
"Sayang sayang sesungguhnya,\n\nNurulain Othman\n@ Aunty Ain @ Ommi",
]
FONT=ImageFont.truetype("/usr/share/fonts/X11/Type1/c0419bt_.pfb" if False else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",44)
import glob
cp=[f for f in glob.glob("/usr/share/fonts/**/*",recursive=True) if "Courier" in f or "c0419" in f]
for f in cp:
    try: FONT=ImageFont.truetype(f,50); break
    except Exception: pass
SIZE=FONT.size
CW=FONT.getlength("M"); LH=int(SIZE*1.55)
MAXC=int(1360//CW)
INK=(240,228,206); BG=(20,16,14)
# background: warm gradient + vignette + faint grain
yy,xx=np.mgrid[0:H,0:W]
d=np.sqrt(((xx-W/2)/(W/1.3))**2+((yy-H/2)/(H/1.1))**2)
v=np.clip(1-d*0.9,0.25,1)[...,None]
base=(np.array([44,34,28])*v+np.array(BG)*(1-v)).astype(np.float32)
grains=[np.clip(base+np.random.normal(0,4,(H,W,1)),0,255).astype(np.uint8) for _ in range(6)]
grains=[Image.fromarray(g) for g in grains]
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
    lines=wrap(t); bh=len(lines)*LH; y0=(H-bh)//2
    pos=[]
    for i,l in enumerate(lines):
        x0=(W-FONT.getlength(l))/2 if center else (W-MAXC*CW)/2
        pos.append((x0,y0+i*LH,l))
    return pos
proc=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","18","/dev/stdin.mp4" if False else OUT+".v.mp4"],stdin=subprocess.PIPE)
frame=0; clicks=[]
def render(pos,n,cursor,alpha=1.0):
    im=grains[frame%6].copy()
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(lay)
    left=n; cx=cy=None
    for x0,y,l in pos:
        s=l[:max(0,left)]
        if s: dr.text((x0,y),s,font=FONT,fill=INK+(255,))
        if left>=0 and left<=len(l): cx,cy=x0+FONT.getlength(s),y
        left-=len(l)+1
        if left<0 and cx is None: cx,cy=x0+FONT.getlength(s),y
    if cursor and cx is not None:
        dr.rectangle([cx+3,cy+6,cx+6,cy+SIZE+6],fill=(230,190,140,230))
    glow=lay.filter(ImageFilter.GaussianBlur(6))
    im=im.convert("RGBA")
    if alpha<1:
        a=np.array(lay); a[...,3]=(a[...,3]*alpha).astype(np.uint8); lay=Image.fromarray(a)
        g=np.array(glow); g[...,3]=(g[...,3]*alpha*0.5).astype(np.uint8); glow=Image.fromarray(g)
    else:
        g=np.array(glow); g[...,3]=(g[...,3]*0.5).astype(np.uint8); glow=Image.fromarray(g)
    im.alpha_composite(glow); im.alpha_composite(lay)
    return im.convert("RGB").tobytes()
def emit(b,k=1):
    global frame
    for _ in range(k): proc.stdin.write(b); frame+=1
# opening black fade
emit(grains[0].tobytes(),FPS)
for pi,t in enumerate(PAGES):
    center = pi==0 or pi>=8
    pos=layout(t,center); total=sum(len(l) for _,_,l in pos)+len(pos)-1
    flat="\n".join(l for _,_,l in pos)
    # timing schedule per char
    tcur=frame/FPS; times=[]
    for i,ch in enumerate(flat):
        dt=random.uniform(0.035,0.06)
        if ch in ",": dt+=0.18
        if ch in ".!?": dt+=0.38
        tcur+=dt; times.append(tcur)
        if ch not in " \n": clicks.append(tcur)
    end=times[-1]; i=0
    while frame/FPS<end:
        t0=frame/FPS
        while i<len(times) and times[i]<=t0: i+=1
        emit(render(pos,i,True))
    hold=2.2+total/90
    for k in range(int(hold*FPS)):
        emit(render(pos,total,(k//15)%2==0))
    fade=int(0.8*FPS)
    for k in range(fade):
        emit(render(pos,total,False,1-(k+1)/fade))
    emit(grains[0].tobytes(),int(0.4*FPS))
proc.stdin.close(); proc.wait()
dur=frame/FPS
# typing click audio
sr=44100; aud=np.zeros(int(dur*sr)+sr)
for c in clicks:
    n=int(sr*0.03); tt=np.arange(n)/sr
    s=(np.random.randn(n)*np.exp(-tt*260)*0.5 + np.sin(2*np.pi*random.uniform(1700,2400)*tt)*np.exp(-tt*500)*0.3)*random.uniform(0.10,0.18)
    p=int(c*sr); aud[p:p+n]+=s
aud=aud[:int(dur*sr)]
with wave.open(OUT+".a.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(aud,-1,1)*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",OUT+".v.mp4","-i",OUT+".a.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest",OUT])
print("done",dur, FONT.path if hasattr(FONT,'path') else '', MAXC)

# Original slow, sad piano bed (A minor). Free to use - generated here.
import numpy as np, wave, sys
sr=44100; dur=float(sys.argv[2]); out=sys.argv[1]
rng=np.random.default_rng(5)
def note(f,l,v):
    n=int(sr*l); t=np.arange(n)/sr
    s=np.zeros(n)
    for k,a in enumerate([1,.5,.28,.16,.09,.05]):
        fk=f*(k+1)*(1+0.0004*k*k)
        s+=a*np.sin(2*np.pi*fk*t)*np.exp(-t*(1.2+k*0.9))
    att=np.minimum(1,t/0.008)
    return s*att*v
m=lambda n:440*2**((n-69)/12)
# progression: Am  F  C  G  /  Am  Dm  E  Am  (each 2 bars of 4 beats, 60bpm)
prog=[(57,[57,60,64]),(53,[53,57,60]),(48,[52,55,60]),(55,[55,59,62]),(57,[57,60,64]),(50,[53,57,62]),(52,[52,56,59]),(57,[57,60,64])]
mel=[76,74,72,71, 72,69,67,69, 72,71,72,74, 76,74,71,72]
beat=1.0; L=int(sr*(dur+6)); buf=np.zeros(L)
t=0.0; i=0
while t<dur:
    root,ch=prog[i%len(prog)]
    bar=t
    for b in range(8):
        tt=bar+b*beat
        if tt>=dur: break
        p=int(tt*sr)
        # bass on beat 0 and 4
        if b%4==0: x=note(m(root-12),4,0.35); buf[p:p+len(x)]+=x[:L-p]
        # arpeggio
        nn=ch[[0,1,2,1][b%4]]+12
        x=note(m(nn),2.5,0.16); buf[p:p+len(x)]+=x[:L-p]
        # sparse melody every other beat
        if b%2==0 and (i//2)%2==1:
            mn=mel[(i*4+b//2)%len(mel)]
            x=note(m(mn),3,0.20); q=p+int(0.03*sr); buf[q:q+len(x)]+=x[:L-q]
    t+=8*beat; i+=1
# simple reverb: comb filters
rev=np.zeros_like(buf)
for d,g in [(0.0297,0.72),(0.0371,0.70),(0.0411,0.68),(0.0437,0.66)]:
    D=int(d*sr); y=buf.copy()
    for k in range(D,len(y),D): pass
    y=np.copy(buf)
    # IIR comb via loop in blocks
    yy=np.zeros_like(buf)
    for s0 in range(0,len(buf),D):
        e=min(len(buf),s0+D)
        prev=yy[s0-D:e-D] if s0>=D else 0
        yy[s0:e]=buf[s0:e]+g*prev
    rev+=yy
buf=buf*0.7+rev*0.12
buf=buf[:int(sr*dur)]
fade=int(sr*4); buf[-fade:]*=np.linspace(1,0,fade); buf[:int(sr*1.5)]*=np.linspace(0,1,int(sr*1.5))
buf/=np.abs(buf).max()*1.15
st=np.stack([buf,np.roll(buf,int(0.012*sr))],1)
with wave.open(out,'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st*32767).astype(np.int16).tobytes())

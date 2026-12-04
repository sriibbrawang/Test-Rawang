"""Sound track for the 'Lakonan: Tiga Sahabat' induction video (24 s).
Music until the freeze, footsteps while walking, door knocks, a stop sound and a ding at the question."""
import sys, wave
import numpy as np

SR = 44100
TOTAL = 24.0
FREEZE = 16.4
out = np.zeros(int(SR * TOTAL))
rng = np.random.default_rng(7)

def add(sig, t, gain=1.0):
    i = int(t * SR)
    n = min(len(sig), len(out) - i)
    if n > 0:
        out[i:i + n] += sig[:n] * gain

def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def pluck(freq, dur=0.6, d=0.25):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2*np.pi*freq*t) + .35*np.sin(2*np.pi*2*freq*t) + .15*np.sin(2*np.pi*3*freq*t)
    return s * env(n, .004, d)

# cheerful plucked music: C G Am F, 8th notes at 132 bpm
beat = 60 / 132
chords = [[261.6, 329.6, 392.0], [196.0, 246.9, 293.7], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6]]
melody = [523.3, 587.3, 659.3, 587.3, 523.3, 440.0, 392.0, 440.0, 493.9, 587.3, 523.3, 493.9, 440.0, 392.0, 440.0, 523.3]
t = 3.0; step = 0
while t < FREEZE - 0.05:
    ch = chords[(step // 8) % 4]
    add(pluck(ch[step % 3] , .5, .18), t, .16)
    if step % 2 == 0:
        add(pluck(melody[(step // 2) % len(melody)], .7, .3), t, .13)
    if step % 4 == 0:
        add(pluck(ch[0] / 2, .8, .4), t, .14)
    t += beat / 2; step += 1
# title sting
for i, f in enumerate([523.3, 659.3, 784.0, 1046.5]):
    add(pluck(f, .9, .35), .25 + i * .12, .22)

# footsteps while walking
def step_sound():
    n = int(.09 * SR); s = rng.standard_normal(n) * env(n, .002, .02)
    k = np.ones(40) / 40
    return np.convolve(s, k, 'same') * 6
for k in range(int((11.9 - 3.3) / .33)):
    add(step_sound(), 3.3 + k * .33 + rng.uniform(-.03, .03), .35)

# wooden door knocks
def knock():
    n = int(.25 * SR); tt = np.arange(n) / SR
    s = (np.sin(2*np.pi*190*tt) * np.exp(-tt/.05) + .6*np.sin(2*np.pi*430*tt) * np.exp(-tt/.03)
         + .5*np.sin(2*np.pi*950*tt) * np.exp(-tt/.012))
    s[:int(.004*SR)] += rng.standard_normal(int(.004*SR)) * .8
    return s
for kt in [13.0, 13.35, 13.7, 14.6, 14.95, 15.3]:
    add(knock(), kt + .12, .9)

# stop: quick downward sweep, then a bright ding for the question
n = int(.35 * SR); tt = np.arange(n) / SR
sweep = np.sin(2*np.pi*(700*tt - 900*tt**2)) * np.exp(-tt/.15)
add(sweep, FREEZE, .25)
for f, g in [(1318.5, 1), (1975.5, .5), (2637, .25)]:
    add(np.sin(2*np.pi*f*np.arange(int(1.6*SR))/SR) * env(int(1.6*SR), .003, .45), FREEZE + .7, .22 * g)
# soft thinking pad to the end
n = int((TOTAL - FREEZE - 1.2) * SR); tt = np.arange(n) / SR
pad = sum(np.sin(2*np.pi*f*tt) for f in [261.6, 329.6, 392.0, 523.3]) / 4
fade = np.minimum(1, tt / 1.5) * np.minimum(1, (tt[-1] - tt) / 1.5)
add(pad * fade * (1 + .15*np.sin(2*np.pi*.5*tt)), FREEZE + 1.2, .09)

out /= max(1e-9, np.max(np.abs(out))) / .85
pcm = (out * 32767).astype(np.int16)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok', len(pcm) / SR)

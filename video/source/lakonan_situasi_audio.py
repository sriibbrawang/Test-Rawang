"""Sound tracks for the two follow-up role-play videos (Situasi 1 and Situasi 2).
Usage: python3 lakonan_situasi_audio.py 1 out.wav   |   python3 lakonan_situasi_audio.py 2 out.wav"""
import sys, wave
import numpy as np

SR = 44100
which = sys.argv[1]
TOTAL, FREEZE = {'1': (24.0, 16.2), '2': (34.0, 26.0), '3': (38.0, 30.4), '4': (36.0, 28.4), '5': (40.0, 32.0)}[which]
out = np.zeros(int(SR * TOTAL))
rng = np.random.default_rng(11)

def add(sig, t, gain=1.0):
    i = int(t * SR); n = min(len(sig), len(out) - i)
    if n > 0: out[i:i + n] += sig[:n] * gain

def env(n, a=.005, d=.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def tone(f, dur, a=.004, d=.25, harm=(1, .35, .15)):
    n = int(dur * SR); t = np.arange(n) / SR
    return sum(h * np.sin(2 * np.pi * f * (k + 1) * t) for k, h in enumerate(harm)) * env(n, a, d)

def music(t0, t1, gain=1.0):
    beat = 60 / 132
    chords = [[261.6, 329.6, 392.0], [196.0, 246.9, 293.7], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6]]
    mel = [523.3, 587.3, 659.3, 587.3, 523.3, 440.0, 392.0, 440.0, 493.9, 587.3, 523.3, 493.9, 440.0, 392.0, 440.0, 523.3]
    t = t0; s = 0
    while t < t1 - .05:
        ch = chords[(s // 8) % 4]
        add(tone(ch[s % 3], .5, d=.18), t, .14 * gain)
        if s % 2 == 0: add(tone(mel[(s // 2) % len(mel)], .7, d=.3), t, .11 * gain)
        if s % 4 == 0: add(tone(ch[0] / 2, .8, d=.4), t, .12 * gain)
        t += beat / 2; s += 1

def sting():
    for i, f in enumerate([523.3, 659.3, 784.0, 1046.5]): add(tone(f, .9, d=.35), .25 + i * .12, .22)

def chime(t):  # soft bell for each salam
    for f, g in [(784, 1), (1175, .5)]: add(tone(f, 1.4, .003, .5, (1, .2)), t, .2 * g)

def crickets(t, dur=1.1):
    n = int(dur * SR); tt = np.arange(n) / SR
    gate = (np.sin(2 * np.pi * 14 * tt) > .3) * (np.sin(2 * np.pi * 1.6 * tt) > -.2)
    add(np.sin(2 * np.pi * 4300 * tt) * gate * np.minimum(1, (dur - tt) / .2), t, .06)

def steps(t0, t1):
    k = np.ones(40) / 40
    for k_ in range(int((t1 - t0) / .33)):
        n = int(.09 * SR); s = np.convolve(rng.standard_normal(n) * env(n, .002, .02), k, 'same') * 6
        add(s, t0 + k_ * .33 + rng.uniform(-.03, .03), .35)

def boing(t):  # puzzled
    n = int(.5 * SR); tt = np.arange(n) / SR
    add(np.sin(2 * np.pi * (300 * tt + 260 * np.sin(2 * np.pi * 3 * tt) / (2 * np.pi * 3))) * np.exp(-tt / .25), t, .18)

def tick(t):
    n = int(.03 * SR); add(rng.standard_normal(n) * env(n, .001, .006), t, .25)

def key(t):
    n = int(.02 * SR); add(rng.standard_normal(n) * env(n, .001, .004), t, .12)

def whoosh(t):
    n = int(.35 * SR); tt = np.arange(n) / SR
    s = np.convolve(rng.standard_normal(n), np.ones(30) / 30, 'same') * np.sin(np.pi * tt / tt[-1])
    add(s, t, .5)

def pling(t):
    for f, g in [(1046.5, 1), (1568, .6)]: add(tone(f, .6, .002, .18, (1,)), t, .18 * g)
    for f, g in [(1318.5, 1), (1975.5, .6)]: add(tone(f, .7, .002, .22, (1,)), t + .12, .18 * g)

def creak(t):
    n = int(.8 * SR); tt = np.arange(n) / SR
    f = 180 + 120 * np.sin(2 * np.pi * 1.3 * tt)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-tt / .5) * (1 + .5 * rng.standard_normal(n))
    add(np.convolve(s, np.ones(12) / 12, 'same'), t, .06)

def salam(t, gain):  # recorded voices of the pupils, all together
    import os
    with wave.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lakonan_salam_chorus.wav')) as w:
        v = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    add(v, t, gain)

def freeze():
    n = int(.35 * SR); tt = np.arange(n) / SR
    add(np.sin(2 * np.pi * (700 * tt - 900 * tt ** 2)) * np.exp(-tt / .15), FREEZE, .25)
    for f, g in [(1318.5, 1), (1975.5, .5), (2637, .25)]:
        add(np.sin(2 * np.pi * f * np.arange(int(1.6 * SR)) / SR) * env(int(1.6 * SR), .003, .45), FREEZE + .7, .22 * g)
    n = int((TOTAL - FREEZE - 1.2) * SR); tt = np.arange(n) / SR
    pad = sum(np.sin(2 * np.pi * f * tt) for f in [261.6, 329.6, 392.0, 523.3]) / 4
    fade = np.minimum(1, tt / 1.5) * np.minimum(1, (tt[-1] - tt) / 1.5)
    add(pad * fade * (1 + .15 * np.sin(2 * np.pi * .5 * tt)), FREEZE + 1.2, .09)

sting()
if which == '1':
    music(3.0, 4.0, .8)
    for s, g in [(4.0, .3), (7.3, .6), (10.6, 1.2)]:  # louder each time
        salam(s, g); crickets(s + 2.3, .9)
    music(10.6 + 2.0 + 1.2, 13.4, .0)
    for t in [13.8, 14.0, 14.2]: boing(t)
elif which == '3':
    music(3.0, FREEZE, .45)
    steps(3.4, 6.9)
    for f, g in [(523.3, 1), (659.3, .7), (784, .5)]: add(tone(f, 3.5, .3, 1.5, (1, .2)), 7.2, .12 * g)
    pling(14.0)
    for k in range(int((24.0 - 22.0) / .12)): tick(22.0 + k * .12)
    chime(24.2); chime(27.6)
elif which == '4':  # fadhilat: good things that come from good manners
    music(3.0, FREEZE, .45)
    pling(7.4)
    for f, g in [(523.3, 1), (659.3, .7), (784, .5)]: add(tone(f, 3.2, .3, 1.4, (1, .2)), 13.6, .12 * g)
    steps(16.8, 18.6)
    for k, f in enumerate([784, 988, 1175, 1568, 1976]): add(tone(f, .8, .002, .3, (1, .2)), 21.0 + k * .12, .12)
    for k in range(10): add(tone(1046.5 * 2 ** (k / 12 * 2), .6, .002, .2, (1,)), 25.2 + k * .07, .1)
    chime(25.2)
elif which == '5':  # akibat: Ali visits at night without asking
    for k in range(6): crickets(3.0 + k * 1.2, .9)
    steps(3.4, 7.8); creak(8.2); steps(9.0, 9.8)
    music(10.8, 23.6, .3)
    for f in [196.0, 185.0]: add(tone(f, .7, .002, .3), 12.2, .25)
    boing(12.25)
    for k in range(int((24.2 - 12.4) / (np.pi / 6.5))): add(tone(330, .25, .002, .08, (1, .3)), 12.4 + k * np.pi / 6.5, .12)
    for k in range(int((22.4 - 20.0) / .1)): tick(20.0 + k * .1)
    steps(23.6, 25.0)
    for k, f in enumerate([392.0, 370.0, 349.2, 311.1]): add(tone(f, .6 if k < 3 else 1.2, .01, .3 if k < 3 else .6, (1, .5, .3)), 25.4 + k * .4, .16)
else:
    music(3.0, FREEZE, .55)
    for k in range(int((7.6 - 4.2) / .5)): tick(4.2 + k * .5)
    for k in range(int((11.4 - 8.8) / .09)): key(8.8 + k * .09 + rng.uniform(0, .03))
    whoosh(11.7); pling(14.6)
    for s in [15.3, 15.6, 15.9]: add(tone(1046.5 + (s - 15.3) * 800, .4, d=.15), s, .12)
    steps(17.2, 20.2)
    salam(20.6, .8); creak(22.2); chime(23.2)
freeze()

out /= max(1e-9, np.max(np.abs(out))) / .85
with wave.open(sys.argv[2], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('ok', which, len(out) / SR)

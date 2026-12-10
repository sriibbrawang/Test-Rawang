"""Render 'Update Renovasi #1' split-screen TikTok video (SRIIBB)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import font, wrap, run, endcard, text_png, F_XB, F_B, F_SB, GREEN, YELLOW, WHITE, W, H, FPS, ROOT
from PIL import Image, ImageDraw

DL2 = f"{ROOT}/dl2"; RB = f"{ROOT}/build_reno"; os.makedirs(RB, exist_ok=True)
CREAM = (247, 244, 234); LINE = (225, 220, 205); MUTED = (150, 145, 130); DARK = (20, 20, 20)
SPLIT = 1000; PANEL_H = H - SPLIT

def canvas():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, SPLIT], fill=CREAM)
    return img, d

def header(d, step=0, total=4):
    f = font(F_B, 30); t = "UPDATE RENOVASI #1"; tw = d.textlength(t, font=f)
    d.rounded_rectangle([60, 150, 90 + tw, 200], 12, fill=GREEN); d.text((75, 156), t, font=f, fill=YELLOW)
    if step:
        for i in range(total):
            x = 560 + i * 95; d.rounded_rectangle([x, 168, x + 78, 182], 7, fill=GREEN if i < step else (210, 205, 190))
    lg = Image.open(f"{ROOT}/assets/logo.png"); lg = lg.resize((110, int(110 * lg.height / lg.width)), Image.LANCZOS)
    return lg

def paste_logo(img, lg): img.alpha_composite(lg, (W - 60 - lg.width, 120))

# ---------- simple drawn icons ----------
def icon(d, kind, x, y, s=120, fg=YELLOW):
    if kind == "planks":
        for r in range(3):
            y0 = y + 24 + r * 26
            cuts = [0.45] if r % 2 == 0 else [0.25, 0.7]
            xs = [x + 16] + [x + 16 + c * (s - 32) for c in cuts] + [x + s - 16]
            for i in range(len(xs) - 1):
                d.rounded_rectangle([xs[i] + (3 if i else 0), y0, xs[i + 1] - 3, y0 + 20], 4, fill=fg)
    elif kind == "ac":
        d.rounded_rectangle([x + 14, y + 26, x + s - 14, y + 66], 10, fill=fg)
        d.line([x + 26, y + 54, x + s - 26, y + 54], fill=GREEN, width=4)
        for i in range(3):
            cx = x + 36 + i * 24
            d.arc([cx - 10, y + 72, cx + 10, y + 100], 270, 90, fill=fg, width=5)
    elif kind == "stairs":
        pts = [(x + 16, y + s - 20)]
        for i in range(4):
            px, py = pts[-1]; pts += [(px, py - 22), (px + 22, py - 22)]
        d.line(pts, fill=fg, width=9, joint="curve")
    elif kind == "truck":
        d.rounded_rectangle([x + 8, y + 30, x + 78, y + 80], 8, fill=fg)
        d.rounded_rectangle([x + 82, y + 46, x + 112, y + 80], 8, fill=fg)
        for cx in (x + 30, x + 92): d.ellipse([cx - 12, y + 76, cx + 12, y + 100], fill=GREEN, outline=fg, width=5)
    elif kind == "check":
        d.line([(x + 30, y + 62), (x + 52, y + 84), (x + 92, y + 38)], fill=fg, width=12, joint="curve")

# ---------- top states ----------
def st_hook(reveal):
    img, d = canvas(); lg = header(d)
    d.text((90, 280), "Kampus baru SRIIBB", font=font(F_SB, 44), fill=MUTED)
    f = font(F_XB, 104); d.text((90, 340), "Hari ni,", font=f, fill=GREEN); d.text((90, 460), "2 lori sampai!", font=f, fill=GREEN)
    labels = [("LORI 1", "SPC flooring", "planks"), ("LORI 2", "Aircond", "ac")]
    for i, (lab, name, ic) in enumerate(labels):
        x = 90 + i * 470; open_ = i < reveal
        d.rounded_rectangle([x, 640, x + 430, 900], 28, fill=GREEN if open_ else WHITE, outline=GREEN if open_ else LINE, width=3)
        d.rounded_rectangle([x + 30, 668, x + 170, 732], 16, fill=YELLOW); d.text((x + 48, 674), lab, font=font(F_XB, 36), fill=GREEN)
        if open_:
            icon(d, ic, x + 290, 650, 120)
            d.text((x + 30, 790), name, font=font(F_XB, 52), fill=WHITE)
        else:
            d.text((x + 30, 780), "? ? ?", font=font(F_XB, 60), fill=(190, 185, 170))
    paste_logo(img, lg); return img

def st_card(step, title, sub, ic, total=4):
    img, d = canvas(); lg = header(d, step)
    y = 300
    d.rounded_rectangle([90, y, 990, y + 330], 30, fill=WHITE, outline=LINE, width=3)
    d.rounded_rectangle([130, y + 45, 260, y + 175], 26, fill=GREEN); icon(d, ic, 135, y + 50, 120)
    d.text((295, y + 48), f"{step} DARI {total}", font=font(F_B, 30), fill=MUTED)
    d.text((295, y + 86), title, font=font(F_XB, 64), fill=GREEN)
    d.rounded_rectangle([130, y + 210, 950, y + 290], 16, fill=DARK); d.text((160, y + 222), sub, font=font(F_SB, 38), fill=YELLOW)
    for i in range(total):
        cx = 315 + i * 150; cy = 790; done = i < step
        if i < total - 1: d.line([cx + 30, cy, cx + 120, cy], fill=GREEN if i < step - 1 else (200, 195, 180), width=5)
        d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=GREEN if done else WHITE, outline=GREEN, width=4)
        t = str(i + 1); f = font(F_B, 32); d.text((cx - d.textlength(t, font=f) / 2, cy - 24), t, font=f, fill=WHITE if done else GREEN)
    paste_logo(img, lg); return img

STATUS = [("SPC flooring sampai", "SIAP"), ("Aircond sampai", "SIAP"), ("Pasang lantai & aircond", "SETERUSNYA"),
          ("Kipas & lampu", "SETERUSNYA"), ("Sekolah dibuka 2027", "2027")]
def st_status(n_done, n_shown):
    img, d = canvas(); lg = header(d, 4)
    d.text((90, 250), "Status kampus", font=font(F_XB, 72), fill=GREEN)
    y = 370
    for i, (t, tag) in enumerate(STATUS):
        shown = i < n_shown; done = i < n_done
        d.rounded_rectangle([90, y, 990, y + 102], 22, fill=WHITE, outline=GREEN if (shown and not done and i >= 2) else LINE, width=3 if shown else 2)
        c = GREEN if done else (YELLOW if (shown and i == 4) else ((120, 170, 125) if shown else (215, 210, 195)))
        d.ellipse([118, y + 22, 176, y + 80], fill=c)
        if done: d.line([(132, y + 52), (144, y + 64), (163, y + 39)], fill=WHITE, width=7)
        d.text((205, y + 26), t, font=font(F_B, 40), fill=GREEN if (done or shown) else (175, 170, 155))
        tf = font(F_B, 24); tag_ = tag if (done or shown) else "AKAN DATANG"
        d.text((965 - d.textlength(tag_, font=tf), y + 38), tag_, font=tf, fill=MUTED)
        y += 120
    paste_logo(img, lg); return img

def pill_png(text, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f = font(F_XB, 46); w = d.textlength(text, font=f)
    d.rounded_rectangle([(W - w) / 2 - 30, SPLIT - 38, (W + w) / 2 + 30, SPLIT + 38], 16, fill=DARK)
    d.text(((W - w) / 2, SPLIT - 32), text, font=f, fill=WHITE); img.save(path)

# ---------- segment rendering ----------
def seg(name, s):
    out = f"{RB}/{name}.mp4"; dur = s["dur"]
    layers = []   # (png, t0, t1, fade)
    states = s.get("states", [])
    for i, (fn, t0) in enumerate(states):
        p = f"{RB}/{name}_st{i}.png"; fn().save(p)
        t1 = states[i + 1][1] + 0.25 if i + 1 < len(states) else dur
        layers.append((p, t0, t1, 0.25 if i else 0))
    if s.get("pill"):
        p = f"{RB}/{name}_pill.png"; pill_png(s["pill"][0], p); layers.append((p, s["pill"][1], dur, 0.2))
    for j, (txt, a, b, *who) in enumerate(s.get("subs", [])):
        p = f"{RB}/{name}_sub{j}.png"; text_png("subq" if who else "sub", txt, 1440, p); layers.append((p, a, b, 0.12))
    cmd = ["ffmpeg", "-v", "error", "-y"]
    if "clip" in s:
        cmd += ["-ss", str(s["t"]), "-t", str(dur), "-i", f"{DL2}/{s['clip']}.mp4"]
    else:
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", s["img"]]
    n = 1
    if "audio" in s:
        cmd += ["-ss", str(s["audio"][1]), "-t", str(dur), "-i", f"{DL2}/{s['audio'][0]}.mp4"]; ai = n; n += 1; vol = s.get("vol", 1)
    elif "clip" in s and s.get("vol", 1) > 0:
        ai = 0; vol = s.get("vol", 1)
    else:
        cmd += ["-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo"]; ai = n; n += 1; vol = 1
    for p, *_ in layers: cmd += ["-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", p]
    if "clip" in s:
        cy = s.get("cy", 500)
        fc = (f"color=c=0xF7F4EA:s={W}x{H}:r={FPS}:d={dur}[bg];"
              f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},crop={W}:{PANEL_H}:0:{cy},setsar=1[pn];"
              f"[bg][pn]overlay=0:{SPLIT}:shortest=1[v0]")
    else:   # full-screen image (end card)
        fc = (f"[0:v]scale={W*2}:{H*2},zoompan=z='1+0.04*on/{int(dur*FPS)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
              f"d=1:s={W}x{H}:fps={FPS},setsar=1[v0]")
    for k, (p, a, b, fade) in enumerate(layers):
        src = f"[{n + k}:v]format=rgba" + (f",fade=in:st={a}:d={fade}:alpha=1" if fade else "") + f"[l{k}]"
        fc += f";{src};[v{k}][l{k}]overlay=0:0:enable='between(t,{a},{b})'[v{k+1}]"
    fc += f";[v{len(layers)}]fps={FPS},format=yuv420p[vout]"
    fc += (f";[{ai}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},apad,atrim=0:{dur},"
           f"afade=in:d=0.04,afade=out:st={dur-0.06}:d=0.06[aout]")
    cmd += ["-filter_complex", fc, "-map", "[vout]", "-map", "[aout]", "-t", str(dur), "-c:v", "libx264",
            "-preset", "veryfast", "-crf", "18", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out]
    run(cmd); return out

T = "V122345"
card1 = lambda: st_card(1, "SPC Flooring", "Lantai baru untuk kelas", "planks")
card2 = lambda: st_card(2, "Aircond baru", "Kelas lebih selesa untuk anak", "ac")
card3 = lambda: st_card(3, "Masuk kampus", "Semua barang diangkut masuk", "stairs")
SEGS = [
    dict(clip=T, t=0, dur=5.8, cy=330, states=[(lambda: st_hook(0), 0)], pill=("DUA LORI", 1.6),
         subs=[("Alhamdulillah, hari ini dua lori datang ke kampus kita.", 0.1, 5.7)]),
    dict(clip="V120958", t=4.0, dur=5.0, cy=380, audio=(T, 5.8), states=[(lambda: st_hook(0), 0), (lambda: st_hook(1), 2.6)],
         pill=("LORI 1", 0), subs=[("Pertama, lori SPC flooring...", 0.4, 4.9)]),
    dict(clip="V120909", t=1.0, dur=3.8, cy=300, audio=(T, 10.8), states=[(lambda: st_hook(1), 0), (lambda: st_hook(2), 2.4)],
         pill=("LORI 2", 0), subs=[("...dan lori kedua, aircond!", 0.2, 3.7)]),
    dict(clip="V120958", t=18.0, dur=4.0, cy=400, vol=0.5, states=[(card1, 0)], pill=("SPC FLOORING", 0.3)),
    dict(clip="V121210", t=0.5, dur=3.0, cy=420, vol=0.5, states=[(card1, 0)], pill=("SPC FLOORING", 0)),
    dict(clip="V120553", t=0.5, dur=3.0, cy=420, vol=0.5, states=[(card1, 0)], pill=("SPC FLOORING", 0)),
    dict(clip="V121106", t=22.0, dur=3.5, cy=250, vol=0.5, states=[(card2, 0)], pill=("AIRCOND BARU", 0.3)),
    dict(clip="V122517", t=3.6, dur=6.0, cy=450, vol=1, states=[(card2, 0)], pill=("AIRCOND BARU", 0),
         subs=[("Ini aircond kita.", 0.3, 2.0), ("Semua ni aircond yang baru!", 2.9, 5.9)]),
    dict(clip="V120909", t=19.0, dur=2.5, cy=350, vol=0.5, states=[(card2, 0)], pill=("AIRCOND BARU", 0)),
    dict(clip="V121159", t=13.5, dur=4.5, cy=250, vol=0.5, states=[(card3, 0)], pill=("KERJA BERMULA", 0.3)),
    dict(clip=T, t=19.2, dur=12.8, cy=330,
         states=[(lambda: st_status(0, 0), 0), (lambda: st_status(1, 1), 0.5), (lambda: st_status(2, 2), 1.0),
                 (lambda: st_status(2, 3), 2.0), (lambda: st_status(2, 4), 8.0), (lambda: st_status(2, 5), 10.0)],
         pill=("SETERUSNYA", 0.3),
         subs=[("Seterusnya, kami akan pasang semua aircond dan SPC flooring...", 0.1, 6.5),
               ("...bersama kipas dan lampu.", 6.6, 10.6), ("Jangan lupa tunggu update seterusnya!", 11.0, 12.8)]),
    dict(img=f"{RB}/endcard_reno.jpg", dur=6.1),
]

if __name__ == "__main__":
    endcard(f"{RB}/endcard_reno.jpg", extra="Follow untuk Update Renovasi #2!")
    tot = sum(s["dur"] for s in SEGS); assert abs(tot - 60) < 0.05, tot
    parts = [seg(f"r{i:02d}", s) for i, s in enumerate(SEGS)]
    lst = f"{RB}/list.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    out = f"{ROOT}/out/v5_update_renovasi_1.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out])
    print(out, tot)

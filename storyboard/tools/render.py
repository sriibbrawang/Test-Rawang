"""Render the 4 SRIIBB TikTok videos from the outreach footage.
Usage: python3 -I render.py [v1 v2 v3 v4]
"""
import os, sys, json, subprocess, hashlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
DL = f"{ROOT}/dl"; TMP = f"{ROOT}/build"; OUT = f"{ROOT}/out"
os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 30
GREEN = (25, 61, 33); YELLOW = (247, 223, 75); WHITE = (255, 255, 255)
F_XB = f"{ROOT}/fonts/Poppins-ExtraBold.ttf"; F_B = f"{ROOT}/fonts/Poppins-Bold.ttf"; F_SB = f"{ROOT}/fonts/Poppins-SemiBold.ttf"

def font(p, s): return ImageFont.truetype(p, s)

def wrap(draw, text, fnt, maxw):
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=fnt) <= maxw: cur = t
            else:
                if cur: lines.append(cur)
                cur = w
        lines.append(cur)
    return lines

STYLES = {
    # kind: font, size, fg, box, stroke
    "hook":  (F_XB, 70, WHITE, GREEN + (240,), 0),
    "label": (F_XB, 60, GREEN, YELLOW + (255,), 0),
    "info":  (F_B, 54, GREEN, (255, 255, 255, 240), 0),
    "big":   (F_XB, 92, WHITE, None, 9),
    "sub":   (F_SB, 50, WHITE, None, 6),
    "subq":  (F_SB, 50, YELLOW, None, 6),   # other speaker
}

def text_png(kind, text, y, path):
    fp, size, fg, box, stroke = STYLES[kind]
    fnt = font(fp, size)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    maxw = 880
    lines = wrap(d, text, fnt, maxw)
    lh = int(size * 1.25)
    widths = [d.textlength(l, font=fnt) for l in lines]
    th = lh * len(lines)
    if box:
        pad_x, pad_y = 38, 24
        bw = max(widths) + 2 * pad_x; bh = th + 2 * pad_y
        x0 = (W - bw) / 2
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(shadow)
        sd.rounded_rectangle([x0 + 6, y + 10, x0 + bw + 6, y + bh + 10], 28, fill=(0, 0, 0, 110))
        img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(10)))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([x0, y, x0 + bw, y + bh], 28, fill=box)
        if kind == "info":
            d.rounded_rectangle([x0, y, x0 + 16, y + bh], 8, fill=YELLOW + (255,))
        ty = y + pad_y
    else:
        ty = y
    for l, lw in zip(lines, widths):
        d.text(((W - lw) / 2, ty - size * 0.08), l, font=fnt, fill=fg,
               stroke_width=stroke, stroke_fill=(0, 0, 0))
        ty += lh
    img.save(path)

def endcard(path, extra=None):
    img = Image.new("RGB", (W, H), GREEN)
    # soft radial-ish gradient
    g = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(g)
    gd.ellipse([-300, -200, W + 300, 1100], fill=90)
    g = g.filter(ImageFilter.GaussianBlur(160))
    img = Image.composite(Image.new("RGB", (W, H), (60, 120, 70)), img, g)
    d = ImageDraw.Draw(img)
    y = 190
    if extra:
        f = font(F_XB, 50)
        for l in wrap(d, extra, f, 900):
            lw = d.textlength(l, font=f); d.text(((W - lw) / 2, y), l, font=f, fill=YELLOW); y += 64
        y += 20
    logo = Image.open(f"{ROOT}/assets/logo.png")
    ls = 480 if extra else 540
    logo = logo.resize((ls, int(ls * logo.height / logo.width)), Image.LANCZOS)
    # white disc behind logo
    disc = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(disc)
    cx, cy = W // 2, y + logo.height // 2
    img = img.convert("RGBA"); img.alpha_composite(logo, (cx - logo.width // 2, y))
    d = ImageDraw.Draw(img)
    y += logo.height + 30
    f = font(F_XB, 50)
    for l in wrap(d, "SEKOLAH RENDAH INTEGRASI ISLAM BRAINY BUNCH", f, 920):
        lw = d.textlength(l, font=f); d.text(((W - lw) / 2, y), l, font=f, fill=WHITE); y += 64
    y += 22
    f = font(F_XB, 52); t = "PENDAFTARAN 2027 DIBUKA"; lw = d.textlength(t, font=f)
    d.rounded_rectangle([(W - lw) / 2 - 36, y, (W + lw) / 2 + 36, y + 92], 46, fill=YELLOW)
    d.text(((W - lw) / 2, y + 10), t, font=f, fill=GREEN); y += 130
    f = font(F_SB, 40)
    for t in ["Kurikulum KPM  •  DLP", "Waktu sekolah: 7.30 pagi – 5.00 petang"]:
        lw = d.textlength(t, font=f); d.text(((W - lw) / 2, y), t, font=f, fill=WHITE); y += 58
    y += 14
    f = font(F_SB, 36)
    for t in ["No. 6 & 7, Jalan Maisons 2,", "Pusat Perdagangan Maisons,", "48000 Rawang, Selangor"]:
        lw = d.textlength(t, font=f); d.text(((W - lw) / 2, y), t, font=f, fill=(225, 235, 225)); y += 50
    y += 12
    f = font(F_XB, 44); t = "Kejayaan Dunia Akhirat"
    lw = d.textlength(t, font=f); d.text(((W - lw) / 2, y), t, font=f, fill=YELLOW)
    img.convert("RGB").save(path, quality=95)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(" ".join(cmd)); print(r.stderr[-3000:]); sys.exit(1)

def base_filter(s):
    mode = s.get("mode", "full")
    pre = ""
    for i, (x, y, w, h) in enumerate(s.get("blur", [])):
        pre += f"split[m{i}][r{i}];[r{i}]crop={w}:{h}:{x}:{y},boxblur=25:3[b{i}];[m{i}][b{i}]overlay={x}:{y},"
    if mode == "full":
        f = f"{pre}scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
    elif mode == "zoom":
        cw, ch, cx, cy = s["crop"]
        f = f"{pre}crop={cw}:{ch}:{cx}:{cy},scale={W}:{H}"
    elif mode == "fill":
        cy, ch = s["band"]
        f = (f"{pre}split[fa][fb];[fa]scale={W}:{H},boxblur=40:3,eq=brightness=-0.12[bg];"
             f"[fb]crop={W}:{ch}:0:{cy}[fg];[bg][fg]overlay=0:{(H - ch) // 2}")
    if s.get("kb"):
        z = s["kb"]
        f += (f",scale={W*2}:{H*2},zoompan=z='1+{z}*on/{int(s['dur']*FPS)}':x='iw/2-(iw/zoom/2)':"
              f"y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}")
    return f + f",fps={FPS},setsar=1"

def render_segment(s, idx, vid):
    key = hashlib.md5(json.dumps(s, sort_keys=True).encode()).hexdigest()[:10]
    out = f"{TMP}/{vid}_{idx:02d}_{key}.mp4"
    if os.path.exists(out): return out
    dur = s["dur"]
    cmd = ["ffmpeg", "-v", "error", "-y"]
    if "clip" in s:
        cmd += ["-ss", str(s["t"]), "-t", str(dur), "-i", f"{DL}/{s['clip']}.mp4"]
    else:  # still image
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", s["img"]]
    n_in = 1
    a_idx = None
    if "audio" in s:   # audio override (clip, start)
        ac, at = s["audio"]
        cmd += ["-ss", str(at), "-t", str(dur), "-i", f"{DL}/{ac}.mp4"]; a_idx = n_in; n_in += 1
    elif "clip" in s:
        a_idx = 0
    if a_idx is None or s.get("vol", 1) == 0:
        cmd += ["-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo"]; a_idx = n_in; n_in += 1; vol = 1
    else:
        vol = s.get("vol", 1)
    texts = s.get("texts", [])
    for j, tx in enumerate(texts):
        p = f"{TMP}/txt_{vid}_{idx:02d}_{j}.png"
        text_png(tx[0], tx[1], tx[4] if len(tx) > 4 else DEFAULT_Y[tx[0]], p)
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", p]
    fc = f"[0:v]{base_filter(s)}[v0]"
    for j, tx in enumerate(texts):
        a, b = tx[2], min(tx[3], dur)
        fc += (f";[{n_in + j}:v]format=rgba,fade=in:st={a}:d=0.18:alpha=1,"
               f"fade=out:st={max(a, b - 0.12)}:d=0.12:alpha=1[t{j}]"
               f";[v{j}][t{j}]overlay=0:0:enable='between(t,{a},{b})'[v{j+1}]")
    vlast = f"[v{len(texts)}]"
    fc += f";{vlast}format=yuv420p[vout]"
    fc += (f";[{a_idx}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},"
           f"apad,atrim=0:{dur},afade=in:d=0.04,afade=out:st={dur-0.06}:d=0.06[aout]")
    cmd += ["-filter_complex", fc, "-map", "[vout]", "-map", "[aout]", "-t", str(dur),
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out]
    run(cmd)
    return out

DEFAULT_Y = {"hook": 300, "label": 300, "info": 1080, "big": 700, "sub": 1290, "subq": 1290}

def render_video(vid, segs):
    parts = [render_segment(s, i, vid) for i, s in enumerate(segs)]
    total = sum(s["dur"] for s in segs)
    lst = f"{TMP}/{vid}_list.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    cat = f"{TMP}/{vid}_concat.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", cat])
    # watermark (not on end card)
    end_start = total - segs[-1]["dur"] if segs[-1].get("img", "").endswith("endcard.jpg") or "endcard" in segs[-1].get("img", "") else total
    wm = f"{TMP}/wm.png"
    if not os.path.exists(wm):
        lg = Image.open(f"{ROOT}/assets/logo.png"); lg = lg.resize((150, int(150 * lg.height / lg.width)), Image.LANCZOS)
        c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c.alpha_composite(lg, (40, 150)); c.save(wm)
    out = f"{OUT}/{vid}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", cat, "-loop", "1", "-i", wm, "-filter_complex",
         f"[0:v][1:v]overlay=0:0:shortest=1:enable='lt(t,{end_start})',format=yuv420p[v];" +
         ("[0:a]loudnorm=I=-14:TP=-1.5:LRA=11[a]" if not vid.startswith("v1") else "[0:a]volume=1.0[a]"),
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
         "-profile:v", "high", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
         "-t", str(total), out])
    print(vid, "->", out, f"{total:.1f}s")

if __name__ == "__main__":
    sys.path.insert(0, ROOT)
    from edl import VIDEOS, prepare
    prepare(endcard)
    for v in (sys.argv[1:] or list(VIDEOS)):
        render_video(v, VIDEOS[v])

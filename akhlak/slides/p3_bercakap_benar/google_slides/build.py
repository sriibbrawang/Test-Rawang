"""Build a PPTX from rendered slide images, with clickable video posters and link pills.
Usage: python3 build.py <pngdir> <out.pptx> [--embed-video]
"""
import json, os, sys
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Emu

pngdir, outp = sys.argv[1], sys.argv[2]
embed = '--embed-video' in sys.argv
S = '/tmp/claude-0/-home-user-Test-Rawang/a2869492-f02d-50b5-bdf1-8f886fd5f8b1/scratchpad'
VID = {
    'r05-induksi': ('1P4xYzMRDDyPVDsRcHAmII0a7dBxOr7l-', S + '/p4/up/induksi_tiktok.mp4'),
    'r15-kuiz-patung': ('1gPXehMDxV4wlLU0bDelyC_JWuDcbXVgZ', S + '/p4/up/kuiz_anak_patung.mp4'),
    'r16-kuiz-pasu': ('1zI7dkjT0fX3GUYASuX4I6lqdLnYJyrCf', S + '/p4/up/kuiz_pasu_bunga.mp4'),
}
meta = json.load(open(os.path.join(pngdir, 'meta.json')))
work = os.path.join(pngdir, 'jpg')
os.makedirs(work, exist_ok=True)

prs = Presentation()
prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)
K = 12192000 / 1920  # EMU per px
blank = prs.slide_layouts[6]


def play_icon(img, box):
    d = ImageDraw.Draw(img, 'RGBA')
    cx, cy = box['x'] + box['w'] / 2, box['y'] + box['h'] / 2
    r = 90
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(14, 84, 89, 215), outline=(247, 210, 62, 255), width=8)
    d.polygon([(cx - 30, cy - 48), (cx - 30, cy + 48), (cx + 52, cy)], fill=(255, 255, 255, 255))


def add_pic(slide, path, x, y, w, h, link=None):
    p = slide.shapes.add_picture(path, Emu(int(x * K)), Emu(int(y * K)), Emu(int(w * K)), Emu(int(h * K)))
    if link:
        p.click_action.hyperlink.address = link
    return p


for s in meta:
    states = ['a', 'b'] if s['frags'] else ['a']
    for st in states:
        img = Image.open(os.path.join(pngdir, f"{s['n']}{st}.png")).convert('RGB')
        vid = VID.get(s['id'])
        if vid and not embed:
            for v in s['videos']:
                play_icon(img, v)
        bg = os.path.join(work, f"{s['n']}{st}.jpg")
        img.save(bg, quality=88)
        slide = prs.slides.add_slide(blank)
        add_pic(slide, bg, 0, 0, 1920, 1080)
        if vid:
            for i, v in enumerate(s['videos']):
                if embed:
                    poster = os.path.join(work, f"{s['n']}{st}_poster.jpg")
                    img.crop((int(v['x']), int(v['y']), int(v['x'] + v['w']), int(v['y'] + v['h']))).save(poster, quality=90)
                    slide.shapes.add_movie(vid[1], Emu(int(v['x'] * K)), Emu(int(v['y'] * K)), Emu(int(v['w'] * K)), Emu(int(v['h'] * K)), poster_frame_image=poster, mime_type='video/mp4')
                else:
                    crop = os.path.join(work, f"{s['n']}{st}_v{i}.jpg")
                    img.crop((int(v['x']), int(v['y']), int(v['x'] + v['w']), int(v['y'] + v['h']))).save(crop, quality=90)
                    add_pic(slide, crop, v['x'], v['y'], v['w'], v['h'], f"https://drive.google.com/file/d/{vid[0]}/view")
        for i, l in enumerate(s['links']):
            pad = 14
            x0, y0 = max(0, l['x'] - pad), max(0, l['y'] - pad)
            x1, y1 = min(1920, l['x'] + l['w'] + pad), min(1080, l['y'] + l['h'] + pad)
            crop = os.path.join(work, f"{s['n']}{st}_l{i}.jpg")
            img.crop((int(x0), int(y0), int(x1), int(y1))).save(crop, quality=92)
            add_pic(slide, crop, int(x0), int(y0), int(x1) - int(x0), int(y1) - int(y0), l['href'])
        notes = s['notes'].strip()
        if st == 'a' and len(states) == 2:
            notes = '[Soalan - slaid seterusnya tunjuk jawapan]\n' + notes
        elif st == 'b':
            notes = '[Jawapan]\n' + notes
        if vid and not embed:
            notes = '[Klik gambar video untuk main video dari Google Drive]\n' + notes
        slide.notes_slide.notes_text_frame.text = notes

prs.save(outp)
print(outp, os.path.getsize(outp), len(prs.slides.__iter__.__self__._sldIdLst))

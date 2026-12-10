"""Build an animated PPTX: static background + one picture per animated element.
Usage: python3 build2.py <laydir> <out.pptx> [--embed-video]
Entrance (rise/fade -> fade in, pop -> zoom in) plays on slide start; each .fragment appears on click.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Emu
from anim import attach

laydir, outp = sys.argv[1], sys.argv[2]
embed = '--embed-video' in sys.argv
S = '/tmp/claude-0/-home-user-Test-Rawang/a2869492-f02d-50b5-bdf1-8f886fd5f8b1/scratchpad'
VID = {
    'r05-induksi': ('1vBLDJ6AQA6ssgWNruAEzZUFMafGkpjg-', S + '/p4/up/induksi_tiktok.mp4'),
    'r15-kuiz-patung': ('1NALJ5mof9-OaumTWH7ozvg3kSQTIceSG', S + '/p4/up/kuiz_anak_patung.mp4'),
    'r16-kuiz-pasu': ('1ja2CRETt-LWiFUqx1u7APMIlXkxsEvNL', S + '/p4/up/kuiz_pasu_bunga.mp4'),
}
meta = json.load(open(os.path.join(laydir, 'meta.json')))
work = os.path.join(laydir, 'out')
os.makedirs(work, exist_ok=True)
prs = Presentation()
prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)
K = 12192000 / 1920
EFFECT = {'rise': ('fade', 400), 'fade': ('fade', 400), 'pop': ('zoom', 450), 'frag': ('fade', 350)}


def E(v):
    return Emu(int(round(v * K)))


def play_icon(img, cx, cy):
    d = ImageDraw.Draw(img, 'RGBA')
    r = 90
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(14, 84, 89, 215), outline=(247, 210, 62, 255), width=8)
    d.polygon([(cx - 30, cy - 48), (cx - 30, cy + 48), (cx + 52, cy)], fill=(255, 255, 255, 255))


for s in meta:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = os.path.join(work, f"{s['n']}_bg.jpg")
    Image.open(os.path.join(laydir, f"{s['n']}_bg.png")).convert('RGB').save(bg, quality=88)
    slide.shapes.add_picture(bg, 0, 0, prs.slide_width, prs.slide_height)
    vid = VID.get(s['id'])
    spid = {}
    for L in sorted(s['layers'], key=lambda L: L['kind'] == 'static'):
        src = os.path.join(laydir, f"{s['n']}_L{L['idx']}.png")
        img = Image.open(src).convert('RGBA')
        c = L['clip']
        bbox = img.getbbox()  # trim fully transparent margins
        if bbox is None:
            continue
        if L.get('video') and vid and not embed:
            v = L['video']
            play_icon(img, v['x'] + v['w'] / 2 - c['x'], v['y'] + v['h'] / 2 - c['y'])
        img = img.crop(bbox)
        x, y = c['x'] + bbox[0], c['y'] + bbox[1]
        dst = os.path.join(work, f"{s['n']}_L{L['idx']}.png")
        img.save(dst, optimize=True)
        if os.path.getsize(dst) > 150000:  # big photo layer: flatten onto the static background, save as JPEG
            base = Image.open(os.path.join(laydir, f"{s['n']}_bg.png")).convert('RGBA').crop((x, y, x + img.width, y + img.height))
            base.alpha_composite(img)
            os.remove(dst)
            dst = dst[:-4] + '.jpg'
            base.convert('RGB').save(dst, quality=86)
        pic = slide.shapes.add_picture(dst, E(x), E(y), E(img.width), E(img.height))
        href = L.get('href')
        if L.get('video') and vid and not embed:
            href = f"https://drive.google.com/file/d/{vid[0]}/view"
        if href:
            pic.click_action.hyperlink.address = href
        spid[L['idx']] = pic.shape_id
        if L.get('video') and vid and embed:
            v = L['video']
            poster = os.path.join(work, f"{s['n']}_poster.jpg")
            Image.open(src).convert('RGB').crop((int(v['x'] - c['x']), int(v['y'] - c['y']), int(v['x'] - c['x'] + v['w']), int(v['y'] - c['y'] + v['h']))).save(poster, quality=90)
            mv = slide.shapes.add_movie(vid[1], E(v['x']), E(v['y']), E(v['w']), E(v['h']), poster_frame_image=poster, mime_type='video/mp4')
            L['movie'] = mv.shape_id
    # timing
    load, clicks = [], []
    layers = [L for L in s['layers'] if L['idx'] in spid]
    byidx = {L['idx']: L for L in layers}
    ent = sorted([L for L in layers if L['kind'] not in ('frag', 'link')], key=lambda L: (L['delay'], L['idx']))
    ent = [L for L in ent if L['kind'] != 'static']
    prev_delay = None
    for L in ent:
        eff, dur = EFFECT[L['kind']]
        node = 'with' if prev_delay == L['delay'] else 'after'
        load.append({'spid': spid[L['idx']], 'effect': eff, 'dur': dur, 'node': node})
        if L.get('movie'):
            load.append({'spid': L['movie'], 'effect': eff, 'dur': dur, 'node': 'with'})
        prev_delay = L['delay']
    for L in layers:
        if L['kind'] == 'link':  # follows its parent pill
            par = byidx.get(int(L['parent'])) if L.get('parent') not in (None, '') else None
            if par is not None and par['kind'] != 'frag':
                load.append({'spid': spid[L['idx']], 'effect': 'fade', 'dur': 400, 'node': 'with'})
    for L in sorted([L for L in layers if L['kind'] == 'frag'], key=lambda L: L['idx']):
        clicks.append({'trigger': 'click', 'items': [{'spid': spid[L['idx']], 'effect': 'fade', 'dur': 350}]})
    groups = ([{'trigger': 'load', 'items': load}] if load else []) + clicks
    attach(slide, groups)
    notes = s['notes'].strip()
    if vid and not embed:
        notes = '[Klik gambar video untuk main video dari Google Drive]\n' + notes
    if clicks:
        notes = f'[{len(clicks)} klik untuk tunjuk jawapan satu per satu]\n' + notes
    slide.notes_slide.notes_text_frame.text = notes

prs.save(outp)
print(outp, os.path.getsize(outp), len(meta))

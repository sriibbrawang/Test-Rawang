#!/usr/bin/env python3
"""Build the Google Apps Script project for Pelajaran 2: Fadhilat & Akibat Menziarahi Rakan."""
import base64, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, 'src')                      # templates, Code.gs, compressed images in src/img
AK = os.path.dirname(os.path.dirname(HERE))         # akhlak/
DECK = os.path.join(AK, 'slides', 'p2_fadhilat', 'project')
KUIZ = os.path.join(AK, 'slides', 'kuiz')
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
os.makedirs(OUT, exist_ok=True)

BLOB = {
    'd01f91bc4168ac530c6290989eb0cd32': 'logo',
    '343a45f37355206dd2c9d5d02d09eba3': 'doa',
    'bba4b8eaa6c086efc8053f00bb93bde0': 'cover',
    '3d2435b71ae77a7112c209cc7ac53749': 'rumusan',
    '97b74bd1e8b7a575e1b36a053ef1b3c9': 'still_f',
    'e56ba106c177d4d5fbdffd8f35c0568b': 'still_a',
    '7c23836015dcdba6c86e989107531d86': 'still_a2',
    '627cb4986dfb37ebc79d1074670c5946': 'still_s3',
}
VIDEO = {'a7f9b3d3fb69427778b9b30ff787ecd4': 'fadhilat', '5b232938e57df730f41af254898c6112': 'akibat'}
LINKS = {
    'https://claude.ai/artifact/2rTV1izEbYfknEiMJ3U1XL': 'game1',
    'https://claude.ai/artifact/MKUGxDx6hXQWryUBQ6vM2x': 'game2',
    'https://claude.ai/artifact/PRawsjdjyFdQJGpEgVEYJg': 'latihan',
}
ICON = {
    'Users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    'Lightbulb': '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
    'Star': '<polygon fill="currentColor" points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>',
    'Chat': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    'ThumbsUp': '<path d="M7 10v12"/><path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2a3.13 3.13 0 0 1 3 3.88Z"/>',
    'Warning': '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
    'Home': '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>',
}
PIX = 'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='

def icon(m):
    name, style = m.group(1), m.group(2)
    return ('<svg class="xi" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round" style="%s">%s</svg>' % (style, ICON[name]))

def slide(html):
    html = re.sub(r'<x-icon name="(\w+)" style="([^"]*)"></x-icon>', icon, html)
    # video posters
    def vid(m):
        return 'src="%s" data-img="%s" data-vid="%s"' % (PIX, BLOB[m.group(1)], VIDEO[m.group(2)])
    html = re.sub(r'src="/_blob/(\w+)" data-video="/_blob/(\w+)" data-video-sound="on" data-video-start="click"', vid, html)
    html = re.sub(r'src="/_blob/(\w+)"', lambda m: 'src="%s" data-img="%s"' % (PIX, BLOB[m.group(1)]), html)
    for u, k in LINKS.items():
        html = html.replace('href="%s"' % u, 'href="#" data-page="%s" target="_blank"' % k)
    assert '/_blob/' not in html and 'x-icon' not in html and 'claude.ai' not in html, html[:80]
    return html

order = json.load(open(os.path.join(DECK, 'deck.json')))
ids = order.get('slides') or order.get('order')
if ids and isinstance(ids[0], dict):
    ids = [s.get('id') or s.get('file') for s in ids]
files = [os.path.join(DECK, 'slides', (i if i.endswith('.html') else i + '.html')) for i in ids]
slides = '\n'.join(slide(open(f, encoding='utf-8').read()) for f in files)
css = open(os.path.join(DECK, 'deck.css'), encoding='utf-8').read()

tpl = open(os.path.join(S, 'Deck.tpl.html'), encoding='utf-8').read()
deck = tpl.replace('/*DECK_CSS*/', css).replace('<!--SLIDES-->', slides)
open(os.path.join(OUT, 'Deck.html'), 'w', encoding='utf-8').write(deck)

# Images.html: one script that holds the pictures, kept apart so Deck.html stays readable
imgs = {}
for k in sorted(set(BLOB.values())):
    for ext, mime in (('jpg', 'image/jpeg'), ('png', 'image/png')):
        p = os.path.join(S, 'img', '%s.%s' % (k, ext))
        if os.path.exists(p):
            imgs[k] = 'data:%s;base64,%s' % (mime, base64.b64encode(open(p, 'rb').read()).decode())
open(os.path.join(OUT, 'Images.html'), 'w').write('<script>\nvar IMG = ' + json.dumps(imgs, indent=0) + ';\n</script>\n')

for src, dst in (('susun-kad-rakan.html', 'Permainan1.html'),
                 ('permainan-siapa.html', 'Permainan2.html'),
                 ('latihan-fadhilat-rakan.html', 'Latihan.html')):
    h = open(os.path.join(KUIZ, src), encoding='utf-8').read()
    assert '<?' not in h
    open(os.path.join(OUT, dst), 'w', encoding='utf-8').write(h)
for f in ('Code.gs', 'appsscript.json'):
    shutil.copy(os.path.join(S, f), os.path.join(OUT, f))
print('slides', len(files), {f: os.path.getsize(os.path.join(OUT, f)) for f in sorted(os.listdir(OUT))})

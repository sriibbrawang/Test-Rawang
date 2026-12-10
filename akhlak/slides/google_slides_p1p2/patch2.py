"""Revision 2: video backup pill, worksheet slides, Drive PDF links (replaces Claude worksheet links)."""
import json, re, os, sys
G = sys.argv[1]
DV = 'https://drive.google.com/file/d/%s/view'
VIDS = {
    'A': {'a14-hafazan': '1lsNiex9FnhzvL8d7THmOqT3f1EaVfmI7'},
    'B': {'b05-doa': '1lsNiex9FnhzvL8d7THmOqT3f1EaVfmI7'},
    'C': {'p04-induksi': '120SyXTJmgkxeiGq4QtKdvnbbCjTkZ0n3', 'p07-situasi1': '15JuQhad1JXIGHrB0kdu7f87vnO5k-R46',
          'p09-situasi2': '1ZZI_U0MDiXThGkfmGoTDhqzveL62AQW2', 'p12-situasi3': '1Bdv5gGsNhtI3wV6M5t4J_ZV-BlcajE7o'},
    'D': {'q05-induksi': '1gwSuLXuarajqe7sw1vy1Zq7a15lxjqZT', 'q09-lakonan-ali': '176zBnnvlPIqhDxokppJ8ahtXaagPcbpE'},
}
PDF = {'A': '12O_27UDZMBkHxgl_7YOtvA-OaoRdpVHY', 'B': '1D-BB5PwFUPoVSNIr5_xzukAJ4b908Flj',
       'C': '19Hmlffmo1o6KuPNBuGw_kyFfpL-u-Yk7', 'D': '1VpH8pZzBtWXmYoUxVgp6GauIydoOamXu'}
LOGO = {'B': '2ea46c9fffa7cc9e6471aa2578b69c83', 'C': 'b3c05c9dad0bf25098cb01573c89d5e9', 'D': 'd01f91bc4168ac530c6290989eb0cd32'}
PENCIL = [l.split('\t')[2] for l in open('/mnt/skills/examples/iphone-widget-builder/phosphor/drawings.tsv') if l.startswith('pencilsimple\t')][0]
PILL = ('font-size:34px;font-weight:700;background:#F7D23E;border-radius:60px;padding:2px 44px 12px;'
        'box-shadow:0 6px 0 #C9A21A;direction:rtl;white-space:nowrap;margin:0')


def path(d, sid):
    return f'{G}/{d}/project/slides/{sid}.html'


def rd(d, sid):
    return open(path(d, sid)).read()


def wr(d, sid, t):
    open(path(d, sid), 'w').write(t)


def sub1(t, a, b):
    assert t.count(a) == 1, (a[:60], t.count(a))
    return t.replace(a, b)


def add_after(d, after, new_ids):
    p = f'{G}/{d}/project/deck.json'
    j = json.load(open(p))
    i = j['order'].index(after)
    j['order'][i + 1:i + 1] = new_ids
    json.dump(j, open(p, 'w'), ensure_ascii=False, indent=1)


# 1. video slides: shrink video, add backup pill at the bottom
for d, m in VIDS.items():
    for sid, fid in m.items():
        t = rd(d, sid)
        t = t.replace('width:1420px;height:780px', 'width:1260px;height:700px').replace('width:1400px;height:780px', 'width:1240px;height:700px')
        t = t.replace('width:1420px;height:799px', 'width:1244px;height:700px')
        pill = (f'<p class="fade d2" style="position:absolute;left:50%;bottom:26px;transform:translateX(-50%);{PILL}">'
                f'<a href="{DV % fid}" style="color:#0E5459">کليک د سيني جک ۏيديو تيدق برمولا</a></p>\n')
        t = t.replace('<aside>', pill + '<aside>', 1) if '<aside>' in t else t.replace('</section>', pill + '</section>', 1)
        wr(d, sid, t)

# 2. worksheet links -> Drive PDF / next slides
t = rd('A', 'a15-misi')
wr('A', 'a15-misi', sub1(t, 'https://claude.ai/artifact/QuaRvejHpb4as55gzvAFZR', DV % PDF['A']))

t = rd('B', 'b15b-latihan')
t = sub1(t, '<a href="https://claude.ai/artifact/HepJjCmaFjsjzMcFQvvck9">بوک لمبرن کرجا</a>', 'جواب د سلايد برايکوتڽ')
t = sub1(t, '<a href="https://claude.ai/artifact/HepJjCmaFjsjzMcFQvvck9#pdf">ڤاڤرن اونتوق دچيتق</a>', f'<a href="{DV % PDF["B"]}">ڤاڤرن اونتوق دچيتق (PDF)</a>')
wr('B', 'b15b-latihan', t)

t = rd('C', 'p16-latihan')
t = sub1(t, '<a href="https://claude.ai/artifact/UyWqaZpMGeEcczhrEG4CGQ" style="color:#F7D23E">بوک لمبارن کرجا</a>',
         f'<a href="{DV % PDF["C"]}" style="color:#F7D23E">ڤاڤرن اونتوق دچيتق (PDF)</a>')
wr('C', 'p16-latihan', t)
for d, sid, art in [('C', 'p16c-ws-c', 'UyWqaZpMGeEcczhrEG4CGQ'), ('D', 'q16-ws-c', 'PRawsjdjyFdQJGpEgVEYJg')]:
    t = rd(d, sid)
    t = re.sub(r'<p class="j c fade d3"[^\n]*' + art + r'[^\n]*</p>\n', '', t)
    assert art not in t
    wr(d, sid, t)


# 3. new slides
def head(sid, d, title, cls=''):
    c = f' class="{cls}"' if cls else ''
    return (f'<section id="{sid}"{c}>\n<div class="logo"><img src="/_blob/{LOGO[d]}" alt="Logo SRIIBB" style="width:136px;height:136px;object-fit:contain"></div>\n'
            f'<div class="head"><p class="title">{title}</p></div>\n')


def ws_d(d, sid, lbl, ins):
    return (head(sid, d, f'{lbl}: بهاݢين د', 'cream') +
            '<div class="body" style="gap:30px">\n'
            f'<p class="secp fade">{ins}</p>\n'
            '<div class="rise d1" style="width:1500px;height:560px;border:7px dashed #0E5459;border-radius:36px;background:#FFFFFF;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px">'
            f'<svg viewBox="0 0 256 256" style="display:block;color:#0E5459;width:150px;height:150px;opacity:.35"><path fill="currentColor" d="{PENCIL}"/></svg>'
            '<p class="j c" style="font-size:40px;color:#0E5459;opacity:.55;margin:0">رواڠ لوکيسن دالم لمبرن کرجا</p></div>\n'
            f'<p class="j c pop d3" style="{PILL};font-size:38px"><a href="{DV % PDF[d]}" style="color:#0E5459">ڤاڤرن اونتوق دچيتق (PDF)</a></p>\n'
            '</div>\n<aside>Bahagian D: murid lukis dan warnakan dalam lembaran kerja bercetak (halaman 2). Klik butang kuning untuk buka PDF di Google Drive dan cetak.</aside>\n</section>\n')


AR = lambda n: ''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(n))


def row(i, q, chip, cls, fs=''):
    st = f' style="font-size:{fs}"' if fs else ''
    pad = ' style="padding:14px 26px"' if fs else ''
    return f'<div class="wsrow"{pad}><p class="num">{AR(i)}</p><p class="j rr q"{st}>{q}</p><p class="chip {cls} ans fragment">{chip}</p></div>\n'


# B worksheet (P1 Set B) from the Claude worksheet data
BA = [['داڤت ڤهالا', 'f'], ['سوسه هاتي ڤساکيت', 'a'], ['رزقي مورة', 'f'], ['تيدق داڤت رحمة', 'a'], ['ڤساکيت ݢمبيرا', 'f'], ['هاتي کلوارݢ ترݢوريس', 'a'], ['صلة الرحم ارت', 'f']]
BB = [['اورڠ يڠ منزيارهي اورڠ ساکيت اکن منداڤت', 'درڤد الله.', 'ڤهالا'], ['ڤساکيت براس', 'اڤابيلا کيت دتڠ منزيارهي.', 'ݢمبيرا'],
      ['منزيارهي اورڠ ساکيت داڤت مڠرتکن', '.', 'صلة الرحم'], ['جک کيت بيسيڠ، ڤساکيت اکن براس', '.', 'سوسه هاتي']]
BW = ['ڤهالا', 'ݢمبيرا', 'صلة الرحم', 'سوسه هاتي']
BC = [['کيت بوليه منزيارهي ڤساکيت ڤد تڠه مالم.', 's'], ['کيت بري سلام سبلوم ماسوق بيليق ڤساکيت.', 'b'],
      ['کيت مندعاءکن ڤساکيت سݢرا سمبوه.', 'b'], ['کيت برماءين تيليفون دڠن کوات دالم واد.', 's'], ['کيت دودوق ترلالو لاما د روماه ڤساکيت.', 's']]
L = 'لمبرن کرجا'
sa = (head('b15c-ws-a', 'B', f'{L}: بهاݢين أ') + '<div class="body" style="gap:14px;align-items:stretch;justify-content:flex-start">\n'
      '<p class="secp fade" style="align-self:center">اداکه اين فضيلة اتاو عاقبة؟</p>\n' +
      ''.join(row(i + 1, q, 'فضيلة' if k == 'f' else 'عاقبة', 'chipg' if k == 'f' else 'chipr') for i, (q, k) in enumerate(BA)) +
      '</div>\n<aside>Bahagian A. Murid jawab fadhilat atau akibat. Klik untuk tunjuk jawapan satu per satu. Jawapan: 1 fadhilat, 2 akibat, 3 fadhilat, 4 akibat, 5 fadhilat, 6 akibat, 7 fadhilat.</aside>\n</section>\n')
sb = (head('b15d-ws-b', 'B', f'{L}: بهاݢين ب', 'cream') + '<div class="body" style="gap:24px;align-items:stretch;justify-content:flex-start">\n'
      '<p class="secp fade" style="align-self:center">ايسي تمڤت کوسوڠ دڠن ڤرکاتاٴن يڠ بتول.</p>\n'
      '<div class="row fade d2" style="gap:24px">' + ''.join(f'<p class="chip chipt">{w}</p>' for w in BW) + '</div>\n' +
      ''.join(row(i + 1, f'{a} ________ {b}', w, 'chipg', '42px') for i, (a, b, w) in enumerate(BB)) +
      '</div>\n<aside>Bahagian B. Murid pilih perkataan daripada kotak untuk isi tempat kosong. Klik untuk tunjuk jawapan. Jawapan: 1 pahala, 2 gembira, 3 silaturahim, 4 susah hati.</aside>\n</section>\n')
sc = (head('b15e-ws-c', 'B', f'{L}: بهاݢين ج') + '<div class="body" style="gap:22px;align-items:stretch;justify-content:flex-start">\n'
      '<p class="secp fade" style="align-self:center">بتول اتاو ساله؟</p>\n' +
      ''.join(row(i + 1, q, 'بتول' if k == 'b' else 'ساله', 'chipg' if k == 'b' else 'chipr', '42px') for i, (q, k) in enumerate(BC)) +
      '</div>\n<aside>Bahagian C. Murid jawab betul atau salah. Klik untuk tunjuk jawapan. Jawapan: 1 salah, 2 betul, 3 betul, 4 salah, 5 salah.</aside>\n</section>\n')
sd = ws_d('B', 'b15f-ws-d', L, 'لوکيس ساتو فضيلة منزيارهي اورڠ ساکيت دان ورناکن.')
for sid, h in [('b15c-ws-a', sa), ('b15d-ws-b', sb), ('b15e-ws-c', sc), ('b15f-ws-d', sd)]:
    wr('B', sid, h)
add_after('B', 'b15b-latihan', ['b15c-ws-a', 'b15d-ws-b', 'b15e-ws-c', 'b15f-ws-d'])
css = open(f'{G}/C/project/deck.css').read()
extra = '\n'.join(l for l in css.splitlines() if l.startswith(('.wsrow', '.chip', '.secp')))
open(f'{G}/B/project/deck.css', 'a').write('\n' + extra + '\n')

wr('C', 'p16d-ws-d', ws_d('C', 'p16d-ws-d', 'لمبارن کرجا', 'لوکيس ساتو ادب منزيارهي راکن دان ورناکن.'))
add_after('C', 'p16c-ws-c', ['p16d-ws-d'])
wr('D', 'q16d-ws-d', ws_d('D', 'q16d-ws-d', 'لمبارن کرجا', 'لوکيس ساتو فضيلة منزيارهي راکن دان ورناکن.'))
add_after('D', 'q16-ws-c', ['q16d-ws-d'])
print('ok')

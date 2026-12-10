"""Revision 3: Claude game links -> plain quiz slides (cards, answer revealed on click)."""
import json, re, sys
G = sys.argv[1]
LOGO = {'B': '2ea46c9fffa7cc9e6471aa2578b69c83', 'C': 'b3c05c9dad0bf25098cb01573c89d5e9', 'D': 'd01f91bc4168ac530c6290989eb0cd32'}
AR = lambda n: ''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(n))


def p(d, sid):
    return f'{G}/{d}/project/slides/{sid}.html'


def add_after(d, after, ids):
    f = f'{G}/{d}/project/deck.json'
    j = json.load(open(f))
    i = j['order'].index(after)
    j['order'][i + 1:i + 1] = ids
    json.dump(j, open(f, 'w'), ensure_ascii=False, indent=1)


def head(d, sid, title, cls='cream'):
    return (f'<section id="{sid}" class="{cls}">\n<div class="logo"><img src="/_blob/{LOGO[d]}" alt="Logo SRIIBB" style="width:136px;height:136px;object-fit:contain"></div>\n'
            f'<div class="head"><p class="title">{title}</p></div>\n')


CHIP = 'border-radius:60px;padding:2px 34px 12px;font-size:36px;font-weight:700;text-align:center;direction:rtl;line-height:1.5;margin:0;'
COL = {'g': 'background:#2E8B57;color:#FBFAF5;', 'r': 'background:#C23B3E;color:#FBFAF5;', 't': 'background:#0E5459;color:#F7D23E;'}


def sort_quiz(d, sid, title, ask, labels, cards, note):
    """labels: {'f': (text, colour), 'a': (text, colour)}; cards: [(text, key)]"""
    legend = ''.join(f'<p style="{CHIP}{COL[c]}font-size:40px;padding:2px 50px 12px">{t}</p>' for t, c in labels.values())
    tiles = ''
    for t, k in cards:
        lt, lc = labels[k]
        tiles += ('<div style="width:400px;height:250px;box-sizing:border-box;background:#FFFFFF;border:5px solid #0E5459;border-radius:30px;'
                  'display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:20px 16px 18px;box-shadow:0 8px 0 #D8CFAE">'
                  f'<p class="j c" style="font-size:40px;line-height:1.35;margin:0;color:#1D2B2C">{t}</p>'
                  f'<p class="fragment" style="{CHIP}{COL[lc]}">{lt}</p></div>\n')
    return (head(d, sid, title) + '<div class="body" style="gap:26px">\n'
            f'<p class="secp fade" style="margin:0">{ask}</p>\n'
            f'<div class="row fade d1" style="gap:40px;justify-content:center">{legend}</div>\n'
            f'<div class="rise d2" style="display:flex;flex-wrap:wrap;gap:26px 30px;justify-content:center;width:1780px;direction:rtl">\n{tiles}</div>\n'
            f'</div>\n<aside>{note}</aside>\n</section>\n')


def order_quiz(d, sid, title, ask, cards, note):
    rows = ''
    for t, g in cards:
        rows += ('<div class="wsrow" style="padding:10px 26px"><p class="num">؟</p>'
                 f'<p class="j rr q" style="font-size:42px">{t}</p>'
                 f'<p class="chip chipt ans fragment">لڠکه {AR(g)}</p></div>\n')
    return (head(d, sid, title, '') + '<div class="body" style="gap:16px;align-items:stretch;justify-content:flex-start">\n'
            f'<p class="secp fade" style="align-self:center">{ask}</p>\n{rows}</div>\n<aside>{note}</aside>\n</section>\n')


# ---------- B (P1 Set B): susun kad fadhilat / akibat ----------
t = open(p('B', 'b12-susun')).read()
t = t.replace('<a href="https://claude.ai/artifact/9JwiXoSXN7gqeU3VEPoqVT">مولاکن ڤرماءينن</a>', 'جواڤن د سلايد برايکوتڽ')
assert 'claude.ai' not in t
open(p('B', 'b12-susun'), 'w').write(t)
FA = {'f': ('فضيلة', 'g'), 'a': ('عاقبة', 'r')}
open(p('B', 'b12b-kuiz'), 'w').write(sort_quiz('B', 'b12b-kuiz', 'کوءيز: فضيلة اتاو عاقبة؟', 'اڠکت تاڠن: اين فضيلة اتاو عاقبة؟', FA,
    [('داڤت ڤهالا', 'f'), ('سوسه هاتي ڤساکيت', 'a'), ('رزقي مورة', 'f'), ('تيدق داڤت رحمة', 'a'), ('ڤساکيت ݢمبيرا', 'f'),
     ('هاتي کلوارݢ ترݢوريس', 'a'), ('صلة الرحم ارت', 'f')],
    'Kuiz: baca setiap kad, murid angkat tangan atau sebut jawapan: fadhilat atau akibat. Klik untuk tunjuk jawapan satu per satu. Fadhilat: dapat pahala, rezeki murah, pesakit gembira, silaturahim erat. Akibat: susah hati pesakit, tidak dapat rahmat, hati keluarga terguris.'))
add_after('B', 'b12-susun', ['b12b-kuiz'])

# ---------- C (P2 Adab) ----------
t = open(p('C', 'p15-permainan')).read()
t = t.replace('<a href="https://claude.ai/artifact/KQhxdBWcZP1BMdbAfth3Jg" style="color:#0E5459">بوک ڤرماءينن ١</a>', '<span style="color:#0E5459">کوءيز د سلايد برايکوتڽ</span>')
t = t.replace('<a href="https://claude.ai/artifact/UAX2qU7Dngv3SVGraX97f7" style="color:#F7D23E">بوک ڤرماءينن ٢</a>', '<span style="color:#F7D23E">کوءيز د سلايد برايکوتڽ</span>')
t = t.replace('سورت کد کڤد کوتق برادب اتاو تيدق برادب.', 'تکا: برادب اتاو تيدق برادب؟').replace('تکن کد مڠيکوت اوروتن ادب يڠ بتول.', 'تکا لڠکه ادب مڠيکوت اوروتن.')
t = re.sub(r'<aside>.*?</aside>', '<aside>Dua kuiz di slaid berikutnya. Kuiz 1: murid teka beradab atau tidak beradab. Kuiz 2: murid teka urutan langkah ziarah. Klik untuk tunjuk jawapan.</aside>', t, flags=re.S)
assert 'claude.ai' not in t
open(p('C', 'p15-permainan'), 'w').write(t)
BT = {'f': ('برادب', 'g'), 'a': ('تيدق برادب', 'r')}
open(p('C', 'p15a-kuiz1'), 'w').write(sort_quiz('C', 'p15a-kuiz1', 'کوءيز ١: برادب اتاو تيدق؟', 'اڠکت تاڠن: اين برادب اتاو تيدق برادب؟', BT,
    [('بري سلام دهولو', 'f'), ('ماسوق تنڤ سلام', 'a'), ('مينتا ايذين سبلوم ماسوق', 'f'), ('داتڠ تڠه مالم', 'a'),
     ('بريتاهو راکن دهولو', 'f'), ('باچ دعاء', 'f'), ('دودوق سمڤاي لويت مالم', 'a'), ('برکات ڤرکارا يڠ باءيق', 'f')],
    'Kuiz 1: baca setiap kad, murid jawab beradab atau tidak beradab. Klik untuk tunjuk jawapan satu per satu. Tidak beradab: masuk tanpa salam, datang tengah malam, duduk sampai lewat malam. Yang lain beradab.'))
open(p('C', 'p15b-kuiz2'), 'w').write(order_quiz('C', 'p15b-kuiz2', 'کوءيز ٢: سوسون لڠکه زياره', 'اڤ لڠکه يڠ بتول؟ دري مولا هيڠݢ ڤولڠ',
    [('بري سلام', 2), ('ڤولڠ، جاڠن ترلالو لام', 6), ('بريتاهو راکن دهولو', 1), ('باچ دعاء', 4), ('مينتا ايذين سبلوم ماسوق', 3),
     ('ڤيليه وقتو يڠ سسواي', 1), ('برکات ڤرکارا يڠ باءيق', 5)],
    'Kuiz 2: kad disusun bercampur. Tanya murid: langkah ke berapa? Klik untuk tunjuk jawapan. Urutan: 1 beritahu rakan dahulu dan pilih waktu yang sesuai, 2 beri salam, 3 minta izin sebelum masuk, 4 baca doa, 5 berkata perkara yang baik, 6 pulang, jangan terlalu lama.'))
add_after('C', 'p15-permainan', ['p15a-kuiz1', 'p15b-kuiz2'])

# ---------- D (P2 Fadhilat) ----------
t = open(p('D', 'q13-permainan')).read()
t = t.replace('<a href="https://claude.ai/artifact/2rTV1izEbYfknEiMJ3U1XL" style="color:#0E5459">بوک ڤرماءينن ١</a>', '<span style="color:#0E5459">کوءيز د سلايد برايکوتڽ</span>')
t = t.replace('<a href="https://claude.ai/artifact/MKUGxDx6hXQWryUBQ6vM2x" style="color:#F7D23E">بوک ڤرماءينن ٢</a>', '<span style="color:#F7D23E">کوءيز د سلايد برايکوتڽ</span>')
t = t.replace('سرت کد کدالم کوتق فضيلة اتاو عاقبة.', 'تکا: فضيلة اتاو عاقبة؟').replace('سرت کد کڤد تيݢ سهابت اتاو علي.', 'تکا: تيݢ سهابت اتاو علي؟')
t = re.sub(r'<aside>.*?</aside>', '<aside>Dua kuiz di slaid berikutnya. Kuiz 1: fadhilat atau akibat. Kuiz 2: siapa yang buat, tiga sahabat atau Ali. Klik untuk tunjuk jawapan.</aside>', t, flags=re.S)
assert 'claude.ai' not in t, 'D links'
open(p('D', 'q13-permainan'), 'w').write(t)
open(p('D', 'q13a-kuiz1'), 'w').write(sort_quiz('D', 'q13a-kuiz1', 'کوءيز ١: فضيلة اتاو عاقبة؟', 'اڠکت تاڠن: اين فضيلة اتاو عاقبة؟', FA,
    [('ايرت صلة الرحم', 'f'), ('تيدق دريضاءي الله', 'a'), ('توکر فيکيرن', 'f'), ('داڤت ڤهالا', 'f'),
     ('تيدق دسوکاءي راکن', 'a'), ('تاهو خبر بريتا', 'f'), ('کلوارݢ داڤت مالو', 'a'), ('کاسيه سايڠ برتمبه', 'f')],
    'Kuiz 1: baca setiap kad, murid jawab fadhilat atau akibat. Klik untuk tunjuk jawapan. Akibat: tidak diredhai Allah, tidak disukai rakan, keluarga dapat malu. Yang lain fadhilat.'))
open(p('D', 'q13b-kuiz2'), 'w').write(sort_quiz('D', 'q13b-kuiz2', 'کوءيز ٢: سياڤ يڠ بوات؟', 'سياڤ يڠ بوات اين: تيݢ سهابت اتاو علي؟',
    {'f': ('تيݢ سهابت', 't'), 'a': ('علي', 'r')},
    [('بريتاهو امين دهولو', 'f'), ('داتڠ ڤوکول ٩:٣٠ مالم', 'a'), ('بري سلام د ڤينتو', 'f'), ('ماسوق تنڤ ايذين', 'a'),
     ('باچ دعاء ماسوق روماه', 'f'), ('ملومڤت دان بيسيڠ', 'a'), ('ڤولڠ ڤوکول ٥:٣٠ ڤتڠ', 'f'), ('ماءين سمڤاي لويت مالم', 'a')],
    'Kuiz 2: ingat kembali lakonan. Siapa yang buat perbuatan ini, tiga sahabat atau Ali? Klik untuk tunjuk jawapan. Ali: datang 9.30 malam, masuk tanpa izin, melompat dan bising, main sampai lewat malam. Yang lain tiga sahabat.'))
add_after('D', 'q13-permainan', ['q13a-kuiz1', 'q13b-kuiz2'])
print('ok')

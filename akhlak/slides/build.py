"""Builds Set A and Set B Akhlak Tahun 3 Pelajaran 1 slides (.pptx, for Google Slides import)."""
import os, sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

D = os.path.dirname(os.path.abspath(__file__))
A = D + '/assets/'
E = D + '/emoji/'

GREEN = RGBColor(0x1E, 0x7B, 0x3A); DGREEN = RGBColor(0x14, 0x57, 0x29)
YELLOW = RGBColor(0xF7, 0xD2, 0x3E); CREAM = RGBColor(0xFF, 0xFB, 0xEA)
LGREEN = RGBColor(0xE6, 0xF4, 0xE2); LYELLOW = RGBColor(0xFF, 0xF4, 0xC7)
RED = RGBColor(0xC6, 0x28, 0x28); LRED = RGBColor(0xFD, 0xE3, 0xE3)
GREY = RGBColor(0x5F, 0x6B, 0x63); WHITE = RGBColor(0xFF, 0xFF, 0xFF); INK = RGBColor(0x26, 0x32, 0x2A)
PINK = RGBColor(0xFC, 0xE4, 0xEC); BLUE = RGBColor(0xE3, 0xF0, 0xFB)

JAWI = 'Noto Naskh Arabic'; ARAB = 'Amiri'; RUMI = 'Poppins'


def set_font(run, name, size, color, bold=False, italic=False):
    f = run.font; f.size = Pt(size); f.bold = bold; f.italic = italic; f.color.rgb = color; f.name = name
    rPr = run._r.get_or_add_rPr()
    for tag in ('a:latin', 'a:ea', 'a:cs'):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set('typeface', name)


def text(slide, s, x, y, w, h, size=28, color=INK, font=JAWI, bold=False, italic=False,
         align='ctr', rtl=True, anchor='middle', lines=None, spacing=1.0):
    """lines: list of (text, size, color, font, bold, italic, rtl) for multi-paragraph boxes."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.08); tf.margin_top = tf.margin_bottom = Inches(0.03)
    tf.vertical_anchor = {'top': MSO_ANCHOR.TOP, 'middle': MSO_ANCHOR.MIDDLE, 'bottom': MSO_ANCHOR.BOTTOM}[anchor]
    if lines is None:
        lines = [(s, size, color, font, bold, italic, rtl)]
    for i, (t, sz, col, fn, b, it, r) in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {'ctr': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT, 'l': PP_ALIGN.LEFT}[align]
        p.line_spacing = spacing
        if r:
            p._p.get_or_add_pPr().set('rtl', '1')
        run = p.add_run(); run.text = t
        set_font(run, fn, sz, col, b, it)
    return tb


def J(t, sz=28, col=INK, bold=False):  # Jawi line
    return (t, sz, col, JAWI, bold, False, True)


def R(t, sz=14, col=GREY):  # small Rumi helper line
    return (t, sz, col, RUMI, False, True, False)


def AR(t, sz=32, col=DGREEN):  # Arabic (Quran/hadith/doa)
    return (t, sz, col, ARAB, True, False, True)


def box(slide, x, y, w, h, fill, line=None, radius=0.12, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=2.5):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line; s.line.width = Pt(lw)
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    s.shadow.inherit = False
    s.text_frame.text = ''
    return s


def img(slide, path, x, y, w=None, h=None):
    kw = {}
    if w: kw['width'] = Inches(w)
    if h: kw['height'] = Inches(h)
    return slide.shapes.add_picture(path, Inches(x), Inches(y), **kw)


def icon(slide, name, x, y, size):
    return img(slide, E + name + '.png', x, y, w=size, h=size)


class Deck:
    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width = Inches(13.333); self.prs.slide_height = Inches(7.5)
        self.blank = self.prs.slide_layouts[6]

    def slide(self, jawi_title=None, rumi_title=None, bg=CREAM, notes=''):
        s = self.prs.slides.add_slide(self.blank)
        bgf = s.background.fill; bgf.solid(); bgf.fore_color.rgb = bg
        box(s, 0, 0, 13.333, 0.16, GREEN, shape=MSO_SHAPE.RECTANGLE)
        box(s, 0, 7.36, 13.333, 0.14, YELLOW, shape=MSO_SHAPE.RECTANGLE)
        # SRIIBB logo, top right, on every slide
        box(s, 12.02, 0.24, 1.14, 1.14, WHITE, shape=MSO_SHAPE.OVAL)
        img(s, A + 'logo.png', 12.06, 0.27, w=1.06, h=1.06)
        if jawi_title:
            text(s, None, 1.3, 0.22, 10.7, 0.95, lines=[J(jawi_title, 38, GREEN, True)])
        if rumi_title:
            text(s, None, 1.3, 1.08, 10.7, 0.42, lines=[R(rumi_title, 16)])
        if notes:
            s.notes_slide.notes_text_frame.text = notes
        return s

    def save(self, path):
        self.prs.save(path)


# ---------- reusable content ----------
SHORT = [('وقتو سسواي', 'Waktu sesuai'), ('وقتو ڤينديق', 'Waktu pendek'), ('کات٢ باءيق', 'Kata baik'),
         ('سوارا لمبوت', 'Suara lembut'), ('دعاءکن', 'Doakan'), ('نصيحت', 'Nasihat')]
ADAB6 = [
    ('clock', 'مميليه وقتو يڠ سسواي اونتوق برزياره', 'Memilih waktu yang sesuai untuk berziarah'),
    ('hourglass', 'ممينديقکن وقتو زياره', 'Memendekkan waktu ziarah'),
    ('speech', 'مڠوچڤکن کات٢ يڠ باءيق سهاج', 'Mengucapkan kata-kata yang baik sahaja'),
    ('quiet', 'برکات دڠن سوارا يڠ لمبوت دان سوڤن', 'Berkata dengan suara yang lembut dan sopan'),
    ('doa', 'مندعاءکن اورڠ يڠ ساکيت اݢر چڤت سمبوه', 'Mendoakan orang yang sakit agar cepat sembuh'),
    ('heart', 'ممبريکن نصيحت سوڤايا برصبر، تابه دان برسڠک باءيق کڤد الله', 'Memberi nasihat supaya bersabar, tabah dan bersangka baik kepada Allah'),
]
T1 = [('doa', 'دعاء', 'Doa'), ('clean', 'کبرسيهن ديري', 'Kebersihan Diri'),
      ('aurat', 'منوتوڤ عورة', 'Menutup Aurat'), ('handshake', 'ادب٢ ڤرݢاولن', 'Adab Pergaulan')]
T2 = [('eat', 'ادب ماکن دان مينوم', 'Adab Makan dan Minum'), ('sleep', 'ادب تيدور', 'Adab Tidur'),
      ('bus', 'ادب برکندرائن', 'Adab Berkenderaan'), ('mosque', 'ادب د مسجد', 'Adab di Masjid'),
      ('books', 'ادب بلاجر', 'Adab Belajar'), ('quran', 'ادب دڠن مصحف القرءان', 'Adab dengan Mushaf al-Quran'),
      ('park', 'ادب ممليهارا هرتا بندا عوام', 'Adab Memelihara Harta Benda Awam')]
T3 = [('hospital', 'ادب منزيارهي اورڠ ساکيت', 'Adab Menziarahi Orang Sakit'), ('house', 'ادب منزيارهي راکن', 'Adab Menziarahi Rakan'),
      ('speak', 'برچاکڤ بنر', 'Bercakap Benar'), ('calm', 'صبر', 'Sabar'), ('lion', 'براني', 'Berani'),
      ('promise', 'منڤتي جنجي', 'Menepati Janji'), ('shy', 'مالو', 'Malu'), ('hug', 'ڤمعاف', 'Pemaaf')]
FADHILAT = [
    ('heart', 'دسوکاءي اوليه الله دان رسول الله', 'Disukai oleh Allah dan Rasulullah'),
    ('star', 'داڤت ݢنجرن ڤهالا درڤد الله', 'Dapat ganjaran pahala daripada Allah'),
    ('doa', 'داڤت مندعاءکن کسمبوهن ڤساکيت', 'Dapat mendoakan kesembuhan pesakit'),
    ('money', 'دمورهکن رزقي اوليه الله', 'Dimurahkan rezeki oleh Allah'),
    ('handshake', 'مڠرتکن هوبوڠن صلة الرحم', 'Mengeratkan hubungan silaturahim'),
    ('smile', 'مڠݢمبيراکن ڤساکيت', 'Menggembirakan pesakit'),
    ('muscle', 'ممبري سماڠت کڤد ڤساکيت', 'Memberi semangat kepada pesakit'),
]
AKIBAT = [
    ('broken', 'تيدق دسوکاءي الله دان رسول الله', 'Tidak disukai Allah dan Rasulullah'),
    ('cloud', 'تيدق منداڤت رحمة الله', 'Tidak mendapat rahmat Allah'),
    ('sad', 'مڽوسهکن هاتي ڤساکيت', 'Menyusahkan hati pesakit'),
    ('angry', 'مڠݢوريس هاتي کلوارݢ ڤساکيت', 'Mengguris hati keluarga pesakit'),
]
DALIL_AR = 'مَنْ عَادَ مَرِيْضًا أَوْ زَارَ أَخًا لَهُ فِي اللهِ نَادَاهُ مُنَادٍ بِأَنْ طِبْتَ وَطَابَ مَمْشَاكَ وَتَبَوَّأْتَ مِنَ الْجَنَّةِ مَنْزِلًا'
DALIL_J = 'سسياڤا مڠونجوڠي اورڠ ساکيت اتاو منزيارهي ساودارا سأݢام، مک ملائکة برسرو کڤداڽ: باءيق اڠکاو دان باءيق ڤرجالنن اڠکاو دان سسوڠݢوهڽ اڠکاو اکن دتمڤتکن د دالم شرݢ.'
DALIL_R = 'Sesiapa mengunjungi orang sakit atau menziarahi saudara seagama, maka malaikat berseru kepadanya: Baik engkau dan baik perjalanan engkau, dan sesungguhnya engkau akan ditempatkan di dalam syurga.'
DOA_AR = 'اَللَّهُمَّ رَبَّ النَّاسِ أَذْهِبِ الْبَأْسَ اِشْفِهِ وَأَنْتَ الشَّافِي لَا شِفَاءَ إِلَّا شِفَاؤُكَ شِفَاءً لَا يُغَادِرُ سَقَمًا'
DOA_J = 'واهاي الله، توهن سکالين ماءنسي، هيلڠکنله ساکيتڽ، سمبوهکنله دي. اڠکاو توهن يڠ مڽمبوهکنڽ، تيدق اد يڠ مڽمبوهکن ملاءينکن اڠکاو، دڠن سمبوه يڠ تيدق دأيڠيني ساکيتڽ.'
DOA_R = 'Wahai Allah, Tuhan sekalian manusia, hilangkanlah sakitnya, sembuhkanlah dia. Engkau Tuhan yang menyembuhkannya, tiada yang menyembuhkan melainkan Engkau, dengan sembuh yang tidak diiringi sakitnya.'


def card(s, x, y, w, h, ic, jw, rm, fill=WHITE, line=GREEN, isz=1.0, jsz=22, rsz=12, num=None):
    box(s, x, y, w, h, fill, line)
    icon(s, ic, x + (w - isz) / 2, y + 0.12, isz)
    text(s, None, x + 0.08, y + 0.18 + isz, w - 0.16, h - isz - 0.28, anchor='top', spacing=0.95,
         lines=[J(jw, jsz, INK, True), R(rm, rsz)])
    if num is not None:
        c = box(s, x - 0.12, y - 0.12, 0.5, 0.5, YELLOW, shape=MSO_SHAPE.OVAL)
        text(s, None, x - 0.12, y - 0.12, 0.5, 0.5, lines=[(str(num), 16, DGREEN, RUMI, True, False, False)])


def row_card(s, x, y, w, h, ic, jw, rm, fill=WHITE, line=GREEN, isz=0.8, jsz=24, rsz=12):
    """Horizontal card: icon on the right (RTL), text on the left of it."""
    box(s, x, y, w, h, fill, line)
    icon(s, ic, x + w - isz - 0.15, y + (h - isz) / 2, isz)
    text(s, None, x + 0.1, y + 0.03, w - isz - 0.35, h - 0.06, align='r', spacing=0.95,
         lines=[J(jw, jsz, INK, True), (rm, rsz, GREY, RUMI, False, True, True)])


# ---------- shared slides ----------
def s_doa_awal(d):
    s = d.slide('دعاء سبلوم بلاجر', 'Doa Sebelum Belajar',
                notes='Semua murid berdiri / duduk tegak, angkat tangan dan baca doa bersama-sama sebelum memulakan kelas.')
    # right card (read first in RTL)
    box(s, 6.85, 1.6, 5.6, 4.0, LGREEN, GREEN)
    text(s, None, 6.95, 1.68, 5.4, 1.85, lines=[AR('اَللّٰهُمَّ افْتَحْ عَلَيْنَا حِكْمَتَكَ وَانْشُرْ عَلَيْنَا مِنْ خَزَائِنِ رَحْمَتِكَ يَا أَرْحَمَ الرَّاحِمِيْنَ', 27)], spacing=1.05)
    text(s, None, 6.95, 3.55, 5.4, 2.0, anchor='top', lines=[
        J('يا الله، بوکاکنله کڤد کامي حکمةمو، دان لمڤهکنله کڤد کامي خزانه رحمةمو، واهاي توهن يڠ مها ڤڠاسيه.', 18, INK),
        R('Ya Allah, bukakanlah kepada kami hikmah-Mu dan limpahkanlah kepada kami khazanah rahmat-Mu, wahai Tuhan Yang Maha Pengasih.', 11)])
    box(s, 0.9, 1.6, 5.6, 4.0, LYELLOW, YELLOW)
    text(s, None, 1.0, 1.68, 5.4, 1.85, lines=[AR('رَبِّ اشْرَحْ لِي صَدْرِي وَيَسِّرْ لِي أَمْرِي وَاحْلُلْ عُقْدَةً مِنْ لِسَانِي يَفْقَهُوا قَوْلِي', 27)], spacing=1.05)
    text(s, None, 1.0, 3.55, 5.4, 2.0, anchor='top', lines=[
        J('واهاي توهنکو، لاڤڠکنله داداکو، مودهکنله اوروسنکو، دان لڤسکنله ککلوان درڤد ليدهکو، سوڤايا مريک فهم ڤرکاتاءنکو.', 18, INK),
        R('Wahai Tuhanku, lapangkanlah dadaku, mudahkanlah urusanku, dan lepaskanlah kekeluan daripada lidahku, supaya mereka faham perkataanku.', 11)])
    img(s, A + 'boy.png', 0.15, 5.05, h=2.3)
    img(s, A + 'girl.png', 11.55, 5.05, h=2.3)
    icon(s, 'doa', 6.17, 5.75, 1.0)
    return s


def s_cover(d):
    s = d.slide('بوکو اخلاق تاهون ٣', 'Buku Akhlak Tahun 3',
                notes='Tunjukkan buku teks Akhlak Tahun 3. Minta murid keluarkan buku masing-masing.')
    box(s, 4.86, 1.62, 3.62, 4.72, WHITE, GREEN, radius=0.04)
    img(s, A + 'cover.jpg', 4.96, 1.72, w=3.42, h=4.52)
    icon(s, 'books', 1.6, 2.9, 2.2); icon(s, 'star', 9.6, 2.9, 2.2)
    text(s, None, 2.5, 6.45, 8.3, 0.8, lines=[J('مري کلوارکن بوکو کامو!', 26, DGREEN, True)])
    return s


def s_recall(d, title, rumi, items, cols, notes):
    s = d.slide(title, rumi, notes=notes)
    n = len(items); rows = (n + cols - 1) // cols
    cw, gap = (11.6 - (cols - 1) * 0.3) / cols, 0.3
    ch = 2.55 if rows == 1 else 2.6
    top = 1.75 if rows == 2 else 2.4
    for i, (ic, jw, rm) in enumerate(items):
        r, c = divmod(i, cols)
        cnt = min(cols, n - r * cols)
        x0 = 0.86 + (11.6 - (cnt * cw + (cnt - 1) * gap)) / 2
        x = x0 + (cnt - 1 - c) * (cw + gap)  # RTL order
        card(s, x, top + r * (ch + 0.25), cw, ch, ic, jw, rm, fill=WHITE, line=GREEN, isz=1.15, jsz=25, rsz=12, num=i + 1)
    return s


def s_checklist(d):
    s = d.slide('سناراي سمق ادب', 'Senarai Semak Adab',
                notes='Tunjukkan perjalanan adab murid: Tahun 1 dan Tahun 2 sudah dipelajari (tanda ✔). Tahun 3 bermula hari ini dengan Pelajaran Pertama.')
    cols = [('تاهون ١', 'Tahun 1', T1, True), ('تاهون ٢', 'Tahun 2', T2, True), ('تاهون ٣', 'Tahun 3', T3, False)]
    xs = [8.95, 4.95, 0.75]  # RTL: Tahun 1 on the right
    for (jt, rt, items, done), x in zip(cols, xs):
        fill = LGREEN if done else LYELLOW
        box(s, x, 1.6, 3.75, 5.6, fill, GREEN if done else YELLOW)
        text(s, None, x, 1.65, 3.75, 0.62, lines=[J(jt + ('  ✔' if done else ''), 26, DGREEN, True)])
        step = min(0.58, 4.75 / len(items))
        for i, (ic, jw, rm) in enumerate(items):
            y = 2.35 + i * step
            today = (not done and i == 0)
            if today:
                box(s, x + 0.1, y - 0.03, 3.55, step + 0.02, WHITE, RED, lw=2)
            icon(s, ic, x + 3.75 - 0.62, y + 0.02, step - 0.08)
            mark = '✔ ' if done else ('★ ' if today else '☐ ')
            text(s, None, x + 0.12, y, 3.0, step - 0.02, align='r', lines=[J(mark + jw, 15 if len(jw) < 24 else 13, INK, today)])
    text(s, None, 0.75, 6.62, 3.75, 0.5, lines=[J('★ هاري اين!', 18, RED, True)])
    return s


def s_title(d, subtitle_rumi='Pelajaran Pertama: Adab Menziarahi Orang Sakit'):
    s = d.slide(notes='Perkenalkan tajuk pelajaran hari ini.')
    box(s, 3.1, 0.55, 7.1, 1.25, GREEN)
    text(s, None, 3.1, 0.55, 7.1, 1.25, lines=[J('١.٠  ڤلاجرن ڤرتام', 44, WHITE, True)])
    text(s, None, 0.9, 1.9, 11.5, 1.2, lines=[J('ادب منزيارهي اورڠ ساکيت', 54, DGREEN, True)])
    text(s, None, 0.9, 3.0, 11.5, 0.5, lines=[R('1.0 ' + subtitle_rumi, 18)])
    img(s, A + 'family.jpg', 3.85, 3.6, h=3.6)
    icon(s, 'hospital', 1.2, 4.3, 2.0); icon(s, 'gift', 10.1, 4.3, 2.0)
    return s


def s_objektif(d, idx):
    OBJ = [('mic', 'مڽبوتکن ادب٢ کتيک منزيارهي اورڠ ساکيت.', 'Menyebutkan adab-adab ketika menziarahi orang sakit.'),
           ('quran', 'ممباچ دان مڠحفظ دليل منزيارهي اورڠ ساکيت.', 'Membaca dan menghafaz dalil menziarahi orang sakit.'),
           ('doa', 'ممباچ دان مڠحفظ دعاء منزيارهي اورڠ ساکيت.', 'Membaca dan menghafaz doa menziarahi orang sakit.'),
           ('check', 'مڽاتاکن فضيلة برادب کتيک منزيارهي اورڠ ساکيت.', 'Menyatakan fadhilat beradab ketika menziarahi orang sakit.'),
           ('cross', 'مڽاتاکن عاقبة تيدق برادب کتيک منزيارهي اورڠ ساکيت.', 'Menyatakan akibat tidak beradab ketika menziarahi orang sakit.')]
    s = d.slide('اوبجيکتيف ڤمبلاجرن', 'Objektif Pembelajaran', notes='Baca objektif bersama murid.')
    icon(s, 'target', 0.7, 1.3, 1.3)
    text(s, None, 2.0, 1.55, 10.3, 0.7, align='r', lines=[J('دأخير ڤمبلاجرن، موريد داڤت:', 28, DGREEN, True)])
    text(s, None, 2.0, 2.15, 10.3, 0.4, align='r', lines=[(' Di akhir pembelajaran, murid dapat:', 13, GREY, RUMI, False, True, True)])
    items = [OBJ[i] for i in idx]
    h = 1.25; y0 = 2.75 + (3 - len(items)) * 0.6
    for k, (ic, jw, rm) in enumerate(items):
        y = y0 + k * (h + 0.2)
        row_card(s, 1.4, y, 10.6, h, ic, '١٢٣٤٥'[idx[k]] + '.  ' + jw, rm, fill=WHITE, line=GREEN, isz=0.95, jsz=26, rsz=13)
    return s


def s_video(d, title, rumi, notes):
    s = d.slide(title, rumi, notes=notes)
    # portrait video thumbnail on the right (RTL reading start)
    box(s, 9.05, 1.5, 3.25, 5.7, WHITE, GREEN, radius=0.06)
    img(s, A + 'video_thumb.jpg', 9.15, 1.6, w=3.05, h=5.42)
    pl = box(s, 10.17, 3.82, 1.0, 1.0, RED, shape=MSO_SHAPE.OVAL)
    text(s, None, 10.17, 3.82, 1.0, 1.0, lines=[('▶', 30, WHITE, RUMI, True, False, False)])
    box(s, 0.8, 1.55, 7.9, 3.6, LGREEN, GREEN)
    text(s, None, 0.9, 1.6, 7.7, 2.0, lines=[AR(DOA_AR, 30)], spacing=1.1)
    text(s, None, 0.9, 3.55, 7.7, 1.55, anchor='top', lines=[J(DOA_J, 16, INK), R(DOA_R, 10)])
    box(s, 0.8, 5.35, 7.9, 1.8, LYELLOW, YELLOW)
    icon(s, 'video', 7.55, 5.55, 1.0)
    text(s, None, 0.9, 5.4, 6.6, 1.7, align='r', lines=[
        J('توتون ۏيديو، کمودين ايکوت باچ برسام٢!', 22, DGREEN, True),
        (' [ Masukkan video: Insert > Video > Google Drive > "Doa Menziarahi Orang Sakit - Aunty Ain" ]', 11, RED, RUMI, False, True, False)])
    return s


# ---------- SET A ----------
def build_A(path):
    d = Deck()
    s_doa_awal(d)
    s_cover(d)
    s_recall(d, 'ايڠت لاݢي؟  اخلاق تاهون ١', 'Ingat lagi? Akhlak Tahun 1', T1, 4,
             'Tunjuk gambar satu per satu. Tanya: "Ingat lagi adab ini? Apa yang kita belajar?" Minta murid sebut tajuk dan satu adab.')
    s_recall(d, 'ايڠت لاݢي؟  اخلاق تاهون ٢', 'Ingat lagi? Akhlak Tahun 2', T2, 4,
             'Tunjuk gambar satu per satu. Tanya: "Ingat lagi adab ini?" Minta murid sebut tajuk dan satu contoh adab.')
    s_checklist(d)
    s_title(d)
    s_objektif(d, [0, 1, 2])

    # Induksi
    s = d.slide('ک مان هيلڠڽ کاوان کيت هاري اين؟', 'Ke mana hilangnya kawan kita hari ini?',
                notes='Induksi: Tunjuk kerusi kosong. Tanya murid: "Mana kawan kita?" Jawapan: kawan kita sakit. Tanya: "Apa yang patut kita buat?" (Ziarah dan doakan dia.)')
    icon(s, 'chair', 7.2, 1.9, 3.3); icon(s, 'question', 10.3, 1.7, 1.4)
    icon(s, 'sick', 2.6, 1.9, 3.3)
    text(s, None, 0.8, 5.35, 11.7, 0.8, lines=[J('کاوان کيت ساکيت! اڤ يڠ ڤاتوت کيت بوات؟', 32, DGREEN, True)])
    text(s, None, 0.8, 6.15, 11.7, 0.45, lines=[R('Kawan kita sakit! Apa yang patut kita buat?', 15)])

    # Tahukah anda
    s = d.slide('تاهوکه اندا؟', 'Tahukah Anda?', notes='Terangkan dua fakta ini dengan contoh mudah.')
    row_card(s, 1.2, 1.8, 10.9, 2.0, 'handshake', 'منزيارهي اورڠ ساکيت ايت ساله ساتو حق سسام مسلم.', 'Menziarahi orang sakit ialah salah satu hak sesama Muslim.', fill=LGREEN, isz=1.5, jsz=30, rsz=14)
    row_card(s, 1.2, 4.2, 10.9, 2.0, 'pill', 'ملاوت اورڠ ساکيت اداله تراڤي يڠ باءيق کڤد ڤساکيت.', 'Melawat orang sakit adalah terapi yang baik kepada pesakit.', fill=BLUE, isz=1.5, jsz=30, rsz=14)

    # 6 adab: 2 slides x 3
    for part in range(2):
        s = d.slide('ادب٢ کتيک منزيارهي اورڠ ساکيت', f'Adab-adab ketika menziarahi orang sakit ({part + 1}/2)',
                    notes='Baca setiap adab bersama-sama. Murid tunjuk gerak isyarat untuk setiap gambar.')
        for k in range(3):
            i = part * 3 + k; ic, jw, rm = ADAB6[i]
            x = 0.9 + (2 - k) * 3.95  # RTL
            card(s, x, 1.75, 3.6, 5.3, ic, jw, rm, fill=WHITE, line=GREEN, isz=2.2, jsz=31, rsz=15, num=i + 1)

    # Amalkan
    s = d.slide('عملکن!', 'Amalkan!', notes='Tunjuk contoh buah tangan (buah, kad ucapan) dan cara bercakap lembut.')
    img(s, A + 'girl_amalkan.png', 0.5, 4.4, h=2.6)
    row_card(s, 1.2, 1.8, 11.0, 2.1, 'gift', 'ممباوا بواه تاڠن کتيک منزيارهي اورڠ ساکيت.', 'Membawa buah tangan ketika menziarahi orang sakit.', fill=PINK, line=RED, isz=1.6, jsz=30)
    row_card(s, 2.9, 4.3, 9.3, 2.1, 'quiet', 'برکات دڠن لمه لمبوت دان مندعاءکن اورڠ يڠ ساکيت.', 'Berkata dengan lemah lembut dan mendoakan orang yang sakit.', fill=LGREEN, isz=1.6, jsz=30)

    # Dalil
    s = d.slide('دليل منزيارهي اورڠ ساکيت', 'Dalil menziarahi orang sakit: Baca dan hafaz',
                notes='Guru baca satu frasa, murid ulang (talaqqi). Ulang 3 kali. Kemudian murid baca sendiri.')
    box(s, 4.85, 1.55, 7.6, 5.6, LGREEN, GREEN)
    text(s, None, 4.95, 1.6, 7.4, 0.5, lines=[J('درڤد أبو هريرة رضي الله عنه، رسول الله ﷺ برسبدا:', 17, GREY)])
    text(s, None, 4.95, 2.05, 7.4, 2.2, lines=[AR(DALIL_AR, 31)], spacing=1.1)
    text(s, None, 4.95, 4.25, 7.4, 2.5, anchor='top', lines=[J(DALIL_J, 20, INK), R(DALIL_R, 11)])
    text(s, None, 4.95, 6.7, 7.4, 0.42, lines=[J('(رواية الترمذي)', 15, DGREEN, True)])
    img(s, A + 'family.jpg', 0.7, 2.2, w=3.95)

    # Hafazan doa (video)
    s_video(d, 'مري حفظ دعاء!', 'Mari hafaz doa menziarahi orang sakit',
            'Main video doa (Aunty Ain). Ulang 2-3 kali. Murid baca bersama mengikut perkataan yang bercahaya. '
            'Kemudian tasmik: setiap kumpulan baca doa di hadapan guru.')

    # Misi ziarah checklist
    s = d.slide('سناراي سمق ميسي زياره', 'Senarai Semak Misi Ziarah',
                notes='Main peranan (role-play): seorang murid jadi pesakit, kumpulan lain buat "misi ziarah" mengikut senarai semak. Tasmik doa di akhir misi.')
    steps = [('door', 'کتوق ڤينتو ٣ کالي', 'Ketuk pintu 3 kali'), ('wave', 'بري سلام', 'Beri salam'),
             ('gift', 'باوا بواه تاڠن', 'Bawa buah tangan'), ('quiet', 'چکڤ لمبوت', 'Cakap lembut'),
             ('doa', 'باچ دعاء', 'Baca doa'), ('hourglass', 'جاڠن لاما', 'Jangan lama')]
    for i, (ic, jw, rm) in enumerate(steps):
        r, c = divmod(i, 3)
        x = 0.9 + (2 - c) * 3.95; y = 1.7 + r * 2.8
        card(s, x, y, 3.6, 2.55, ic, jw, rm, fill=WHITE, line=GREEN, isz=1.15, jsz=26, rsz=13, num=i + 1)
        box(s, x + 0.2, y + 0.2, 0.75, 0.75, WHITE, GREEN, radius=0.15)

    # Kuiz PBD
    s = d.slide('کويز: برادب اتاو تيدق؟', 'Kuiz PBD: Beradab ✔ atau tidak beradab ✘?',
                notes='Jawapan: 1 ✘ (tengah malam), 2 ✔, 3 ✘ (menjerit), 4 ✔, 5 ✘ (terlalu lama), 6 ✔. '
                      'Murid angkat kad ✔ / ✘ atau tunjuk ibu jari.')
    Q = [('moon', 'زياره تڠه مالم', 'Ziarah tengah malam'), ('doa', 'مندعاءکن کاوان', 'Mendoakan kawan'),
         ('loud', 'منجريت دان کتاوا کوات', 'Menjerit dan ketawa kuat'), ('gift', 'باوا بواه تاڠن', 'Bawa buah tangan'),
         ('alarm', 'دودوق ترلالو لاما', 'Duduk terlalu lama'), ('speech', 'چکڤ دڠن لمبوت', 'Cakap dengan lembut')]
    for i, (ic, jw, rm) in enumerate(Q):
        r, c = divmod(i, 3)
        x = 0.9 + (2 - c) * 3.95; y = 1.7 + r * 2.8
        card(s, x, y, 3.6, 2.5, ic, jw, rm, fill=WHITE, line=YELLOW, isz=1.1, jsz=21, rsz=11, num=i + 1)
        text(s, None, x + 0.1, y + 0.1, 1.0, 0.6, lines=[('✔ / ✘', 15, GREY, RUMI, True, False, False)])

    # Rumusan
    s = d.slide('رومسن', 'Rumusan', notes='Murid sebut semula 6 adab sambil tunjuk gambar. Puji murid.')
    for i, (ic, jw, rm) in enumerate(ADAB6):
        x = 0.9 + (5 - i) * 1.97
        box(s, x, 1.7, 1.75, 1.75, WHITE, GREEN)
        icon(s, ic, x + 0.22, 1.82, 1.3)
        jl, rl = SHORT[i]
        text(s, None, x - 0.1, 3.47, 1.95, 0.75, lines=[J(jl, 17, DGREEN, True), R(rl, 10)])
    box(s, 1.5, 4.45, 10.3, 2.6, LGREEN, GREEN)
    text(s, None, 1.6, 4.5, 10.1, 2.5, lines=[J('الحمد لله!', 40, DGREEN, True),
                                                J('جاديله موءمن يڠ ڤڽايڠ دان سنتياس منجاݢ ادب.', 30, INK, True),
                                                R('Alhamdulillah! Jadilah mukmin yang penyayang dan sentiasa menjaga adab.', 14)])
    d.save(path)


# ---------- SET B ----------
def build_B(path):
    d = Deck()
    s_doa_awal(d)
    s_cover(d)
    # 3: recap Set A only
    s = d.slide('ايڠت لاݢي؟  ادب منزيارهي اورڠ ساکيت', 'Ingat lagi? Adab menziarahi orang sakit (pelajaran lepas)',
                notes='Imbas kembali pelajaran lepas. Tunjuk gambar, murid sebut adab. Kemudian baca dalil dan doa bersama.')
    for i, (ic, jw, rm) in enumerate(ADAB6):
        r, c = divmod(i, 3)
        x = 0.9 + (2 - c) * 3.95; y = 1.7 + r * 2.8
        card(s, x, y, 3.6, 2.55, ic, jw, rm, fill=WHITE, line=GREEN, isz=1.0, jsz=21, rsz=10, num=i + 1)
    s_video(d, 'ايڠت لاݢي دعاء ايت؟', 'Ingat lagi doa ini? Mari baca bersama',
            'Murid baca doa menziarahi orang sakit bersama video. Semak hafazan secara rawak (2-3 murid).')
    s_checklist(d)
    s_title(d)
    s_objektif(d, [3, 4])

    # Soalan pemula
    s = d.slide('کنڤ کيت ڤرلو برادب؟', 'Kenapa kita perlu beradab ketika menziarahi orang sakit?',
                notes='Soalan pemula: Tunjuk gambar. Tanya: "Apa yang kita dapat jika kita beradab? Apa jadi jika tidak beradab?"')
    img(s, A + 'doaphoto.jpg', 3.6, 1.65, h=4.2)
    icon(s, 'check', 10.4, 2.4, 1.8); icon(s, 'cross', 1.1, 2.4, 1.8)
    text(s, None, 9.6, 4.3, 3.4, 0.9, lines=[J('فضيلة', 34, GREEN, True), R('Fadhilat', 13)])
    text(s, None, 0.3, 4.3, 3.4, 0.9, lines=[J('عاقبة', 34, RED, True), R('Akibat', 13)])
    text(s, None, 0.9, 6.05, 11.5, 0.9, lines=[J('اڤ يڠ کيت داڤت جک کيت برادب؟', 28, DGREEN, True), R('Apa yang kita dapat jika kita beradab?', 13)])

    # Fadhilat 7: 4 + 3
    for part, rng in enumerate([range(0, 4), range(4, 7)]):
        s = d.slide('فضيلة برادب ✔', f'Fadhilat beradab ketika menziarahi orang sakit ({part + 1}/2)', bg=CREAM,
                    notes='Baca setiap fadhilat. Tanya murid: "Siapa suka dapat pahala? Siapa suka disukai Allah?"')
        items = list(rng); n = len(items); cw = 2.75 if n == 4 else 3.6
        tot = n * cw + (n - 1) * 0.3; x0 = 0.86 + (11.6 - tot) / 2
        for k, i in enumerate(items):
            ic, jw, rm = FADHILAT[i]
            x = x0 + (n - 1 - k) * (cw + 0.3)
            card(s, x, 1.75, cw, 5.2, ic, jw, rm, fill=LGREEN, line=GREEN, isz=2.0, jsz=29, rsz=13, num=i + 1)

    # Akibat 4
    s = d.slide('عاقبة تيدق برادب ✘', 'Akibat tidak beradab ketika menziarahi orang sakit',
                notes='Baca setiap akibat. Tanya: "Bagaimana perasaan pesakit jika kita bising?"')
    for k, (ic, jw, rm) in enumerate(AKIBAT):
        x = 0.86 + (3 - k) * 2.95
        card(s, x, 1.75, 2.75, 5.2, ic, jw, rm, fill=LRED, line=RED, isz=2.0, jsz=29, rsz=13, num=k + 1)

    # Game: sort cards
    s = d.slide('ڤرماءينن: سوسون کد!', 'Permainan: Susun kad ke kotak yang betul!',
                notes='Dalam mod edit / di papan putih: murid seret setiap kad ke kotak FADHILAT (hijau) atau AKIBAT (merah). '
                      'Jawapan: Fadhilat = pahala, rezeki, gembirakan pesakit, silaturahim. Akibat = susahkan hati pesakit, tiada rahmat, guris hati keluarga.')
    box(s, 7.0, 1.6, 5.5, 3.3, LGREEN, GREEN); text(s, None, 7.0, 1.65, 5.5, 0.7, lines=[J('✔ فضيلة', 30, GREEN, True)])
    box(s, 0.8, 1.6, 5.5, 3.3, LRED, RED); text(s, None, 0.8, 1.65, 5.5, 0.7, lines=[J('✘ عاقبة', 30, RED, True)])
    cards = [('star', 'داڤت ڤهالا'), ('sad', 'سوسه هاتي ڤساکيت'), ('money', 'رزقي مورہ'), ('cloud', 'تيدق داڤت رحمة'),
             ('smile', 'ڤساکيت ݢمبيرا'), ('angry', 'کلوارݢ ترسيݢوڠ'), ('handshake', 'صلة الرحم ارت')]
    cards[2] = ('money', 'رزقي مورة')
    cards[5] = ('angry', 'هاتي کلوارݢ ترݢوريس')
    for i, (ic, jw) in enumerate(cards):
        x = 0.8 + (6 - i) * 1.69
        box(s, x, 5.3, 1.55, 1.85, WHITE, YELLOW)
        icon(s, ic, x + 0.4, 5.38, 0.75)
        text(s, None, x + 0.03, 6.1, 1.49, 1.0, lines=[J(jw, 17, INK, True)])

    # Situasi A
    s = d.slide('سيتواسي A', 'Situasi A: Beradab atau tidak beradab? Kenapa?',
                notes='Jawapan: BERADAB ✔. Sebab: membawa buah tangan, bercakap lembut dan menggembirakan pesakit. Disukai Allah dan dapat pahala.')
    img(s, A + 'family.jpg', 5.6, 1.6, h=4.6)
    icon(s, 'gift', 1.6, 1.9, 1.6); icon(s, 'smile', 3.4, 1.9, 1.6)
    text(s, None, 0.8, 3.7, 4.5, 2.4, lines=[J('برادب اتاو تيدق برادب؟', 28, DGREEN, True), R('Beradab atau tidak beradab?', 13),
                                              J('کنڤ؟', 28, DGREEN, True), R('Kenapa?', 13)])
    text(s, None, 5.6, 6.3, 6.9, 0.8, lines=[J('✔  /  ✘', 34, GREY, True)])

    # Situasi B
    s = d.slide('سيتواسي B', 'Situasi B: Bolehkah kita bising dan ketawa kuat?',
                notes='Jawapan: TIDAK BOLEH ✘. Sebab: tidak beradab, menyusahkan hati pesakit dan mengguris hati keluarga pesakit. Tidak mendapat rahmat Allah.')
    box(s, 5.3, 1.6, 7.2, 4.7, LRED, RED)
    icon(s, 'sick', 10.2, 2.9, 2.0)
    icon(s, 'laugh', 7.9, 1.9, 1.6); icon(s, 'loud', 5.7, 2.2, 1.7); icon(s, 'laugh', 7.0, 3.9, 1.5)
    text(s, None, 5.4, 5.55, 7.0, 0.7, lines=[J('"ها ها ها!!!"', 26, RED, True)])
    text(s, None, 0.8, 1.9, 4.3, 4.2, lines=[J('بوليهکه کيت بيسيڠ دان کتاوا کوات کتيک منزيارهي اورڠ ساکيت؟', 26, DGREEN, True),
                                              R('Bolehkah kita bising dan ketawa kuat ketika menziarahi orang sakit?', 12),
                                              J('اڤ عاقبتڽ؟', 28, RED, True), R('Apa akibatnya?', 12)])

    # Aktiviti kumpulan
    s = d.slide('اکتيۏيتي کومڤولن', 'Aktiviti Kumpulan (Buku teks muka surat 5)',
                notes='Bahagikan murid kepada 3 kumpulan. Setiap kumpulan buat satu tugasan dan bentang dalam 2 minit.')
    tasks = [('star', 'کومڤولن ١: بربينچڠ فضيلة منزيارهي اورڠ ساکيت.', 'Kumpulan 1: Berbincang fadhilat menziarahi orang sakit.'),
             ('mic', 'کومڤولن ٢: مڽنارايکن ادب٢ منزيارهي اورڠ ساکيت.', 'Kumpulan 2: Menyenaraikan adab-adab menziarahi orang sakit.'),
             ('cross', 'کومڤولن ٣: مڽاتاکن عاقبة تيدق برادب کتيک منزيارهي اورڠ ساکيت.', 'Kumpulan 3: Menyatakan akibat tidak beradab ketika menziarahi orang sakit.')]
    icon(s, 'group', 0.7, 1.55, 1.3)
    for k, (ic, jw, rm) in enumerate(tasks):
        row_card(s, 2.2, 1.65 + k * 1.85, 10.3, 1.6, ic, jw, rm, fill=[LGREEN, LYELLOW, LRED][k], line=[GREEN, YELLOW, RED][k], isz=1.1, jsz=24, rsz=12)

    # Rumusan
    s = d.slide('رومسن', 'Rumusan', notes='Murid sebut 2 fadhilat dan 2 akibat. Ingatkan murid amalkan adab apabila menziarahi orang sakit.')
    box(s, 6.85, 1.6, 5.6, 3.6, LGREEN, GREEN)
    text(s, None, 6.85, 1.65, 5.6, 0.7, lines=[J('✔ برادب', 30, GREEN, True)])
    for k, n in enumerate(['heart', 'star', 'money', 'smile']):
        icon(s, n, 7.2 + k * 1.3, 2.55, 1.1)
    text(s, None, 6.95, 3.75, 5.4, 1.3, lines=[J('دسوکاءي الله، داڤت ڤهالا، رزقي مورة', 20, INK, True), R('Disukai Allah, dapat pahala, rezeki murah', 11)])
    box(s, 0.85, 1.6, 5.6, 3.6, LRED, RED)
    text(s, None, 0.85, 1.65, 5.6, 0.7, lines=[J('✘ تيدق برادب', 30, RED, True)])
    for k, n in enumerate(['broken', 'cloud', 'sad', 'angry']):
        icon(s, n, 1.2 + k * 1.3, 2.55, 1.1)
    text(s, None, 0.95, 3.75, 5.4, 1.3, lines=[J('تيدق دسوکاءي الله، تيادا رحمة، سوسه هاتي', 20, INK, True), R('Tidak disukai Allah, tiada rahmat, susah hati', 11)])
    box(s, 1.5, 5.45, 10.3, 1.75, LYELLOW, YELLOW)
    text(s, None, 1.6, 5.5, 10.1, 1.65, lines=[J('الحمد لله! جاديله موءمن يڠ ڤڽايڠ دان سنتياس منجاݢ ادب.', 28, DGREEN, True),
                                                R('Alhamdulillah! Jadilah mukmin yang penyayang dan sentiasa menjaga adab.', 13)])
    d.save(path)


if __name__ == '__main__':
    out = sys.argv[1]
    build_A(out + '/Set_A.pptx'); build_B(out + '/Set_B.pptx')
    print('ok')

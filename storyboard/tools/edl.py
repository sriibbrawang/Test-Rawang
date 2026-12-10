"""Edit decision lists for the 4 videos. texts: (kind, text, t0, t1[, y])  (times local to segment)"""
import os
from PIL import Image, ImageOps
ROOT = os.path.dirname(os.path.abspath(__file__))
B = f"{ROOT}/build"
END = f"{B}/endcard.jpg"; END3 = f"{B}/endcard_v3.jpg"
IMG_A = f"{B}/img_095828.jpg"; IMG_B = f"{B}/img_104827.jpg"

def prepare(endcard):
    os.makedirs(B, exist_ok=True)
    Image.new("RGB", (1080, 1920), (12, 12, 12)).save(f"{B}/black.jpg")
    endcard(END); endcard(END3, extra="Bisnes di Rawang? Komen di bawah, jom collab!")
    for src, dst, cx in [("IMG_095828", IMG_A, 0.62), ("IMG_104827", IMG_B, 0.35)]:
        im = ImageOps.exif_transpose(Image.open(f"{ROOT}/dl/{src}.jpg")).convert("RGB")
        w, h = im.size; nh = h; nw = int(h * 9 / 16)
        x0 = int(min(max(cx * w - nw / 2, 0), w - nw))
        im.crop((x0, 0, x0 + nw, nh)).resize((1080, 1920), Image.LANCZOS).save(dst, quality=94)

# reusable framings
P_GATE = dict(clip="VID_095959", t=0.5, dur=4.5, mode="zoom", crop=(731, 1300, 0, 0))
P_WALK = dict(clip="VID_095959", t=29.5, dur=5.0)
P_USTAZ_WALK = dict(clip="VID_095959", t=46.5, dur=3.5, mode="zoom", crop=(720, 1280, 100, 250))
P_DENTAL_IN = dict(clip="VID_104910", t=18.0, dur=4.5)
P_DENTAL_OUT = dict(clip="VID_104910", t=23.5, dur=4.5)
P_SWIM = dict(clip="VID_105143", t=21.0, dur=4.0)
P_SWIM_OUT = dict(clip="VID_105143", t=28.0, dur=3.0)
P_CLINIC = dict(clip="VID_110026", t=1.0, dur=4.0)
P_POINT = dict(clip="VID_110026", t=149.0, dur=6.0)
P_TBC_IN = dict(clip="VID_111326", t=0.0, dur=4.0)
P_TBC_DESK = dict(clip="VID_111326", t=25.0, dur=5.0)
P_MEDI_OUT = dict(clip="VID_113329", t=56.5, dur=4.0, mode="fill", band=(200, 1040))
P_POSE = dict(clip="VID_111209", t=50.5, dur=2.5)
WS_BLUR = [(0, 400, 1080, 260)]   # hides the clinic name that declined

def seg(base, **kw):
    d = dict(base); d.update(kw); return d

VIDEOS = {}

# ---------- V1: POV montage (add trending sound in TikTok app) ----------
VIDEOS["v1_pov_cikgu_jadi_marketing"] = [
    seg(P_DENTAL_OUT, dur=3.5, vol=0.4, texts=[("hook", "POV: Cikgu keluar 'jual' sekolah sendiri", 0, 3.5)]),
    seg(P_GATE, vol=0.4, texts=[("label", "Stop 1: Rumah-rumah taman", 0.1, 4.5)]),
    seg(P_WALK, vol=0.4, texts=[("label", "Panas? Tak kisah!", 0.3, 5)]),
    seg(P_USTAZ_WALK, vol=0.4, texts=[("label", "Ustaz pun turun padang", 0, 3.5)]),
    seg(P_DENTAL_IN, vol=0.4, texts=[("label", "Stop 2: Klinik gigi", 0.1, 4.5)]),
    seg(P_SWIM, vol=0.4, texts=[("label", "Stop 3: Akademi renang", 0.1, 4)]),
    seg(P_SWIM_OUT, vol=0.4),
    seg(P_CLINIC, vol=0.4, texts=[("label", "Stop 4: Klinik", 0.1, 4)]),
    seg(P_POINT, vol=0.4, texts=[("label", "Semangat tak luntur!", 1.5, 6)]),
    seg(P_TBC_IN, vol=0.4, texts=[("label", "Stop 5: Kedai elektrik", 0.1, 4)]),
    seg(P_TBC_DESK, vol=0.4),
    seg(P_MEDI_OUT, dur=4.5, t=56.0, vol=0.4, texts=[("label", "Stop 6: Klinik lagi!", 0.1, 4.5)]),
    seg(P_POSE, vol=0.4, texts=[("big", "MISI SELESAI!", 0.2, 2.5)]),
    dict(img=END, dur=6.0, kb=0.06),
]

# ---------- V2: Kena reject pun tak apa ----------
VIDEOS["v2_kena_reject_tak_apa"] = [
    dict(clip="VID_112828", t=60.0, dur=3.5, mode="fill", band=(330, 1000), blur=WS_BLUR, vol=0.5,
         texts=[("hook", "Bila cikgu kena reject masa edar flyer...", 0, 3.5)]),
    dict(clip="VID_112828", t=0.5, dur=3.5, mode="fill", band=(300, 880), blur=WS_BLUR, vol=0.6,
         texts=[("label", "Dengan penuh semangat...", 0.1, 3.5)]),
    dict(clip="VID_112828", t=23.0, dur=5.0, mode="fill", band=(250, 1000), blur=WS_BLUR, vol=1,
         texts=[("sub", "Saya nak letak flyer sikit boleh kat sini?", 0.2, 2.6),
                ("sub", "Flyer untuk sekolah.", 3.5, 5.0)]),
    dict(clip="VID_112828", t=35.5, dur=10.0, mode="fill", band=(450, 950), blur=WS_BLUR, vol=1,
         texts=[("subq", "Tapi biasanya flyer macam ni, kita orang tak boleh letak...", 0.3, 4.3),
                ("subq", "...daripada management.", 4.3, 6.2),
                ("sub", "Oh, faham. Tak apa.", 7.0, 10.0),
                ("label", "Ditolak dengan sopan", 4.4, 10.0)]),
    dict(clip="VID_112828", t=50.8, dur=4.2, mode="fill", band=(450, 950), blur=WS_BLUR, vol=1,
         texts=[("big", "\"Tak apa, tak apa, tak apa, tak apa!\"", 0.3, 4.2)]),
    dict(img=f"{B}/black.jpg", dur=2.5, texts=[("big", "Tapi cikgu tak give up!", 0.1, 2.5, 820)]),
    dict(clip="VID_113329", t=28.0, dur=8.0, mode="fill", band=(100, 1030), vol=1,
         texts=[("label", "Klinik seterusnya...", 0, 3),
                ("sub", "Ada tak flyer yang saya boleh promote di klinik ni?", 0.5, 5.2),
                ("subq", "Ada.", 6.1, 7.4)]),
    dict(clip="VID_113329", t=57.0, dur=3.5, mode="fill", band=(200, 1040), vol=0.6,
         texts=[("label", "BOLEH!", 0.2, 3.5)]),
    seg(P_TBC_DESK, t=26.0, dur=4.0, vol=0.6, texts=[("label", "Kedai elektrik: BOLEH!", 0.1, 4)]),
    seg(P_POINT, t=149.5, dur=5.0, vol=0.6, texts=[("hook", "Satu 'tak boleh', banyak lagi 'boleh'!", 0.2, 5)]),
    seg(P_DENTAL_OUT, t=24.0, dur=4.5, vol=0.6,
        texts=[("hook", "Macam tu jugak kami ajar anak-anak: jatuh, bangun, cuba lagi.", 0.2, 4.5)]),
    dict(img=END, dur=6.3, kb=0.05),
]

# ---------- V3: Kami datang sebagai jiran ----------
VIDEOS["v3_jiran_komuniti_rawang"] = [
    seg(P_POINT, t=150.0, dur=3.5, vol=0.5, texts=[("hook", "Kami bukan datang nak minta je...", 0, 3.5)]),
    dict(clip="VID_113329", t=2.5, dur=4.0, mode="fill", band=(150, 1050), audio=("VID_113329", 28.0), vol=1,
         texts=[("sub", "Ada tak flyer yang saya boleh promote di klinik ni?", 0.4, 4.0)]),
    dict(clip="VID_113329", t=32.0, dur=4.0, mode="fill", band=(100, 1030), vol=1,
         texts=[("subq", "Ada.", 2.1, 3.0), ("label", "Kami tanya balik: ada apa kami boleh promote untuk awak?", 0.2, 4.0)]),
    dict(clip="VID_113329", t=56.5, dur=4.0, mode="fill", band=(200, 1040), audio=("VID_113329", 36.0), vol=1,
         texts=[("subq", "Nanti boleh hubungi nombor bawah tu ya.", 0, 1.6),
                ("label", "Kami tanya balik: ada apa kami boleh promote untuk awak?", 0, 4.0)]),
    dict(clip="VID_111209", t=12.6, dur=11.2, kb=0.12, vol=1,
         texts=[("label", "Sama-sama sokong bisnes tempatan", 0, 11.2),
                ("sub", "Saya pun beli banyak barang dekat you juga.", 1.6, 4.2),
                ("sub", "Nanti kalau nak beli barang elektrik lagi...", 5.0, 9.0),
                ("sub", "...kita boleh datang sini lah.", 9.4, 11.2)]),
    seg(P_POSE, vol=0.5),
    seg(P_DENTAL_OUT, t=24.0, dur=3.5, vol=0.4, texts=[("label", "Terima kasih, Emerald Dental Clinic!", 0, 3.5)]),
    seg(P_SWIM, dur=3.5, vol=0.4, texts=[("label", "Terima kasih, Seahorse Swim Academy!", 0, 3.5)]),
    seg(P_CLINIC, dur=3.5, vol=0.4, texts=[("label", "Terima kasih, Emerald Clinic!", 0, 3.5)]),
    seg(P_TBC_IN, dur=3.5, vol=0.4, texts=[("label", "Terima kasih, TBC Electrical!", 0, 3.5)]),
    dict(clip="VID_113329", t=3.0, dur=3.5, mode="fill", band=(150, 1050), vol=0.4,
         texts=[("label", "Terima kasih, Klinik Mediviron Tasik Puteri!", 0, 3.5)]),
    seg(P_WALK, vol=0.4, texts=[("hook", "Rawang ni kampung kita. Anak-anak kita membesar sama-sama.", 0.2, 5)]),
    dict(img=END3, dur=8.3, kb=0.05),
]

# ---------- V4: Ibu bapa Rawang, STOP scroll ----------
VIDEOS["v4_ibu_bapa_rawang_stop_scroll"] = [
    seg(P_DENTAL_OUT, t=24.0, dur=3.5, vol=0.4, texts=[("hook", "Ibu bapa Rawang, STOP scroll!", 0, 3.5)]),
    dict(clip="VID_111209", t=27.0, dur=4.8, kb=0.08, vol=1,
         texts=[("sub", "Dekat Maisons tu, dekat dengan hospital.", 0, 2.9), ("subq", "Wah, dekat je!", 3.4, 4.8)]),
    dict(clip="VID_111209", t=38.4, dur=8.6, kb=0.1, vol=1,
         texts=[("sub", "Tadika kita dah pindah ke sini dah.", 0.2, 3.4),
                ("subq", "Oh, tadika pindah sini.", 4.0, 6.3),
                ("sub", "Lepas tu kita nak buka sekolah rendah juga!", 6.4, 8.6)]),
    seg(P_GATE, dur=4.0, vol=0.3, texts=[("hook", "Kenalkan: SRIIBB", 0, 4), ("info", "Sekolah Rendah Integrasi Islam Brainy Bunch", 0.3, 4)]),
    seg(P_WALK, dur=4.0, vol=0.3, texts=[("info", "Kurikulum KPM + DLP (Dual Language Programme)", 0.1, 4)]),
    seg(P_DENTAL_IN, dur=4.0, vol=0.3, texts=[("info", "Integrasi Islam: Kejayaan Dunia Akhirat", 0.1, 4)]),
    seg(P_TBC_IN, t=4.0, dur=4.0, vol=0.3, texts=[("info", "Waktu sekolah: 7.30 pagi – 5.00 petang", 0.1, 4)]),
    dict(clip="VID_095959", t=16.0, dur=4.0, mode="zoom", crop=(720, 1280, 100, 500), vol=0.3,
         texts=[("info", "Lokasi: Pusat Perdagangan Maisons, Rawang", 0.1, 4)]),
    seg(P_POINT, t=149.5, dur=5.5, vol=0.4, texts=[("hook", "Cikgu kami sendiri turun padang untuk kenal komuniti.", 0.2, 5.5)]),
    dict(img=IMG_A, dur=3.5, kb=0.08, texts=[("hook", "Dah dapat flyer kami?", 0.1, 3.5)]),
    seg(P_POSE, vol=0.3, texts=[("label", "Jom datang melawat!", 0.1, 2.5)]),
    seg(P_MEDI_OUT, dur=3.5, t=57.0, vol=0.3, texts=[("label", "Ambilan 2027 dibuka!", 0.1, 3.5)]),
    dict(img=END, dur=8.1, kb=0.05),
]

for k, v in VIDEOS.items():
    tot = sum(s["dur"] for s in v)
    assert abs(tot - 60) < 0.05, (k, tot)

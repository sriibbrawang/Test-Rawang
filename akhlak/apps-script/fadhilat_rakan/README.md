# Akhlak Tahun 3, Pelajaran 2: Fadhilat dan Akibat Menziarahi Rakan (Google Apps Script)

Web app Google Apps Script yang mengandungi:

| Halaman | Alamat | Isi |
|---|---|---|
| Slaid | `URL_WEB_APP` | 17 slaid pengajaran, 2 video lakonan, jawapan klik |
| Permainan 1 | `URL_WEB_APP?page=game1` | Fadhilat atau akibat? (seret kad) |
| Permainan 2 | `URL_WEB_APP?page=game2` | Siapa yang buat? Tiga sahabat atau Ali |
| Lembaran kerja | `URL_WEB_APP?page=latihan` | Jawab dalam talian atau cetak (A4) |

Butang pada slaid 13 dan 16 membuka permainan dan lembaran kerja dalam tab baharu secara automatik.

## Fail dalam projek

| Fail | Jenis dalam editor Apps Script |
|---|---|
| `Code.gs` | Skrip (Script) |
| `appsscript.json` | Fail manifest |
| `Deck.html` | HTML |
| `Images.html` | HTML (gambar slaid, fail besar) |
| `Permainan1.html` | HTML |
| `Permainan2.html` | HTML |
| `Latihan.html` | HTML |

Nama fail mesti sama tepat (huruf besar dan kecil), tanpa `.html` semasa mencipta fail dalam editor.

## Langkah deploy

### 1. Muat naik video ke Google Drive
1. Muat naik `Lakonan_Fadhilat_Kebaikan_Beradab.mp4` dan `Lakonan_Akibat_Ali_Tidak_Beradab.mp4` (folder `video/` dalam repo) ke Google Drive.
2. Klik kanan setiap video, **Kongsi**, kemudian tukar **Akses umum** kepada **Sesiapa yang mempunyai pautan** (Pelihat).
3. Klik **Salin pautan**. ID fail ialah bahagian antara `/d/` dan `/view`, contohnya
   `https://drive.google.com/file/d/`**`1AbCdEfGh...`**`/view`.

### 2. Cipta projek Apps Script
1. Buka https://script.google.com, kemudian klik **Projek baharu**.
2. Namakan projek, contohnya `Akhlak T3 P2 Fadhilat Ziarah`.
3. Tunjukkan manifest: **Tetapan projek** (ikon gear), tandakan **Tunjukkan fail manifes "appsscript.json" dalam editor**.

### 3. Tampal kod
1. **Code.gs**: padam kod asal dan tampal isi `Code.gs`. Tampal ID video pada baris
   `VIDEO_FADHILAT_ID` dan `VIDEO_AKIBAT_ID` (pautan penuh pun boleh).
2. **appsscript.json**: ganti isinya dengan `appsscript.json`.
3. Klik **+** di sebelah *Fail*, pilih **HTML**, taip nama `Deck`, kemudian tampal isi `Deck.html`.
4. Ulang untuk `Images`, `Permainan1`, `Permainan2` dan `Latihan`.
5. Klik **Simpan** (Ctrl+S).

`Images.html` agak besar (sekitar 600 KB). Buka fail itu dalam Notepad atau VS Code, tekan Ctrl+A, Ctrl+C, kemudian tampal ke editor Apps Script. Tunggu beberapa saat sehingga tampalan selesai sebelum menyimpan.

### 4. Semak tetapan (pilihan)
Pilih fungsi `semakTetapan` di bar atas, kemudian klik **Jalankan**. Benarkan akses apabila diminta. Log akan menunjukkan sama ada kedua-dua video boleh dibuka.

### 5. Deploy sebagai web app
1. Klik **Deploy**, kemudian **Deployment baharu**.
2. Pada ikon gear *Pilih jenis*, pilih **Apl web**.
3. Isi:
   - Penerangan: `Versi 1`
   - Laksanakan sebagai: **Saya**
   - Siapa yang mempunyai akses: **Sesiapa sahaja** (murid tidak perlu log masuk) atau **Sesiapa sahaja dalam [domain sekolah]**
4. Klik **Deploy**, kemudian **Benarkan akses** dan pilih akaun Google anda.
5. Salin **URL apl web** (berakhir dengan `/exec`). Inilah pautan slaid untuk dibuka di kelas.

Jika organisasi anda tidak membenarkan **Sesiapa sahaja**, ubah `"access"` dalam `appsscript.json` kepada `"DOMAIN"`.

### 6. Kemas kini selepas mengubah kod
**Deploy**, **Urus deployment**, ikon pensel, **Versi: Versi baharu**, kemudian **Deploy**. URL kekal sama.

## Cara guna slaid di kelas

| Kekunci / tindakan | Fungsi |
|---|---|
| Klik pada slaid, anak panah kanan, Space | Jawapan seterusnya, kemudian slaid seterusnya |
| Anak panah kiri | Undur |
| F atau butang ⛶ | Skrin penuh |
| N atau butang N | Tunjuk / sembunyi nota guru |
| Home / End | Slaid pertama / terakhir |
| Leret (skrin sentuh) | Seterusnya / sebelum |
| `URL_WEB_APP#8` | Terus ke slaid 8 |

Video: klik butang main kuning pada slaid 5 dan 9. Video dimainkan dari Google Drive.

Lembaran kerja: tab **ڤاڤرن اونتوق دچيتق** memaparkan dua halaman A4. Tekan Ctrl+P (pilih *Simpan sebagai PDF* atau pencetak).

## Bina semula daripada sumber
Fail-fail ini dijana oleh `build.py` daripada dek slaid (`akhlak/slides/p2_fadhilat/project`) dan fail permainan dalam `akhlak/slides/kuiz/`. Pengguna biasa tidak perlu menjalankannya.

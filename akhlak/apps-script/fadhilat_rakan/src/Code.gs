/**
 * Akhlak Tahun 3, Pelajaran 2: Fadhilat dan Akibat Menziarahi Rakan
 * Web app Google Apps Script: slaid, 2 permainan dan lembaran kerja.
 *
 * Halaman:
 *   <URL web app>                 slaid pengajaran
 *   <URL web app>?page=game1      Permainan 1: Fadhilat atau akibat?
 *   <URL web app>?page=game2      Permainan 2: Siapa yang buat?
 *   <URL web app>?page=latihan    Lembaran kerja (jawab dalam talian / cetak)
 */

// 1. Muat naik dua video lakonan ke Google Drive.
// 2. Kongsi setiap video: "Sesiapa yang mempunyai pautan" boleh melihat.
// 3. Salin ID fail (bahagian antara /d/ dan /view dalam pautan) dan tampal di bawah.
var VIDEO_FADHILAT_ID = 'TAMPAL_ID_VIDEO_FADHILAT_DI_SINI'; // Lakonan_Fadhilat_Kebaikan_Beradab.mp4
var VIDEO_AKIBAT_ID   = 'TAMPAL_ID_VIDEO_AKIBAT_DI_SINI';   // Lakonan_Akibat_Ali_Tidak_Beradab.mp4

var PAGES = {
  deck:    { file: 'Deck',       title: 'Akhlak T3 P2: Fadhilat dan Akibat Menziarahi Rakan' },
  game1:   { file: 'Permainan1', title: 'Permainan 1: Fadhilat atau Akibat?' },
  game2:   { file: 'Permainan2', title: 'Permainan 2: Siapa yang Buat?' },
  latihan: { file: 'Latihan',    title: 'Lembaran Kerja: Fadhilat dan Akibat Menziarahi Rakan' }
};

function doGet(e) {
  var key = (e && e.parameter && e.parameter.page) || 'deck';
  var page = PAGES[key] || PAGES.deck;
  var out;
  if (page.file === 'Deck') {
    var t = HtmlService.createTemplateFromFile('Deck');
    t.url = ScriptApp.getService().getUrl();
    t.vid = { fadhilat: cleanId_(VIDEO_FADHILAT_ID), akibat: cleanId_(VIDEO_AKIBAT_ID) };
    out = t.evaluate();
  } else {
    out = HtmlService.createHtmlOutputFromFile(page.file);
  }
  return out
    .setTitle(page.title)
    .addMetaTag('viewport', 'width=device-width, initial-scale=1')
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}

/** Dipanggil dari Deck.html untuk memasukkan Images.html. */
function include(name) {
  return HtmlService.createHtmlOutputFromFile(name).getContent();
}

/** Terima ID atau pautan penuh Google Drive; pulangkan ID sahaja ('' jika belum diisi). */
function cleanId_(v) {
  v = String(v || '').trim();
  if (!v || v.indexOf('TAMPAL_') === 0) return '';
  var m = v.match(/\/d\/([\w-]+)/) || v.match(/[?&]id=([\w-]+)/);
  return m ? m[1] : v;
}

/** Jalankan sekali dari editor untuk semak ID video dan dapatkan URL. */
function semakTetapan() {
  [['Fadhilat', VIDEO_FADHILAT_ID], ['Akibat', VIDEO_AKIBAT_ID]].forEach(function (v) {
    var id = cleanId_(v[1]);
    if (!id) { Logger.log('Video ' + v[0] + ': ID belum diisi.'); return; }
    try {
      var f = DriveApp.getFileById(id);
      Logger.log('Video ' + v[0] + ': OK, ' + f.getName() + ', akses: ' + f.getSharingAccess());
    } catch (err) {
      Logger.log('Video ' + v[0] + ': tidak dapat dibuka (' + err.message + ')');
    }
  });
  Logger.log('URL web app: ' + (ScriptApp.getService().getUrl() || 'belum di-deploy'));
}

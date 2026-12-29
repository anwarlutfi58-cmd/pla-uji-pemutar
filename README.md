# PlaUjiPemutar — pemutar YouTube Bahasa Nusantara

Aplikasi uji terpisah (paket `id.pla.ujipemutar`), BUKAN
PLA Player resmi dan tidak masuk katalog PLA Store.

uji-v0.8 menyambungkan sekalian yang kemarin belum
berfungsi, atas perintah Bos: notifikasi latar dengan
layanan depan mediaPlayback dan aksi Sebelumnya,
Putar/Jeda, Berikutnya, Berhenti (lagu tetap bunyi
saat aplikasi ditutup, geser hilang saat jeda =
berhenti, izin notifikasi diminta Android 13+);
Unduh Audio lewat DownloadManager sistem ke folder
Pengaturan, halaman Unduhan berisi catatan sungguhan,
ketuk memutar offline dari berkas, titik tiga Putar
Offline/Hapus Unduhan; Bagikan lagu lewat pemilih
sistem judul + tautan YouTube; Equalizer sistem dengan
sesi audio MediaPlayer; gambar lagu YouTube sungguhan
di baris daftar, mini player, Sedang Diputar, dan ikon
besar notifikasi, diambil di utas latar dan di-cache.
Izin manifest sekarang INTERNET, FOREGROUND_SERVICE,
FOREGROUND_SERVICE_MEDIA_PLAYBACK, POST_NOTIFICATIONS,
WAKE_LOCK, alasan sama PLA Player asli; LayananPutar
dan PenerimaAksi tidak diekspor.

uji-v0.7 memperbaiki laporan Bos atas uji-v0.6 yang
diklaim sama padahal belum: Pengaturan sekarang SATU
halaman digulir seperti ScrollView `activity_settings.xml`
asli (judul, status, Mengingat data ketika memutar, 3
sakelar, Kualitas Streaming Rendah/Menengah/Tinggi,
Folder Unduhan 3 pilihan, Warna Keseluruhan
Merah/Biru/Hijau/Ungu/Oranye, Ukuran Teks
Kecil/Sedang/Besar/Sangat Besar, tombol merah penuh
LAGU TIDAK DISUKAI), tanpa halaman Pengaturan
berikutnya/sebelumnya. Gulir bekerja dengan geser layar
dan tombol aksesibel Gulir ke atas/Gulir ke bawah
berlabel utuh. Navigasi bawah per layar seperti asli:
layar utama dan Unduhan lima kolom ikon+label
Beranda/Riwayat/Playlist/Unduhan/Pengaturan; layar
Pengaturan empat kolom label saja
Beranda/Riwayat/Playlist/Pengaturan tanpa Unduhan,
tidak kepotong.

Beranda Cerdas seperti `MainActivity.loadHomeFeed` +
`InterestFeed.kt` asli: channel dari riwayat (bobot 3),
favorit/Playlist (2), dan kata pencarian yang cocok
channel dikenal (2) diperingkat maks 3 channel, lalu
lagu LAIN dari channel sama diambil lewat padanan
`YoutubeRepository.channelSongsByName` di
`mesin-pemutar/youtube.nus` (cari channel, browse karya
channel termasuk lockup, jatuh ke pencarian nama channel
berperingkat), lagu yang sudah diputar dikeluarkan,
tidak disukai dan Shorts disaring, dicampur
selang-seling maks 30, cache tampil seketika dan segar
6 jam. Status persis asli: "Beranda: lagu-lagu lain
dari channel yang pernah Anda dengarkan: ..." / kosong
"Beranda: belum ada lagu baru..." / hint awal "Cari dan
putar lagu dulu...".

Layar lain diaudit lawan layout asli: Beranda
(PLA Player, Cari lagu di YouTube dengan Cari merah di
dalam kolom, Pilihan Mood dan Kategori, status, daftar,
mini player tepat di atas navigasi), Riwayat, Playlist
(Pilih playlist/Putar Semua/Urutkan yang benar-benar
mengurutkan), Pencarian (kolom, Cari di dalam kolom,
Filter, saran riwayat, hasil), Mood urutan asli, Sedang
Diputar digulir (gambar, judul, channel, Posisi,
sebelumnya/Putar-Jeda/berikutnya, Ulang/Timer
Tidur/Kecepatan, Lihat Antrean/Equalizer, Simpan ke
Playlist, Sukai, Tidak disukai, Mode lanjut, status,
Lagu Serupa karya lain channel sama), menu titik tiga
urutan asli, Unduhan, Antrean (ketuk melompat, titik
tiga Putar Sekarang/Hapus dari Antrean). Mini player
diketuk membuka Sedang Diputar, tombol Putar hanya
memutar, ketuk lagu tetap di daftar. Pengaturan,
tidak disukai, riwayat pencarian, dan cache Beranda
tersimpan di folder aplikasi.

Bukti layar komputer di `bukti-layar/` dirender ulang
dari panggilan gambar sungguhan `rekam-layar.nus`
(`bukti-layar/render-bukti.py`): beranda, pengaturan,
pengaturan-bawah, pengaturan-akhir, unduhan, cari,
putar, putar-bawah, gabungan. Itu bukan tangkapan HP
dan belum membuktikan sama persis di HP Bos.

Cara kerja rantai ringan PLA Player lama
(InnerTubeClient.kt dan YoutubeRepository.kt ditulis
ulang di Nusantara di `mesin-pemutar/youtube.nus`):

- Cari: InnerTube WEB_REMIX, lalu InnerTube WEB, lalu
  Invidious; Shorts disaring semua jalur.
- Aliran: InnerTube player ANDROID, lalu WEB, lalu
  Invidious. Format audio dekat 112 kbps, audio/mp4
  didahulukan untuk MediaPlayer.
- Cari, Beranda Cerdas, Lagu Serupa, dan alamat aliran
  di utas latar (`mesin-pemutar/kerja.nus`); permintaan
  Cari/Putar Bos yang datang saat Beranda dimuat
  ditunda lalu dijalankan, tidak hilang.
- Suara lewat MediaPlayer jembatan
  (`jembatan-dex/suara.nus`). Izin manifest hanya
  INTERNET. APK tanpa pustaka asli, program bytecode
  `assets/program.nbc` dijalankan VM Nusantara di dalam
  DEX, pengemas Nusantara, tanda tangan kunci PLA resmi
  dari secrets repo.

Batas jujur tahap ini: notifikasi, unduhan, bagikan,
equalizer, dan gambar lagu sudah disambungkan di kode
dan teruji logikanya di komputer, tetapi belum terbukti
di HP Bos; equalizer bergantung perangkat menyediakan
panel sistem; daftar lagu memakai halaman Lagu
Berikutnya/Sebelumnya,
bukan gulir RecyclerView; Mood dan menu titik tiga
layar penuh, bukan dialog; jalur NewPipeExtractor lama
tidak dibawa. Belum selesai sebelum diuji di HP Bos dan
dinyatakan beres.

Cara uji Bos: pengelola repo, pilih pla-uji-pemutar,
menu 7 Unduh APK terbaru, pasang, buka PlaUjiPemutar.
Putar lagu lalu tutup aplikasi: lagu harus tetap bunyi
dan notifikasi ada tombol Sebelumnya, Jeda, Berikutnya,
Berhenti. Menu titik tiga lagu: Bagikan dan Unduh
Audio. Halaman Unduhan: ketuk lagu selesai memutar
offline. Sedang Diputar: Equalizer dan gambar lagu.

Uji komputer: `uji-logika-pemutar.nus` 136 pemeriksaan
SEMUA LULUS dengan jaringan tiruan bentuk jawaban
YouTube (termasuk cari channel dan browse karya
channel). DEX diperiksa `uji-dex-program/verifikasi-dex.py`
wajib 0 kesalahan. Build GitHub Actions dari sumber,
artefak PlaUjiPemutar, prerelease uji-v0.8.

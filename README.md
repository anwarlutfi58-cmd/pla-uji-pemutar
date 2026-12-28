# PlaUjiPemutar — uji pemutar Bahasa Nusantara

Aplikasi uji terpisah (paket `id.pla.ujipemutar`), BUKAN
PLA Player resmi dan tidak masuk katalog PLA Store.

Perintah Bos 29 Desember 2026: coba sekarang playernya.
Dibangun dari infrastruktur PlaUjiToko yang terbukti cepat
di HP Bos: program bytecode `assets/program.nbc`
dijalankan VM Nusantara di dalam DEX, jembatan Android
`mentah_*` lewat `dex_panggil`, pengemas Nusantara,
tanda tangan kunci PLA resmi dari secrets repo, APK
tanpa pustaka asli.

Isi toko dibuang: unduhan, pasang/lepas, notifikasi,
internet, dan izin toko tidak ada. Manifest tanpa izin
apa pun. Jembatan suara baru `jembatan-dex/suara.nus`:
nada uji sungguhan lewat ToneGenerator Android (aliran
musik), posisi dari jam monoton, gambar ulang
dijadwalkan saat nada habis supaya lanjut otomatis.

Lagu uji enam nada buatan sendiri, bukan lagu Bos.
Logika dari Pustaka Nusantara Bersama (`pustaka/`):
`pemutar.nus` dan `pemutar-lengkap.nus`, menu kepala dan
tombol besar satu label TalkBack utuh dari `menu.nus`.

Menu: daftar lagu nada uji, Favorit, Terakhir Didengar,
Putar Acak. Ketuk lagu langsung memutar dan membuka
layar Sedang Diputar: judul, Posisi terbaca, Putar/Jeda
satu tombol, Berikutnya, Sebelumnya, Favorit lagu ini,
Putar Acak tanpa mengulang lagu yang sama, Ulang
(mati/semua/satu), Daftar Lagu. Favorit, terakhir
didengar, posisi, dan mode ulang tersimpan di folder
aplikasi.

Cara uji Bos: pengelola repo, pilih pla-uji-pemutar,
menu 7 Unduh APK terbaru, pasang, buka PlaUjiPemutar,
ketuk lagu nada uji, lalu coba Putar/Jeda, Berikutnya,
Sebelumnya, Favorit, Acak.

Uji komputer: `uji-logika-pemutar.nus` 31 pemeriksaan
SEMUA LULUS. DEX diperiksa `uji-dex-program/
verifikasi-dex.py` wajib 0 kesalahan. Build GitHub
Actions dari sumber, artefak PlaUjiPemutar, prerelease
uji-v0.1. Belum selesai sebelum diuji di HP Bos dan
dinyatakan beres.

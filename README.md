# PlaUjiPemutar — pemutar YouTube Bahasa Nusantara

Aplikasi uji terpisah (paket `id.pla.ujipemutar`), BUKAN
PLA Player resmi dan tidak masuk katalog PLA Store.

Perintah Bos 29 Desember 2026: nada uji dibuang, isi
pemutar lama adalah YouTube dan jangan berubah. Maka
uji-v0.6 ini pemutar YouTube sungguhan Bahasa Nusantara
dengan tampilan mengikuti PLA Player asli persis semua
layar (Bos 29 Des 2026 mengirim tangkapan layar:
uji-v0.4 huruf piksel tombol besar bertumpuk tidak
mirip aslinya): huruf biasa Android, latar hitam,
baris polos, Pengaturan sakelar di kanan dan pilihan
bulat yang benar-benar memilih, navigasi bawah penuh
tidak kepotong, Beranda PLA Player, Cari lagu di
YouTube, Pilihan Mood dan Kategori, daftar lagu
Sukai/titik tiga, mini player tepat di atas navigasi bawah yang
menempel di bawah layar
Beranda/Riwayat/Playlist/Unduhan/Pengaturan;
mini player diketuk langsung membuka Sedang
Diputar, tombol Putar hanya memutar tidak masuk
menu, ketuk lagu tetap di daftar seperti asli;
Pencarian kolom/Cari/Filter/saran/hasil; Sedang
Diputar judul/channel/Posisi/Lagu sebelumnya/
Putar-Jeda/Lagu berikutnya/Ulang/Timer Tidur/
Kecepatan/Lihat Antrean/Equalizer/Simpan ke
Playlist/Sukai/Tidak disukai/Mode lanjut/Lagu Serupa. Ketik judul di kolom cari asli
Android, ketuk Cari, hasil lagu YouTube tampil, ketuk
lagu memutar aliran audionya sungguhan.

Cara kerja, sama rantai ringan PLA Player lama
(InnerTubeClient.kt dan YoutubeRepository.kt ditulis
ulang di Nusantara di `mesin-pemutar/youtube.nus`):

- Cari: InnerTube WEB_REMIX (music.youtube.com, saringan
  lagu), lalu InnerTube WEB, lalu Invidious. Hasil
  kosong satu jalur lanjut jalur berikutnya.
- Aliran: InnerTube player ANDROID, lalu WEB, lalu
  Invidious (instance dinamis, cadangan tetap terakhir,
  URL lewat proxy instance). Format audio dekat 112 kbps
  seperti kualitas Menengah lama, audio/mp4 didahulukan
  karena MediaPlayer Android paling pasti memutarnya.
- Cari dan ambil alamat aliran di utas latar
  (`mesin-pemutar/kerja.nus`), layar dan TalkBack tidak
  membeku; selesai diumumkan.
- Suara lewat MediaPlayer jembatan
  (`jembatan-dex/suara.nus`), hanya panggilan mentah.
  Nada uji dan ToneGenerator sudah dibuang seluruhnya.
- Logika antrian, Putar/Jeda satu tombol, Berikutnya,
  Sebelumnya, Favorit, Putar Acak tanpa mengulang lagu
  yang sama, Ulang mati/semua/satu, posisi TalkBack
  utuh dari Pustaka Nusantara Bersama (`pustaka/`).
- Favorit, terakhir didengar, posisi, dan mode ulang
  tersimpan di folder aplikasi. Beranda berisi lagu
  terakhir didengar dan favorit.
- Izin manifest hanya INTERNET. APK tanpa pustaka asli,
  program bytecode `assets/program.nbc` dijalankan VM
  Nusantara di dalam DEX, jembatan Android `mentah_*`
  lewat `dex_panggil`, pengemas Nusantara, tanda tangan
  kunci PLA resmi dari secrets repo.

Batas jujur tahap ini: jalur NewPipeExtractor lama tidak
dibawa (pustaka Java besar, bukan Nusantara); belum ada
notifikasi/layanan latar seperti pemutar resmi, lagu
diputar saat aplikasi terbuka; belum selesai sebelum
diuji di HP Bos dan dinyatakan beres.

Cara uji Bos: pengelola repo, pilih pla-uji-pemutar,
menu 7 Unduh APK terbaru, pasang, buka PlaUjiPemutar,
ketuk Cari lagu di YouTube, ketik judul, ketuk Cari,
ketuk lagu, lalu coba Lagu sebelumnya, Putar/Jeda,
Lagu berikutnya, Ulang, Mode lanjut.

Uji komputer: `uji-logika-pemutar.nus` 70 pemeriksaan
SEMUA LULUS dengan jaringan tiruan bentuk jawaban
YouTube. `uji-jaringan-youtube.py` membuktikan cari dan
aliran dari jaringan sungguhan dan pengurai Nusantara
terhadap jawaban aslinya, tanpa mencetak kunci atau URL
aliran. DEX diperiksa `uji-dex-program/verifikasi-dex.py`
wajib 0 kesalahan. Build GitHub Actions dari sumber,
artefak PlaUjiPemutar, prerelease uji-v0.6.

# PlaUjiPemutar — pemutar YouTube Bahasa Nusantara

Aplikasi uji terpisah (paket `id.pla.ujipemutar`), BUKAN
PLA Player resmi dan tidak masuk katalog PLA Store.

uji-v0.21 memperbaiki keluhan Bos atas uji-v0.20:
Beranda hanya dua lagu, susunan sapuan lagu-lagu
Simpan-Simpan Pilihan-Pilihan, tombol notifikasi
Putar Stop Berikutnya Sebelumnya belum berfungsi.
Sebab sapuan: pembaca layar Bos mengurutkan batas
akses dari tepi kiri lalu atas (kolom), bukan atas
lalu kiri; sekarang tepi kiri batas akses naik
1 piksel mengikuti urutan catat dan lebarnya sampai
tepi kanan, jadi urutan kiri-lalu-atas dan
atas-lalu-kiri sama persis urutan catat, per lagu
utuh Lagu, Simpan ke Playlist, Pilihan lain, mini
player sesudah daftar habis. Batas sentuh nyata
tetap letak aslinya. Sebab tombol notifikasi:
callback sesi media PanggilSesi mengirim const-string
Java ke jb_sesi_aksi, padahal teks Nusantara bukan
String Java, perbandingan aksi selalu gagal dan
aksi dibuang; sekarang kode angka dibungkus Integer
(1 putar, 2 jeda, 3 berikutnya, 4 sebelumnya,
5 berhenti). Umpan Beranda baru yang pendek tidak
menimpa umpan lama penuh (digabung maks 30) dan
daftar tampil kurang dari 10 lagu tidak dianggap
segar 6 jam, dimuat ulang. Uji logika 298
pemeriksaan termasuk urutan kolom per lagu utuh.
Bukti komputer saja; belum terbukti di HP Bos.

uji-v0.20 memperbaiki keluhan Bos atas uji-v0.19:
aliran lagu gagal diambil, ketuk judul lama, gambar
lagu kotak abu-abu kosong, notifikasi latar belakang
dan tombol Putar/Stop headset Bluetooth belum
berfungsi, lagu selesai tidak lanjut di latar
belakang. Sebab lama: tiap jalur cadangan HTTP bisa
menunggu 45 detik berurutan (player ANDROID, WEB,
daftar instance Invidious diambil ulang tiap lagu,
lalu instance satu-satu tanpa batas jumlah), gambar
hanya hqdefault batas 8/12 detik satu antrean dan
gagal diantre ulang tiap gambar layar, sesi media
tidak mengiklankan PLAY_PAUSE dan tidak ada fokus
audio/penerima tombol media. Sekarang batas total
tiap permintaan pendek (player 7 detik, daftar
instance 6 detik di-cache 30 menit, Invidious maks 4
instance 7 detik, instance sukses dicoba dulu),
klien WEB_REMIX ditambah, cache alamat aliran,
pra-muat lagu berikut selagi lagu bunyi, MediaPlayer
macet siap lebih 20 detik kosongkan cache dan coba
jalur lain sekali, galat aliran juga coba sekali
alamat segar. Gambar mqdefault kecil lalu hqdefault
lalu default batas 3/5 detik, gagal tidak diantre
ulang 60 detik, antrean maks 24, gambar lagu yang
diputar tiba menyegarkan sesi media dan notifikasi.
Fokus audio diminta (AudioFocusRequest, telepon/
aplikasi lain jeda, duck volume kecil), aksi sesi
567 termasuk PLAY_PAUSE, penerima tombol media
headset/Bluetooth (putar/jeda, berhenti, berikutnya,
sebelumnya, putar, jeda), headset dicabut jeda.
Uji logika 298 pemeriksaan. Bukti komputer saja;
belum terbukti di HP Bos.

uji-v0.19 memperbaiki keluhan Bos atas uji-v0.18:
tombol Sebelumnya dan Berikutnya belum berfungsi
ketika di latar belakang, dan baris lagu judul hati
titik tiga berantakan dibanding gambar asli. Sebab
latar belakang: hasil aliran lagu baru hanya diambil
terima_kerja saat gambar layar, sedangkan gambar
ulang diposkan ke View aktivitas yang berhenti di
latar belakang, jadi lagu berikutnya tidak pernah
dimulai sampai aplikasi dibuka lagi. Sekarang utas
kerja meneruskan hasil langsung ke terima_kerja
program tamu, selesai/galat lagu langsung ke
samakan_posisi (lanjut otomatis latar belakang), dan
callback sesi media dipasang dengan Handler utas
utama eksplisit. Baris lagu persis item_song.xml
asli: bantalan 10dp, gambar 72x54dp, judul 16sp maks
dua baris, keterangan 13sp, hati dan titik tiga
tombol 44dp rapat kanan tengah baris, tinggi 76dp
(tinggi_baris_lagu). Uji logika 289 pemeriksaan.
Bukti komputer saja; belum terbukti di HP Bos.

uji-v0.18 memperbaiki keluhan Bos atas uji-v0.17:
Pilihan lain jadi layar penuh, tidak satu menu.
Di PLA Player asli SongMenu.show dan showMoodChooser
sama-sama AlertDialog satu menu: judul lagu atau
Pilihan Mood dan Kategori, daftar vertikal Sukai,
Tidak disukai, Bagikan, Putar Berikutnya, Tambah ke
Antrean, Simpan ke Playlist..., Unduh Audio di panel
tengah di atas Beranda. Sekarang Pilihan lain dan
Mood panel dialog di tengah, layar asal tetap
tergambar di belakang tetapi tombolnya tidak dicatat
(catat_nonaktif), sapuan TalkBack hanya judul lalu
isi dialog berurutan, tidak bocor ke lagu, mini
player, atau navigasi. Ketuk pilihan, ketuk di luar
panel, dan tombol Kembali menutup dialog kembali ke
layar asal persis seperti semula (pesan dan guliran
asal disimpan). Daftar Mood digulir di dalam panel,
sapuan mentok menggulir sendiri. Urutan sapuan per
lagu utuh uji-v0.17 dipertahankan. Uji logika 283
pemeriksaan. Bukti komputer saja; belum terbukti
di HP Bos.

uji-v0.17 memperbaiki keluhan Bos atas uji-v0.16:
urutan sapuan berantakan, mini player menyela di
tengah lagu lalu Simpan ke Playlist, Pilihan lain,
Putar. Mestinya per lagu utuh Lagu, Simpan ke
Playlist, Pilihan lain, mini player sesudah daftar
habis, Putar, Berikutnya, navigasi. Sebabnya strip
baris luar jendela uji-v0.16 menumpuk ke atas dari
tepi bawah jendela dan menimpa baris terlihat
terakhir, jadi urutan geometri batas yang dipakai
pembaca layar tidak sama urutan catat. Sekarang
strip baris luar 1 piksel di pita kosong yang
dicadangkan di atas dan bawah jendela gulir, tepi
atasnya naik persis urutan catat, klip mengecil
sebesar pita, tidak menimpa baris terlihat, mini,
atau navigasi. Audit urutan geometri di uji logika
memeriksa Beranda atas/tengah/mentok, Pengaturan
atas/tengah/mentok, Sedang Diputar atas/mentok,
Mood, menu lagu, dan Unduhan: urutan tepi atas
lalu kiri sama persis urutan catat. Uji logika 268
pemeriksaan. Bukti komputer saja; belum terbukti
di HP Bos.

uji-v0.16 memperbaiki keluhan Bos atas uji-v0.15:
mini player campur Simpan ke Playlist dan tombol
lain, Pengaturan masih ada mini, notifikasi tidak
sama asli, gulir mentok. Sebab campur: strip batas
baris luar jendela ditaruh DI BAWAH jendela gulir,
persis menimpa daerah mini player dan navigasi,
jadi fokus/jari di mini membaca baris luar. Sekarang
strip 2 piksel di DALAM jendela menumpuk ke atas
dari tepi bawah jendela; daerah mini dan navigasi
bersih terpisah. Chrome per layar persis layout
asli: Beranda/Riwayat/Playlist mini + navigasi lima
berikon (activity_main.xml); Pengaturan TANPA mini,
navigasi empat label Beranda/Riwayat/Playlist/
Pengaturan (activity_settings.xml); Unduhan/Antrean/
Pencarian mini saja tanpa navigasi
(activity_list.xml/activity_search.xml); Sedang
Diputar tanpa mini/navigasi. Notifikasi memakai
sesi media Android asli seperti Media3 PLA Player:
metadata judul/channel/gambar/durasi, keadaan putar
posisi/kecepatan, MediaStyle.setMediaSession, dan
callback PanggilSesi, supaya panel sistem
menampilkan gambar lagu penuh, garis posisi, dan
Sebelumnya/Jeda/Berikutnya di tengah. Uji logika
256 pemeriksaan termasuk Pengaturan tanpa mini,
strip tidak menimpa mini, Unduhan tanpa navigasi.
Bukti komputer saja; belum terbukti di HP Bos.

uji-v0.15 memperbaiki tiga keluhan Bos atas uji-v0.14
dari tangkapan layar 29 Des 2026 sore. Pertama,
notifikasi media menampilkan tiga tombol Putar semua:
sebabnya addAction jembatan memakai ikon play
17301540 untuk semua aksi. Sekarang tiap aksi ikonnya
sendiri seperti PlaMediaNotificationProvider asli
(ic_prev, ic_pause/ic_play, ic_next, ic_stop), di sini
padanan android.R.drawable ic_media_previous 17301541,
ic_media_pause 17301539, ic_media_play 17301540,
ic_media_next 17301538, ic_delete 17301533 untuk
Berhenti, label Sebelumnya, Jeda/Putar, Berikutnya,
Berhenti, tiga pertama di tampilan ringkas. Kedua, di
Pengaturan mini player menimpa tombol merah LAGU TIDAK
DISUKAI: sebabnya tinggi isi dinyatakan 3,45 lebar
layar padahal isi sebenarnya 3,50, jadi gulir mentok
berhenti terlalu awal. Sekarang tinggi isi 3,56
(isi persis 3,50 plus ruang bawah 0,06) dan jendela
gulir berhenti tepat di atas mini player, tombol
merah utuh di atas mini saat digulir mentok. Ketiga,
sapuan TalkBack mentok di lagu/menu terakhir terlihat:
sebabnya semua baris luar jendela dijepit ke batas yang
sama persis bertumpuk identik, sehingga terlewat
penyaringan/urutan batas TalkBack dan fokus tidak
pernah mendarat di baris berikutnya. Sekarang baris
luar strip tipis berbeda-beda berurutan urutan catat
di tepi jendela, rantai jelajah dikunci dua arah
(setAccessibilityTraversalAfter dan Before tiap
sinkron), tiap Button dinyatakan screenReaderFocusable
dan visibleToUser, salah ketik nilai_nilai_baru di
akses_fokus_slot diperbaiki, dan fokus yang mendarat
menggulir jendela sampai baris itu utuh terlihat,
sapuan maju dan balik sampai habis. Uji logika 251
pemeriksaan termasuk batas luar tidak identik, sapuan
berurutan Pengaturan dan Beranda sampai terakhir dan
balik, dan tombol merah utuh di atas mini mentok.
Bukti komputer saja; belum terbukti di HP Bos.

uji-v0.14 memperbaiki keluhan Bos atas uji-v0.13:
tombol Putar besar sejajar kolom navigasi bawah, bukan
di sebelah mini player, dan tombol bawah berubah-ubah.
Sebabnya kotak catat Putar/Jeda dibuat selebar 0,17
layar setinggi bilah mini. Sekarang Putar/Jeda dan
Lagu berikutnya tombol kecil persegi (0,115 lebar
layar) berdampingan di ujung kanan bilah mini di
sebelah judul seperti ImageButton 52dp asli, judul
berhenti tepat sebelum tombol Putar. Tombol bawah
cukup LIMA permanen Beranda, Riwayat, Playlist,
Unduhan, Pengaturan di semua layar utama termasuk
Pengaturan (sebelumnya empat tanpa Unduhan), Unduhan,
Pencarian, Mood, Menu lagu, dan Antrean (sebelumnya
tanpa navigasi), mini player tepat di atasnya.
Urutan sapuan TalkBack: mini player, Putar/Jeda, Lagu
berikutnya, lalu lima navigasi, tidak campur.

uji-v0.13 memperbaiki uji-v0.12 yang bisa dibuka
tetapi tidak dibacakan TalkBack di HP Bos. Sebabnya
delegasi aksesibilitas yang di uji-v0.12 dipasang di
tiap Button menelan semua aksi: performAccessibilityAction
mengembalikan hasil jb_akses_aksi apa adanya, dan untuk
aksi fokus TalkBack (64), klik (16), lepas fokus (128)
hasilnya salah, sehingga Android tidak pernah memasang
fokus aksesibilitas dan tidak ada label yang dibacakan.
Sekarang hasil salah diteruskan ke invoke-super
performAccessibilityAction seperti delegasi bawaan
Android/PLA Player asli (penangkap galat juga), tiap
Button sinkron memakai setContentDescription label utuh
satu kali di samping teksnya, slot kosong labelnya
dibersihkan, dan batas label naik 127 menjadi 511
karakter supaya pengumuman lagu panjang tidak kepotong.
Pemeriksa workflow menjaga pola ini tidak hilang.
Gulir mentok, urutan mini, dan tampilan uji-v0.12
dipertahankan.

uji-v0.12 memperbaiki keluhan Bos atas uji-v0.11:
sapuan TalkBack mentok di lagu/menu terakhir terlihat
harus mengusap layar sendiri, dan urutan tombol mini
berantakan (mini, Beranda, Putar, Playlist, Berikutnya).
Sebabnya dua: aksi gulir TalkBack datang sebagai
Integer Java sehingga perbandingan aksi == 4096 di
jembatan selalu salah dan aksi gulir tidak pernah
jalan; dan baris di luar jendela gulir tidak dicatat
sebagai tombol, jadi sapuan berhenti di baris terakhir
terlihat. Sekarang semua baris dicatat (kolam tombol
192, cukup 30 lagu x 3 plus kepala/mini/navigasi),
batas baris luar dijepit ke tepi jendela, fokus
TalkBack yang mendarat di baris luar menggulir jendela
sendiri sampai baris itu terlihat
(akses_fokus_slot, delegasi akses di tiap tombol),
ketuk dua kali mengklik slot-nya sendiri (klik_slot),
klik sentuh melewati baris luar, dan urutan jelajah
TalkBack dikunci setAccessibilityTraversalAfter
mengikuti urutan catat: mini player, Putar/Jeda,
Berikutnya, baru Beranda, Riwayat, Playlist, Unduhan,
Pengaturan. Berkas panjang (layar, aksi, sentuh,
keadaan, fitur, youtube, kelas-android, dan lain-lain)
dipecah menjadi berkas pendek sendiri-sendiri maks
300 baris, urutan isi sama. Uji logika 230 pemeriksaan.

uji-v0.11 memperbaiki layar hitam uji-v0.10 di HP
Bos: jembatan memanggil Landroid/graphics/PathParser;
yang tidak ada di Android (yang publik AndroidX, rangka
android.util.PathParser tersembunyi), NoClassDefFoundError
lolos dari tangkap galat berjenis Exception, kunci dan
bendera gambar tidak dilepas, frame tidak pernah
terposting. Sekarang data jalur ikon diurai sendiri di
jembatan-dex/layar.nus menjadi android.graphics.Path
publik, coba/tangkap backend DEX berjenis Throwable,
bendera gambar direset saat gagal, dan
uji-dex-program/periksa-kelas-android.py memeriksa
setiap kelas Android yang dirujuk ada di android.jar
publik sebelum APK dikirim.

uji-v0.10 menyamakan tampilan dengan PLA Player asli
dari dua tangkapan Bos: tanpa bilah PlaUjiPemutar
(NoActionBar, bilah status ungu), CARI dan PILIHAN
MOOD DAN KATEGORI merah huruf besar sudut kecil,
semua tombol Material merah huruf besar, status
"Memutar: judul, oleh channel" tetap saat jeda,
baris lagu judul dua baris, mini player
"judul — channel" putih dua baris, ikon vektor
PathParser persis drawable asli (rumah, riwayat
bulat, hati, unduhan, kunci pengaturan, putar,
jeda, berikutnya, sebelumnya), skala huruf dan
tinggi baris mengikuti layout asli, Sedang Diputar
tanpa judul kepala, Unduhan tanpa navigasi bawah.
Beranda Cerdas tetap campuran channel selang-seling;
data uji terpisah dari PLA Player resmi, jadi
channel yang muncul mengikuti riwayat aplikasi uji.

uji-v0.9 memperbaiki tangkapan Bos atas uji-v0.8:
tombol terlihat Gulir ke atas/Gulir ke bawah dibuang
karena tidak ada di PLA Player asli; Pengaturan dan
Sedang Diputar digulir dengan geser layar seperti
ScrollView asli sampai tepi navigasi/bawah layar;
daftar lagu Beranda/Riwayat/Playlist/Unduhan/Antrean,
saran dan hasil pencarian, Mood, menu titik tiga, dan
Lagu Tidak Disukai satu daftar panjang digulir seperti
RecyclerView/dialog asli, tanpa Halaman dan tanpa
Lagu Berikutnya/Lagu Sebelumnya. TalkBack mendapat
aksi gulir dua jari dari wadah gulir aksesibilitas
seperti ScrollView asli, bukan tombol terlihat. Isi
yang tergulir diklip Canvas di jendela daftar supaya
tidak menggambar di bawah kepala, mini player, atau
navigasi; tombol transparan baris separuh terlihat
dijepit ke bagian terlihat. Mini player judul/channel
dipotong elipsis di daerah judul, ikon Putar/Jeda dan
Berikutnya terpisah tidak bertumpuk, label TalkBack
tetap judul utuh. Audit layar yang sama memeriksa
Beranda, Riwayat, Playlist, Mood, Pencarian, hasil,
Unduhan, Pengaturan, Lagu Tidak Disukai, menu lagu,
Antrean, dan Sedang Diputar.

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
berikutnya/sebelumnya. Navigasi bawah per layar seperti asli:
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
(`bukti-layar/render-bukti.py`): beranda, beranda-gulir, pengaturan,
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
di HP Bos; rasa geser dan gulir dua jari TalkBack juga
belum terbukti di HP Bos; equalizer bergantung
perangkat menyediakan panel sistem; Mood dan menu
titik tiga layar penuh, bukan dialog; jalur
NewPipeExtractor lama
tidak dibawa. Belum selesai sebelum diuji di HP Bos dan
dinyatakan beres.

Cara uji Bos: pengelola repo, pilih pla-uji-pemutar,
menu 7 Unduh APK terbaru, pasang, buka PlaUjiPemutar.
Beranda geser daftar panjang ke bawah, Pengaturan
geser sampai LAGU TIDAK DISUKAI, mini player ketuk
Putar/Jeda dan Berikutnya, ketuk mini masuk Sedang
Diputar lalu geser. Putar lagu lalu tutup aplikasi:
lagu harus tetap bunyi
dan notifikasi ada tombol Sebelumnya, Jeda, Berikutnya,
Berhenti. Menu titik tiga lagu: Bagikan dan Unduh
Audio. Halaman Unduhan: ketuk lagu selesai memutar
offline. Sedang Diputar: Equalizer dan gambar lagu.

Uji komputer: `uji-logika-pemutar.nus` 298 pemeriksaan
SEMUA LULUS dengan jaringan tiruan bentuk jawaban
YouTube (termasuk cari channel dan browse karya
channel). DEX diperiksa `uji-dex-program/verifikasi-dex.py`
wajib 0 kesalahan. Build GitHub Actions dari sumber,
artefak PlaUjiPemutar, prerelease uji-v0.21.

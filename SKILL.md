---
name: "Horror Village Video AI Portrait — Claude, Muse AI, ChatGPT, Gemini & Antigravity"
description: "Create Indonesian village horror story videos in 9:16 flat 2D cartoon style at night (indigo + one amber oil lamp) — a 3–6 part series ending in TAMAT, built on a village taboo 'JANGAN...' with one guessable TELL; calm narration, horror from narration + silence + music + sound effects; every series closes with an aqidah correction. Instructions are in Indonesian; the videos are in Indonesian."
---

# Horror Village Video AI Portrait — Claude, Muse AI, ChatGPT, Gemini & Antigravity

Skill video cerita horor fiksi Islami bergaya kartun 2D datar malam hari:
dinding indigo, cahaya bulan biru dingin, SATU lampu minyak amber sebagai
satu-satunya cahaya hangat. Serial pendek 3–6 bagian, satu pantangan kampung
per serial. Horor datang dari narasi + hening + musik + efek suara — bukan
gore, bukan jumpscare beruntun. Setiap serial dilabeli fiksi (#CeritaFiksi)
dan bagian TAMAT ditutup pelurusan akidah.

> **Catatan bahasa:** isi skill ini berbahasa Indonesia karena videonya
> berbahasa Indonesia (narasi, dialog, subtitle). Judul dan nama skill
> berbahasa Inggris supaya mudah ditemukan di marketplace.

Skill ini berdiri sendiri — jangan mencampur isinya ke skill lain.

> **Versi gratis (GitHub):** edisi gratis ini memuat pustaka contoh (28 bangunan, 20 benda kampung, 4 vegetasi), kosakata gerakan 64 dari 107, dan semua aturan inti (karakter, struktur, TELL, syariah, TAMAT + pelurusan akidah). Pustaka lengkap — 70 bangunan, 7 vegetasi, 6 aset gambar PNG, dan kosakata gerakan lengkap 107 gerakan — ada di versi lengkap di Agensi.io: https://www.agensi.io/skills/horror-village-video-ai-portrait

## 1. Identitas & format

- **Nama:** Horror Village Video AI Portrait — Claude, Muse AI, ChatGPT, Gemini & Antigravity. **Versi:** v1.9.
- **Format:** serial 3–6 bagian (minimal 3 part, maksimal 6 part — jumlah part
  tergantung cerita horor yang diambil; Part 1, Part 2, …, Part N (TAMAT));
  tiap bagian berakhir cliffhanger ("Bersambung…"), kecuali part terakhir
  yang menutup dengan refleksi + pelurusan akidah. Jumlah part ditetapkan
  sebelum naskah ditulis (berdasarkan bahan cerita) dan tidak diubah di
  tengah jalan.
- **Durasi per bagian (bawaan): 150–190 detik** (2,5–3,2 menit). **Versi padat:
  90 detik per bagian** (opsional) — bila memilih padat,
  pakai jatah kata §6 kolom "padat" dan tetap pertahankan: hook + pantangan di
  5 detik pertama, satu TELL, peringatan sesepuh, dan pelurusan akidah di TAMAT.
- **Teknis:** 9:16, 1080×1920, 30 fps, h264 + AAC. Gambar digambar dengan kode
  (Python + PIL/ffmpeg, lihat tabel palet di §2) — tanpa generator gambar AI.
- **Label:** setiap bagian mencantumkan #CeritaFiksi. Judul memakai formula
  "JANGAN [melanggar pantangan]" + PART n.

## 2. Gaya visual

- **Palet malam:** dinding kayu indigo/biru gelap, langit ungu-biru, cahaya bulan
  biru dingin dari jendela; SATU sumber cahaya hangat (lampu minyak amber).
  Chiaroscuro kuat — horor dari gelap + satu lampu, bukan dari warna darah
  (tidak ada darah merah mencolok). Lantai kayu cokelat hangat. Adegan luar:
  daun pisang hijau teal disinari dari belakang, langit senja ungu, bulan
  purnama, atap genteng.

**Palet warna (RGB):**

| Nama | RGB | Pakai |
|---|---|---|
| INDIGO | (20, 27, 51) | dinding / latar malam |
| INDIGO_D | (14, 19, 38) | bayangan dalam |
| INDIGO_L | (24, 33, 58) | dinding terang |
| FLOOR | (46, 32, 19) | lantai kayu |
| FLOOR_D | (34, 23, 13) | lantai gelap |
| MOON | (207, 228, 255) | bulan / cahaya bulan |
| MOON_RIM | (176, 198, 232) | rim light sisi bulan, alpha ~110 |
| AMBER | (255, 179, 71) | lampu minyak / rim light sisi lampu |
| AMBER_DEEP | (255, 123, 0) | api lampu |
| SHROUD | (244, 246, 248) | kafan putih |
| SHROUD_SH | (201, 210, 220) | bayangan kafan |
| SIL | (10, 13, 24) | siluet tokoh |
| SIL_EDGE | (16, 20, 34) | tepi siluet |
| GOLD | (217, 164, 65) | kartu judul serif emas |
| HIJAB | (186, 122, 138) | hijab pink/mauve |
| HIJAB_D | (148, 92, 108) | bayangan hijab |
| SARUNG | (24, 22, 40) | sarung gelap |
| SARUNG_L | (52, 48, 80) | garis kotak sarung |

Cahaya = lingkaran gradasi radial yang digambar DI BELAKANG siluet, bukan di
depannya. Jangan pakai filter blur/glow berat — lambat saat render.
**0 piksel merah-darah:** tidak ada warna dengan R>180, G<70, B<70 di
pustaka ini.
- **Satu set dipakai ulang** di semua video (hemat produksi): interior rumah kayu
  (dinding papan vertikal, jendela + bulan + bintang, jam dinding bundar berpendar,
  meja kecil + lampu minyak, tikar, bangku bambu, pintu terbuka yang gelap);
  dapur (rak + guci, peralatan gantung, uap panci); kamar mandi (ubin biru,
  keran); eksterior kampung (rumah panggung berjendela hangat, jalan tanah,
  pohon palem, pemakaman dengan nisan putih, rumpun pisang, sumur tua berpenutup
  kayu).
- **Komposisi 9:16:** sebagian besar shot statis medium/wide dari satu sudut
  ruangan; close-up HANYA untuk momen kunci (kepala jenazah berkafan, wajah
  peniru, tangan keluar dari kafan, penutup sumur dari atas). Figur diletakkan
  di tepi frame dengan ruang gelap di tengah — kekosongan gelap itu sendiri yang
  menakutkan. Tidak ada teks yang keluar frame; subtitle selalu satu baris.
- **Transisi:** potongan keras (hard cut) antar shot statis; push-in pelan pada
  gambar seram (jenazah duduk, tangan keluar); tanpa transisi mewah. Gerakan
  karakter minimal (kosakata lengkap di §3.2 — berjalan masuk, kepala menoleh,
  tangan muncul, membuka pintu, dan puluhan gerakan lain) — yang bekerja
  adalah cerita + suara. Pemakaian tetap sedikit dan pelan, satu gerakan
  jelas per ketukan.
- **Tipografi:** kartu judul di ATAS TENGAH, huruf serif kapital warna emas
  ("JENAZAH BERPINDAH TEMPAT — PART 2", "PISANG TERLARANG"). Subtitle di TENGAH
  BAWAH, sans-serif putih satu baris, KATA KUNCI diwarnai kuning/amber — kata
  kunci = petunjuk misteri, penonton membaca sambil mendengar.
- **Thumbnail:** thumbnail RANCANGAN (bukan screenshot, bukan frame hitam bawaan): satu momen kunci serial, digambar sebagai poster. Buat tiga konsep thumbnail per serial; pilih satu.

### Kabut — elemen atmosfer resmi

Kabut adalah elemen atmosfer resmi skill ini: pita putih-biru tembus
pandang horizontal di tengah frame — tipis, nyaris tak terlihat, tapi
membuat jarak dan kedalaman terasa.

- **(a) Kabut pita horizontal:** satu pita putih-biru tembus pandang
  selebar frame, tinggi ~400 px, di tengah frame (y≈1300 pada kanvas
  1080×1920). Warna RGB ~(184, 193, 211) — putih kebiruan, bukan putih
  murni. Opasitas SANGAT rendah: alpha maks ~23/255 (~9%) di aset yang
  terukur — kabut hanya memburamkan tipis, tidak menutupi apa pun.
  Pita digeser horizontal pelan, 15 px/detik (lihat (d)).
- **(b) Kabut tanah:** pita kedua yang sama, lebih rendah, di permukaan
  tanah/jalan (y≈1520 pada kanvas portrait) — menutupi kaki dan bagian
  bawah frame, supaya tokoh seolah berdiri di dalam kabut dan jarak
  (jalan, kebun, pemakaman) terasa dalam. Kabut tanah digeser lebih
  pelan, 10 px/detik.
- **(c) Kapan dipakai:** adegan malam LUAR ruangan (jalan tanah, kebun
  pisang, pemakaman, depan rumah) — terutama saat makhluk muncul atau
  mendekat (kabut menebal sesaat sebelum penampakan), dan sebagai
  transisi antar adegan luar (kabut menutup ujung shot, lalu shot
  berikutnya dibuka dari balik kabut). TIDAK dipakai di interior rumah
  (ruang tamu, dapur, kamar mandi) — di dalam rumah yang bekerja adalah
  gelap + satu lampu, bukan kabut.
- **(d) Cara menggambar:** aset `fog_band.png` (1080×400, RGBA) ditempel
  sebagai lapisan PNG transparan DI ATAS latar dan tokoh — kabut paling
  atas, tapi karena opasitasnya sangat rendah tokoh di bawahnya tetap
  terbaca. Tepi kiri-kanan pita WAJIB disamarkan (jendela alpha 15% di
  tiap tepi — lihat fungsi `paste_fog` di `latar_horor.py`) supaya pita tidak
  tampak sebagai persegi panjang. Gerak: pita digeser horizontal pelan
  10–15 px/detik; LAPIS GANDA dengan kecepatan beda — pita tengah
  15 px/detik, kabut tanah 10 px/detik — supaya kedalamannya terasa
  (lapisan yang satu bergerak lebih lambat dari yang lain). Untuk loop
  tanpa lompatan, pita ditempel dua kali (x dan x−lebar frame) sehingga
  ujungnya menyambung.
- **(e) Batasan (WAJIB):** kabut TIDAK BOLEH menutupi wajah, TELL
  (pita jenazah, senyum peniru), atau karakter utama — bila kabut
  menutupi wajah/TELL, turunkan opasitasnya atau geser pitanya. Kabut
  tidak boleh membuat adegan tidak terbaca: siluet tokoh dan satu lampu
  amber harus tetap terlihat jelas di balik kabut. MAKSIMAL dua lapis
  pita per frame (tengah + tanah) — jangan menumpuk lebih banyak.
  Di close-up (wajah, tangan, TELL), kabut boleh dipakai sangat tipis
  atau tidak sama sekali.

### Pustaka benda latar (v1.7–v1.9)

Pustaka benda latar ini bisa digambar langsung: file `latar_horor.py`
(Python + PIL, tanpa generator gambar AI) berisi 37 objek/fungsi + 4 latar
komposit, dipakai di KEDUA orientasi (posisi dalam fraksi kanvas, panjang
dalam satuan H/1920 — satu fungsi yang sama menghasilkan komposisi yang
sama di portrait 1080×1920 dan landscape 1920×1080). Ditambah 28 bangunan kode contoh (tiga modul pendamping + registry gabungan `BANGUNAN` di `latar_horor.py`), 20 benda kampung kode (modul `benda_kampung.py`, registry `BENDA_KAMPUNG`), 4 vegetasi tanah contoh (`vegetasi_tanah.py`, registry `VEGETASI_TANAH`). Versi gratis ini tidak menyertakan aset gambar PNG di `aset/` — fungsi latar memakai gambar-kode bila aset tidak ada, pose jongkok (`squat`),
dan 3 varian genggaman (`grip1`/`grip2`/`jinjing`) — lihat ringkasan di bawah.

**Aturan 3 lapis (WAJIB):** tiap shot luar ruangan punya
BG (langit, bulan, bintang, siluet jauh, rumah jauh), MG (rumah, pohon,
pagar, jalan, sumur, nisan), FG (rumput, semak, batu, kabut tanah) —
maksimal ~6 elemen besar per lapis; FG tidak boleh menutupi wajah tokoh
atau teks. Tiap scene di shot plan menyebut preset latarnya (jalan kampung
/ depan rumah / pemakaman / interior) dan mendaftar ≥5 benda latar (3+ di
BG/MG). Tidak ada dinding/tanah kosong selebar >1,5 m di frame mana pun.

**Aturan menapak (WAJIB):** setiap objek yang berdiri di tanah
HARUS punya (a) pangkal tepat di garis tanah/horizon-nya, (b) bayangan
kontak — elips gelap opacity 20–40% tepat di bawah titik sentuh
(`contact_shadow()`), (c) TIDAK ADA yang melayang: lentera HARUS punya tali
+ tiang gantungan yang jelas, pagar HARUS menapak (tiang sampai tanah),
rumah HARUS duduk di tanah / di atas tiang panggung yang menapak, panci
HARUS di atas kompor, peralatan gantung HARUS punya kait ke rak. Pohon
yang jadi fokus HARUS memperlihatkan akarnya (`big_tree()` — akar terlihat
di tanah). 0 piksel merah-darah di pustaka ini (cek: R>180, G<70, B<70 = 0).

**Katalog (fungsi di `latar_horor.py`):** langit `sky()`, bintang `stars()`,
bulan `moon()`, awan gelap `dark_clouds()`, siluet jauh `distant_trees()`,
tanah `ground()`, jalan melengkung + titik lenyap `road()` (+ `road_x_at()`),
rumput `grass_tufts()`, semak `bush()`, batu `big_rock()`, pohon pisang
`banana_plant()` + `banana_leaf()`, palem `palm_tree()`, pohon rindang
berakar `big_tree()`, rumpun bambu `bamboo_clump()`, rumah papan
`house()` (dekat/jauh/gubuk/panggung + jendela 4-kotak + pintu),
pagar bambu `fence_bamboo()`, pagar kayu rendah `fence_wood_low()`,
gerbang bambu `bamboo_gate()`, tiang lampu jalan `streetlamp()`, lentera
gantung berayun `hanging_lantern()`, lampu minyak `oil_lamp()`, sumur tua
`well()` (penutup kayu + katrol + tali + ember), pemakaman `graveyard()` +
nisan 3 bentuk `gravestone()`, dinding interior `interior_wall()`, lantai
`interior_floor()`, jam dinding `wall_clock()`, jendela 4-kotak interior
`window_4pane()`, tikar `tikar()`, bangku bambu `bamboo_bench()`, meja +
lampu `small_table()`, rak + guci `shelf_jars()`, panci + uap `pot_steam()`,
ubin + keran `bathroom_tiles()`, kunang-kunang `fireflies()`, kabut
`fog_band()`/`paste_fog()` (v1.6, dipertahankan).

**Catatan gambar:** daun pisang digambar sebagai bilah melengkung +
tulang tengah + urat samping (ujung tidak terpotong tepi); palem
berpelepah menjuntai, bukan garis kipas; rumah panggung punya tiang +
tangga; pohon rindang memperlihatkan akarnya.

**PATOKAN POHON:** penempatan pohon yang dipakai skill ini: rumpun pisang di
KANAN jalan, pangkal di garis horizon — utama (u=0,917, v=0,677) skala 0,95
+ kecil (u=0,838, v=0,648) skala 0,55; bulan BEBAS di kanan atas
(u=0,769, v=0,130) r=95 px — TIDAK BOLEH ditutup tajuk; jalan + tokoh bebas
di kiri-tengah; jendela rumah jauh digeser ke kiri supaya tidak tertutup
rumpun kecil. DITOLAK: satu pohon raksasa skala 2,0 di TENGAH jalan
(u=0,602, v=0,672) — batangnya tepat di tengah jalan,
tajuk selebar ~1.150 px menutupi bulan setengah + memaksa rumah digeser.
Pohon pisang sebagai SUMBU hanya bila ceritanya memang tentang pohon itu
(bila ceritanya memang tentang pohon pisang): sumbu = rumpun di horizon kanan + makhluk di
samping batangnya, BUKAN pohon raksasa di tengah jalan. Konsistensi antar
shot: SATU latar jalan dipakai ulang di semua shot jalan dalam satu serial
— posisi pohon, rumah, pagar, dan titik lenyap (u=0,648, v=0,651) TIDAK
berubah antar shot (hanya tokoh + kabut + jendela yang berubah).

**4 latar komposit (fungsi di `latar_horor.py`, sudah termasuk kabut 2
lapis di luar ruangan):** `build_road_bg()` — jalan kampung malam (pohon +
rumah + pagar + lentera + jalan + bulan + bintang + kabut sekaligus);
`build_home_bg()` — depan rumah/teras; `build_graveyard_bg()` — kebun
belakang/pemakaman + sumur + gerbang; `build_interior_bg()` — interior
ruang tamu (TANPA kabut, sesuai v1.6). Perintah uji: `python3 latar_horor.py .`
→ 8 frame uji (4 adegan × portrait + landscape).

**Tambahan v1.8 — 28 bangunan kode contoh (versi gratis) + tanpa aset gambar:**

- **28 bangunan kode contoh** (Python + PIL, tanpa generator gambar AI), tiga
  modul pendamping `latar_horor.py` — tiap bangunan = satu fungsi
  `nama(L, cu, cv, s=1.0)`; (cu, cv) = tengah alas di garis tanah, s =
  skala; semua menapak + `contact_shadow()` di alas, 0 piksel merah-darah,
  deterministik, tanpa watermark/orang. Registry gabungan di
  `latar_horor.py`: `BANGUNAN = {**RUMAH_JADUL, **RUMAH_MODERN,
  **BANGUNAN_LAIN}` (28 kunci, tanpa tumpang tindih). Modul TIDAK mengimpor
  `latar_horor` di top-level (hindari circular import); bila modul tidak
  ada, registry kosong dan fungsi latar lama tetap jalan.
  - `rumah_jadul.py` — 10 rumah tradisional contoh (`RUMAH_JADUL`):
    rumah_panggung_kayu, rumah_panggung_bambu, rumah_joglo, rumah_limasan,
    rumah_gadang, rumah_papan, rumah_atap_ijuk, rumah_kampung_pelana,
    gubuk, rumah_betang.
  - `rumah_modern.py` — 10 rumah jaman sekarang contoh (`RUMAH_MODERN`):
    rumah_minimalis_1lt, rumah_minimalis_2lt, rumah_cluster,
    rumah_subsidi_36, rumah_garasi, ruko, rumah_balkon, rumah_taman,
    rumah_atap_datar, rumah_townhouse.
  - `bangunan_lain.py` — 8 bangunan kampung contoh (`BANGUNAN_LAIN`):
    masjid_kampung, mushola, posronda_kayu, warung_kopi, saung_bambu,
    balai_desa, sekolah_dasar, lumbung_padi. Masjid/mushola digambar hormat
    (kubah + menara rapih, tanpa azan/ayat sebagai elemen visual); merah
    bendera = merah-malam (158,52,48), R<180.
- **Aset gambar tidak termasuk dalam versi gratis ini** — pustaka lengkap
  (70 bangunan + 6 aset gambar PNG transparan di `aset/`: palem_jauh,
  tajuk_rindang, atap_teras, jam_dinding, daun_pisang, langit_malam) ada
  di versi lengkap di Agensi.io. Tanpa aset, semua fungsi latar memakai
  gambar-kode (teruji: 8 frame tetap render).
- **Perbaikan kode:** `banana_leaf()` — cek pemendekan daun kini memakai
  bbox seluruh bilah setelah rotasi (bukan hanya ujung) + margin keamanan
  30 px (cacat v1.7: daun sudut −75° sisinya terpotong tepi, margin terukur
  1 px → kini 39 px).
- **Verifikasi v1.8:** 98 frame uji, 0 piksel merah-darah; 8 frame standar tanpa regresi.
- 

**Tambahan v1.9 — 20 benda kampung + 7 vegetasi + pose squat + 3 varian grip:**

Benda-benda kampung v1.9 boleh dipegang tokoh dengan benar, dan tokoh boleh berjongkok memeriksa tanah.

- **20 benda kampung kode** (Python + PIL, tanpa generator gambar AI),
  SATU modul `benda_kampung.py` (gabungan `benda_alat.py` + `benda_rumah.py`
  + `benda_api.py`), registry `BENDA_KAMPUNG` (20 kunci) — tiap benda =
  fungsi `nama(L, cu, cv, s=1.0)`; (cu, cv) = tengah alas di garis tanah;
  semua menapak + `contact_shadow()` di alas, 0 piksel merah-darah,
  deterministik, tanpa watermark/orang. Diimpor `latar_horor.py`
  (try/except, fallback `{}` bila modul tidak ada). Registry `BANGUNAN`
  (28 kunci) TIDAK DIUBAH isinya.
  - Alat kerja (7): parang — senjata tokoh utama di cerita pohon pisang (benda kunci,
    bilah melengkung + gagang kayu 2 paku keling, ≈97×608 px portrait),
    cangkul (≈145×655), golok (≈93×466), arit (≈351×328), kapak (≈167×523),
    linggis (≈45×613), garpu_tanah (≈133×561).
  - Benda rumah (7): ember (≈161×233), gayung (≈131×154), kendi (≈201×229),
    bakul (≈207×153), sapu_lidi (≈117×332), tikar (≈113×323),
    kursi_bambu (≈187×259).
  - Penerangan + lainnya (6): petromak (≈123×225, kaca amber menyala),
    obor (≈53×401, api amber di ujung bambu), senter (≈451×157, tergeletak
    + kerucut cahaya ke kanan), tali_tambang (≈241×100, gulungan),
    gerobak_dorong (≈307×191, bak + 2 gagang + 1 roda + 2 kaki),
    karung (≈157×199, goni terikat tali).
  - Ukuran = bbox terukur frame uji portrait s=1.0 (≈, termasuk bayangan
    kontak); di landscape kalikan 0,5625. Api/lampu pakai amber
    (255,179,71) — G=179, aman dari cek merah-darah.
- **4 vegetasi tanah contoh** — modul sendiri `vegetasi_tanah.py`, registry `VEGETASI_TANAH` (4 kunci), konvensi sama (menapak + bayangan kontak, 0 piksel merah-darah): rumput (≈142×68, rumpun rapat 11 helai), ilalang (≈139×254, 6 helai tinggi condong + ujung berbunga pucat), semak (≈382×134, lebar berlapis 3 massa + ranting), batu_kecil (≈167×31, 3 batu tersebar). Tiga vegetasi lain (alang_alang, daun_gugur, genangan) ada di versi lengkap. MELENGKAPI
  latar tanah — BUKAN mengganti pohon pisang patokan.
- **Pose jongkok (`squat`)** — spesifikasi geometri di §3 + `squat` di kolom
  Pose 4 tokoh manusia (Rian/Diki, Ibu Rian, Mbah Kamil, Pakde): tinggi
  jongkok ~50–60% tinggi berdiri (terukur 755 px = 0,54×); kepala TIDAK
  mengecil; telapak MENAPAK + TERLIHAT (digambar terakhir, di atas
  sarung/gaun); tongkat Mbah Kamil ditancap di samping / ujung bertumpu
  tanah. Varian: `squat(tangan lutut)`, `squat(tangan tanah)`,
  `squat(periksa)`. Agus/Siti/dll BELUM punya baris tabel karakter —
  JANGAN mengarang baris untuk mereka (lihat §3).
- **Genggaman (`grip`)** — spesifikasi di §3 + kelompok S baru di §3.2 +
  rujukan §3.4: jari MELINGKAR, sumbu gagang lewat TENGAH TELAPAK, ibu
  jari berlawanan, benda TIDAK MELAYANG dan TIDAK MENEMBUS tangan.
  `grip1` (satu tangan): parang, golok, arit, obor, gayung, kendi,
  sapu lidi, tali (ujung), tongkat, petromak (dari atas).
  `grip2` (dua tangan): cangkul, kapak, linggis, gerobak dorong,
  garpu tanah. `jinjing`: ember, bakul, karung. Hantu TIDAK memakai grip;
  jenazah TIDAK memegang apa pun. Senter + tikar belum masuk kelompok S
  (tidak ada varian grip di patch v1.9).
- **Verifikasi v1.9:** frame uji benda + vegetasi + katalog, 0 piksel merah-darah.

**QC latar (cek per shot sebelum render penuh):** (1) bulan utuh, tidak
tertutup tajuk; (2) jendela menyala tidak tertutup daun/rumpun; (3) semua
pangkal menapak + bayangan kontak ada; (4) tidak ada yang melayang
(tali/kait/tiang terlihat); (5) pagar + jalan tidak memotong tokoh;
(6) kabut tidak menutupi wajah/TELL; (7) 0 piksel merah-darah.


## 3. Karakter — TABEL KARAKTER (PT)

Karakter skill ini mengikuti tabel di bawah (sistem `PT`: fungsi
`person(type, pose, o)`, potret `bustFront`, satu warna pengenal dan satu
aksen pucat per tokoh).

Aturan sistem (dipinjam dari skill siluet, berlaku untuk skill ini):

- **Tokoh baru WAJIB masuk tabel dulu sebelum digambar** — seperti tabel
  `PT` di skill siluet. Tulis baris lengkap (peran, motivasi/kelemahan,
  proporsi, kepala + penutup, pakaian + warna, ciri siluet pembeda, aksen
  pucat, warna pengenal, pose, rujukan frame). Tidak ada tokoh yang digambar
  tanpa baris tabel. Makhluk baru didaftarkan juga sebagai CREATURE dengan
  satu contoh gambar, lalu tabel ini diperbarui.
- **Satu warna pengenal per tokoh utama** — satu warna di tubuh tokoh utama
  yang SAMA di semua scene, supaya penonton mengenalinya dari jauh (aturan
  skill siluet). Rian = panel dada biru-abu; Ibu Rian = hijab pink/mauve;
  Mbah Kamil = pola kotak sarung. Tokoh sampingan tidak wajib punya warna
  pengenal.
- **Satu aksen pucat per tokoh** — tiap tokoh punya satu aksen pucat supaya
  bisa dibedakan dalam gelap (aturan skill siluet: kerudung nenek, bedong
  bayi, kain di leher).
- **Potret close-up (`bustFront`) hanya untuk momen kunci** — wajah diberi
  mata + senyum tipis saja (peniru) atau tetap gelap (manusia biasa). Untuk
  adegan menoleh pakai `headFlip` 0..1 dan `eye`. Wajah di wide shot nyaris
  tanpa fitur — emosi lewat postur.
- **Pose (`person()`)**: stand, sit, squat, crawl, lie; lengan lewat
  `armF`/`armB`; `step` 0..1 untuk langkah kaki saat berjalan; pose `kursi`
  untuk duduk di kursi (jenazah duduk, Rian berjaga).
- **Pose jongkok (`squat`) — geometri (terukur frame uji v1.9,
  `pose_jongkok_test.py`):** tinggi figur jongkok penuh ~50–60% tinggi
  berdiri (terukur 755 px = 0,54× tinggi berdiri Rian 1400 px; jongkok
  tanggung ~60%). Kepala TIDAK mengecil — oval 30×46 (skala berdiri) tetap;
  yang memendek adalah kaki + torso yang terlipat. Patokan sendi (lantai
  y=1700, skala referensi): pinggul rendah ~320 px di atas lantai; lutut
  terlipat ke depan/samping ~200 px di atas lantai, melebar ±130 px dari
  sumbu badan; betis PENDEK (~180 px, mata kaki → lutut); paha hampir
  horizontal (lutut → pinggul); torso condong ke depan (lean ~30–45 px);
  kepala menempel torso (kepala bawah tumpang tindih ~15 px dengan bahu —
  kepala TIDAK melayang di atas badan).
- **Aturan kaki berlaku penuh saat jongkok:**
  telapak kaki MENAPAK tanah dan TERLIHAT — digambar TERAKHIR, di atas
  sarung/gaun. Sarung menggembung menutupi lipatan kaki (pinggang → lutut
  melebar → hem di atas mata kaki, ~60 px di atas lantai) tapi ujung kaki
  tetap terlihat di bawah hem; tonjolan lutut tetap terbaca lewat kain.
  Hijab/gaun menjuntai ke tanah tanpa menutupi kaki (hem gaun juga berakhir
  ~60 px di atas lantai, telapak terlihat di bawahnya). Kepala + penutup
  kepala TIDAK berubah: peci tinggi Rian/Diki, peci datar Mbah Kamil/Pakde,
  hijab Ibu Rian — sama seperti saat berdiri.
- **Tongkat Mbah Kamil:** ditancapkan di samping (gagang ~35 px dari tangan
  yang bertumpu di lutut) ATAU digenggam dengan ujung bertumpu di tanah
  (varian `squat(tangan tanah)` sambil memegang tongkat). Tongkat TIDAK
  pernah melayang — ujung bawahnya selalu menyentuh tanah.
- **Gerakan masuk/keluar jongkok:** `squat(dur 1–1,5 dtk)`; berdiri dari
  jongkok `squat → stand (dur 1,5 dtk)` (sudah ada §3.2 baris 600).
  Varian: `squat(tangan lutut)` — kedua tangan bertumpu di lutut;
  `squat(tangan tanah)` — satu tangan di lutut, satu tangan bertumpu di
  tanah (memeriksa tanah / memegang benda di tanah). Jongkok BUKAN duduk:
  `sit` = bokong di tikar/kursi, `kneel` = lutut menapak lantai,
  `squat` = telapak menapak + lutut terlipat + bokong menggantung (tidak
  menyentuh lantai).
- **Genggaman (`grip`)**: cara tangan memegang benda — lihat spesifikasi
  "Genggaman (`grip`)" di bawah. Aturan umum: (1) jari-jari MELINGKAR
  menggenggam gagang — ruas jari tampak melengkung di depan gagang, bukan
  telapak datar menempel di sisi gagang; (2) sumbu gagang LEWAT TENGAH
  TELAPAK tangan — gagang tidak menempel di ujung jari dan tidak di
  pergelangan; (3) ujung gagang (pommel) boleh tampak sedikit di bawah
  kepalan, tapi gagang TIDAK MENEMBUS telapak ke samping dan bilah/mata
  benda TIDAK MENEMBUS tangan; (4) benda TIDAK MELAYANG — selalu ada
  kontak tangan–gagang di tiap frame (benda yang dilepas harus menapak
  tanah / digantung tali yang terlihat, bukan mengambang); (5) ibu jari
  di sisi BERLAWANAN dari jari lain — ibu jari tampak di sisi gagang
  yang berlawanan dengan ruas jari; (6) gagang kayu digenggam PENUH
  (seluruh telapak + 4 jari melingkar); pegangan kawat (ember) digenggam
  2–3 jari + telapak (kawat tipis, tidak perlu kepalan penuh); pegangan
  atas petromak digenggam DARI ATAS (telapak di atas busur pegangan,
  jari melengkung ke bawah).
  - **`grip1` — satu tangan (`armF` saja):** parang, golok, arit, obor,
    gayung, kendi (pegangan), sapu lidi, tali (ujung), tongkat, petromak
    (pegangan atas). Tangan depan (`armF`) di depan dada/perut, gagang
    tegak atau miring 20–30° dari vertikal; tangan lain bebas
    (menggantung / bertumpu / memegang benda kedua). Gagang parang
    (lebar 48, tinggi 192, 2 paku keling) dan golok (lebar 56, tinggi
    176, 2 paku keling) digenggam penuh di tengah gagang — kepalan di
    bawah guard/pelindung, bilah ke atas; gagang arit (lebar 40, tinggi
    156, 1 paku keling) digenggam penuh, bilah sabit ke atas-depan;
    obor (tongkat bambu lebar 18, tinggi 300) digenggam di tengah
    tongkat, api di atas tangan; gayung (gagang bambu miring, tebal 9)
    digenggam di gagang, mangkuk di bawah tangan; kendi digenggam di
    pegangan lengkung kanan (leher → badan), moncong menjauhi badan;
    sapu lidi (gagang bambu tebal 10, miring) digenggam di gagang di
    atas ikatan, helai lidi menapak tanah; petromak digenggam DARI ATAS
    di busur pegangan kecil di atas tudung (bukan di badan/tangki).
  - **`grip2` — dua tangan (`armF` + `armB`):** cangkul, kapak, linggis
    (saat mengayun/menancap), gerobak dorong (dua pegangan), garpu tanah
    (saat menancap). Tangan atas (`armF`) di ujung atas gagang, tangan
    bawah (`armB`) ~1/3 panjang gagang dari bawah (cangkul: gagang
    panjang lebar 26, tinggi 640; kapak: gagang lebar 30, tinggi 520,
    kepala kapak di atas kedua tangan; linggis: batang besi lebar 24,
    tinggi 600, ujung pahat di bawah); kedua kepalan menggenggam penuh
    dengan ibu jari berlawanan; saat mengayun, tangan atas menahan ujung
    gagang, tangan bawah yang mendorong. Gerobak dorong: satu tangan di
    tiap gagang belakang (dua pegangan), lengan lurus ke belakang.
  - **`jinjing` — membawa (`armF`, lengan menggantung):** ember
    (pegangan kawat di tangan), bakul/keranjang (di tangan, atau di atas
    kepala bila cocok), karung (dipikul di bahu / dijinjing di leher
    ikatan). Lengan menggantung lurus ke bawah di samping badan, benda
    di samping kaki (tidak di depan badan, tidak menutupi torso);
    ember: gagang busur kawat (puncak busur 62 di atas bibir) digenggam
    2–3 jari + telapak di puncak busur, badan ember menggantung di
    bawah tangan; bakul: dijinjing di bibir atas (jari melengkung di
    bibir anyaman) atau dijunjung di atas kepala (kedua tangan menahan
    alas bakul); karung: dipikul di bahu (tangan menahan leher ikatan
    tali di depan bahu) atau dijinjing di ikatan tali leher karung
    (lengan menggantung, karung di samping kaki).
  - **Yang TIDAK BOLEH:** tangan menempel datar di sisi gagang (telapak
    saja, tanpa ruas jari melengkung); benda menempel di tangan tapi
    gagangnya tidak lewat telapak (benda "ditempel"); benda melayang
    tanpa kontak tangan; gagang menembus telapak/badan; dua tangan
    memegang satu gagang pendek (parang/golok/arit = `grip1`, bukan
    `grip2`). Hantu (pocong, kuntilanak, peniru, perempuan putih)
    TIDAK memakai grip — tangan mereka terikat di dalam kafan /
    menjuntai (lihat §3.2 L); jenazah TIDAK memegang apa pun.
  - **Verifikasi di lembar kontak (§11):** ruas jari melengkung tampak
    di depan gagang; sumbu gagang lewat tengah telapak; ibu jari di
    sisi berlawanan; benda menyentuh tangan di tiap frame; tidak ada
    yang menembus atau melayang.
- **Angka dasar (diukur dari frame contoh):** siluet warna
  `#0d0805` (aturan skill siluet); figur dewasa ~7,5–8 kepala tingginya;
  kepala oval tegak kecil 30×46 pada tinggi figur ~700 px; torso kolom
  sempit (setengah lebar 34); kaki & lengan tipis panjang. Detail angka ada di tabel palet §2. (Figur pendek-gemuk dengan kepala lingkaran besar SALAH — harus tinggi-kurus.)
- **Rim light (teknik terbukti demo v2):** siluet digambar 2× — salinan
  amber digeser 3 px ke arah lampu DI BAWAH siluet gelap, jadi yang tampak
  hanya sabit tipis yang MENEMPEL di tepi (mustahil jadi garis lepas). Sisi
  bulan: salinan biru dingin samar digeser 2 px, alpha ~110.
- **Bentuk siluet (aturan gabungan — skill siluet + video contoh):** karakter
  digambar sebagai siluet hitam murni ala wayang (warna `#0d0805`): bentuk
  tokoh harus terbaca HANYA dari garis luarnya — uji wayang: isi figur
  dengan hitam pekat lalu perkecil; kalau masih dikenali tokohnya dari
  bentuk luar saja, siluetnya benar. Dipadukan dengan video contoh: siluet
  gelap tinggi-kurus + rim light tipis (amber sisi lampu, biru dingin sisi
  bulan) di malam indigo; badan tetap hitam datar, rim light hanya sabit
  tipis di tepi. Siluet hitam hanya terbaca bila latar tepat di belakangnya
  lebih terang — beri glow lampu di belakang tokoh + sorot bulan dari
  jendela; jangan letakkan tokoh di depan benda gelap (pintu, dinding)
  sewarna siluet. Figur PUTIH (jenazah, pocong, perempuan berbaju putih)
  kebalikannya: terbaca karena latar gelap — jangan letakkan di depan
  jendela terang. Gerak sedikit dan pelan, seperti wayang: kamera maju
  5–10%, api berkedip, satu gerakan lengan.
- **Aturan umum:** semua kaki manusia menapak lantai; jenazah duduk DI
  kursi; MAKHLUK boleh melayang pelan (pocong `float`, perempuan berbaju
  putih `float`) — aturan "tidak melayang" hanya untuk manusia; tidak ada
  yang menembus tiang/lantai; figur dewasa muat di ruangnya (kolong
  setinggi 399 px → figur maksimal ~370 px di sana).

| Tokoh | Peran | Motivasi / kelemahan | Proporsi | Kepala + penutup kepala | Pakaian + warna | Ciri siluet pembeda | Bentuk siluet | Aksen pucat | Warna pengenal | Pose |
|---|---|---|---|---|---|---|---|---|---|
| Rian | Pemuda, tokoh utama | Menjaga jenazah kakeknya semalaman (bakti + janji pada ibu) / penakut tapi gengsi — pergi sebentar membuat kopi sehingga jenazah ditinggal sendiri | ~7,5–8 kepala; tinggi ~700 px; kepala oval tegak 30×46; torso kolom setengah lebar 34; kaki & lengan tipis panjang | Peci TINGGI agak meruncing, atap datar, gelap, pita tipis lebih terang di dekat atas; wajah di wide shot gelap tanpa fitur (wajah close-up Rian tidak pernah tampak sendiri di contoh — wajah yang tampak di f-12 adalah peniru yang memakai wajah Rian); leher tipis gelap | Baju gelap + panel dada biru-abu terang; celana gelap; kadang kerah terang | Peci tinggi + panel dada terang | Kolom ramping tinggi-kurus; peci kotak atap datar di atas kepala oval — bila diisi hitam pekat, terbaca sebagai 'pemuda berpeci' dari garis luarnya saja | Wajah pucat (close-up) / panel dada terang (wide) | Panel dada biru-abu (MOON_RIM) | stand, sit (berjaga membungkuk, tangan merapat), kneel, squat (tangan tanah — memeriksa tanah di dekat pohon; tangan lutut — mengintip dari balik rumpun; menggenggam parang, grip1), walk (step 0..1), gesturing, phone (ponsel menyala biru di telinga) |
| Ibu Rian | Ibu, tokoh utama | Melindungi anak + menghormati jenazah / panik — bertindak sebelum berpikir (membuka kafan, mendekat) | ~7 kepala; tinggi ~640 px; kepala oval kecil; torso ramping; gaun sampai lantai | Hijab pink/mauve: tudung BULAT menutup kepala + juntai-V lembut jatuh ke dada (depan) dan menjuntai ke punggung (belakang); wajah gelap tanpa fitur | Gaun gelap ramping sampai lantai; hijab pink/mauve (HIJAB) | Hijab pink + juntai-V | Lonceng ramping: tudung bulat + juntai-V ke dada membentuk segitiga di depan; gaun lurus sampai lantai; tangan di pinggul mematahkan kolom dengan segitiga di pinggang | Hijab pink (satu-satunya warna terang di tubuhnya) | HIJAB pink/mauve — sama di semua scene | stand (satu tangan di pinggul — pose khas), arms raised (panik), kneel (memeluk/merapat), sit (duduk di lantai), squat (tangan lutut — memeriksa tanah di halaman; gaun menjuntai, telapak tetap terlihat), phone (ponsel di telinga), cooking (dapur) |
| Mbah Kamil | Sesepuh kampung | Menjaga kampung dari pantangan + menolong keluarga / datang terlambat — tiba saat teror sudah terjadi | LEBIH PENDEK dari Rian (~6,5 kepala); sedikit membungkuk; tinggi ~600 px | Peci datar gelap (lebih rendah dari peci Rian); wajah gelap tanpa fitur | Baju gelap + SARUNG KOTAK-KOTAK (gelap dengan garis kotak lebih terang, SARUNG_L); tongkat kayu | Sarung kotak-kotak + tongkat | Kolom lebih pendek dan membungkuk; tongkat = garis vertikal tipis di samping badan; sarung membentuk trapesium lebar di bawah | Garis kotak sarung | Pola kotak sarung | walk (pelan, membungkuk, bertumpu tongkat), stand (tangan bertumpu di gagang tongkat, grip1), squat (tangan lutut, tongkat ditancap di samping — memeriksa tanah / menandai pantangan; sarung menggembung, telapak tetap terlihat) |
| Pakde | Paman, tokoh sampingan (templat kerabat laki-laki tua) | Menenangkan + memberi penjelasan / mudah percaya pada peniru | ~7 kepala; tinggi ~660 px; sedikit membungkuk | Peci datar gelap; wajah gelap tanpa fitur | Baju gelap + sarung gelap polos (keputusan desain: polos, supaya tidak tertukar dengan sarung kotak Mbah Kamil) | Gestur tangan terulur saat berbicara | Kolom seperti Rian tapi lebih pendek; satu lengan terulur ke depan mematahkan simetri kolom — gestur itulah yang dibaca dari jauh | — (dibedakan lewat gestur + konteks) | — (tokoh sampingan) | stand, gesturing (tangan terulur), squat (tangan lutut — ikut memeriksa tanah bersama Mbah Kamil; tangan tanah bila menunjuk sesuatu di tanah) |
| Jenazah berkafan | Mayit kakek Rian; gambar ikonik serial | — (mayit; digerakkan cerita, bukan kehendak) | Berbaring: kapsul putih w=520 h=110; kepala = tonjolan lembut SELEBAR kapsul dengan tumpang tindih besar (bukan bola terpisah). Duduk: torso setengah lebar 78; kepala kecil menyatu ke bahu; bahu lebar membulat | Kepala terbungkus kain kafan putih utuh; simpul TELL = PITA kecil DI ATAS kepala (dua loop + simpul tengah, abu-abu redup, agak miring ke kiri); jahitan putus-putus di belakang kepala; lipatan garis vertikal melengkung lembut | Kain kafan putih utuh (SHROUD; bayangan SHROUD_SH); ikatan tali kafan di BADAN, bukan di kepala; berpendar putih di kegelapan (glow lembut) | Pita di atas kepala + bentuk kapsul putih yang berpendar | Berbaring: kapsul panjang horizontal (bukan siluet hitam — satu-satunya bentuk putih besar). Duduk: massa putih membulat lebar dengan pita dua loop di atas — pita itulah yang dibaca dari belakang | Seluruh kain kafan (putih) — satu-satunya benda putih besar di scene gelap | SHROUD putih | lie (berbaring di tikar/tandu bambu), sit (DUDUK TEGAK di kursi kayu, dilihat dari belakang — gambar ikonik), hand (tangan pucat keluar dari kafan, jari terbuka — momen kunci) |
| Pocong | Makhluk fiksi (CREATURE) | — (makhluk; fungsinya: wujud akhir yang menakutkan) | Berdiri tegak, tinggi ~700 px; badan meruncing ke bawah (menyempit ke titik di kaki) | Wajah pucat hijau-abu, dibingkai tudung kain bundar; mata celah gelap setengah tertutup menunduk; hidung garis gelap sederhana; mulut garis lurus datar agak menurun — ekspresi kosong/mati | Kain kafan KOTOR putih kusam: TEKSTUR ANYAMAN KOTAK (grid halus bersilangan) + pita lilit diagonal lebih terang + noda gelap tersebar | Anyaman kotak + pita lilit diagonal + wajah pucat berbingkai bundar | Kolom tegak meruncing ke titik di kaki; tudung kain bundar membingkai wajah; pita lilit diagonal mematahkan kolom — terbaca sebagai 'pocong' dari garis luarnya saja | Wajah pucat hijau-abu | Kain kusam putih (beda dari SHROUD putih bersih jenazah — kusam + bernoda) | stand (tegak frontal), float (melayang pelan) |
| Peniru | Makhluk fiksi (CREATURE); wujud yang menggantikan Rian; twist serial | Menyalin korban untuk mengambil hidupnya / hanya bisa dikenali dari senyumnya | SAMA PERSIS dengan Rian (~7,5–8 kepala, ~700 px) — peniru menyalin korban | Peci tinggi + pita tipis terang (sama dengan Rian); wajah close-up pucat abu-abu-biru profil: satu mata celah + titik, hidung profil, bibir SENYUM TIPIS (garis tipis agak terangkat) — senyum inilah TELL-nya; leher tipis gelap | SAMA dengan Rian (baju gelap + panel dada biru-abu terang) | TIDAK ADA di wide shot (sengaja identik) — pembedanya hanya di close-up: senyum tipis + mata celah | IDENTIK dengan Rian (sengaja) — kolom, peci, panel dada sama persis; tidak ada perbedaan siluet di wide shot | Wajah pucat (close-up) | Sama dengan Rian (sengaja — penonton tidak boleh membedakan dari jauh) | stand, sit, gesturing; close-up: senyum tipis; menutupi wajah dengan tangan (saat ketahuan) |
| Perempuan berbaju putih | Makhluk fiksi (CREATURE); sosok perempuan berbaju putih, tidak dinamai | — (makhluk; fungsinya: penampakan di luar rumah) | Tinggi-kurus ~7 kepala; rambut panjang sampai tanah | Rambut panjang gelap sampai tanah; wajah pucat bila close-up, tanpa fitur di wide shot | Gaun putih panjang tertutup (tidak menampilkan aurat) | Rambut panjang sampai tanah + gaun putih | Kolom putih tinggi-kurus; rambut panjang jatuh lurus di kedua sisi badan sampai tanah — dua garis vertikal panjang itulah yang dibaca dari jauh | Gaun putih | Putih gaun | stand, float (melayang pelan) |

**Verifikasi tabel (wajib):** tiap baris tabel harus bisa dicocokkan ke gambar referensinya — bandingkan berdampingan sebelum episode digambar (§11 ronde 1 memeriksa wajah/tangan/TELL per zona). Bila satu baris tidak cocok dengan referensinya, perbaiki tabelnya dulu, bukan gambarnya.
### 3.1 Aturan tambahan setelah v1.1 (berlaku untuk KEDUA skill)

Aturan tambahan berikut berlaku untuk KEDUA skill (portrait + landscape).

- **ATURAN KAKI:** SEMUA karakter harus punya
  kaki yang terlihat dan menapak lantai. Pocong dan jenazah kakinya tetap
  ada, tapi terbungkus kain kafan dan diikat seperti ikatan atas. Kuyang dan
  banaspati adalah pengecualian — kepala melayang menurut cerita rakyat,
  memang tidak berkaki.
- **ANATOMI POCONG:** pocong itu RAMPING,
  bukan berisi, dan TIDAK segiempat — badan langsing meruncing lembut dari
  bahu ke bawah, bukan kolom lebar/kotak. LIMA ikatan: (1) atas kepala,
  (2) leher, (3) tangan atau perut, (4) lutut/dengkul, (5) bawah kaki.
  Semuanya simpul ikatan yang terlihat jelas.
- **JENAZAH vs POCONG:** jenazah
  harus JELAS BERBEDA dari pocong dalam pose —
  jenazah duduk di kursi kayu yang terlihat / berbaring di tandu, kafan
  datar (bukan mengerucut), ADA ikatan pita + jahitan putus-putus, tangan
  pucat keluar dari kafan. Ikatan jenazah dibuat MIRIP pocong (simpul yang
  sama gayanya) — mirip dalam ikatan, beda dalam pose. Gambar jenazah dan pocong dari contoh yang sama, lalu verifikasi dengan overlay.
- **PENIRU BUKAN BIRU:** peniru TIDAK berwarna
  biru — wujudnya identik dengan tokoh yang ditiru, perbedaannya HANYA TELL
  yang halus (senyum tipis terangkat, satu mata celah + titik). Jangan
  memberi peniru warna/bentuk yang membedakannya di wide shot.
- **GERAKAN KARAKTER, BUKAN KAMERA:** yang
  bergerak adalah KARAKTERNYA (goyangan pelan, napas, ayunan), bukan
  kameranya — jangan memakai zoom/pan kamera sebagai pengganti gerakan
  tokoh. Pan lateral pelan (§2) hanya untuk mengikuti tokoh yang berjalan,
  bukan untuk menghidupkan gambar diam.

### 3.2 Kosakata Gerakan (v1.5)

Kosakata ini adalah DAFTAR gerakan yang BOLEH dipakai — bukan daftar yang
HARUS dipakai semua. Filosofi skill TIDAK berubah: gerakan di tiap scene
tetap SEDIKIT dan PELAN seperti wayang, SATU gerakan jelas per ketukan,
dikunci ke kalimat narasi, dan yang bergerak adalah KARAKTERNYA, bukan
kameranya. Kosakata yang lengkap justru
supaya tiap serial bisa memilih gerakan yang TEPAT untuk ceritanya, bukan
memakai gerakan yang sama di semua serial.

**Aturan pemilihan per serial:**
- Gerakan dikelompokkan per JENIS MOMEN/serial — tiap gerakan diberi catatan
  "cocok untuk serial seperti apa" (serial pocong butuh gerakan merangkak /
  terikat, serial kuntilanak butuh melayang / muncul dari gelap, serial
  peniru butuh gerakan menyalin korban, serial rumah butuh membuka pintu /
  jendela). Pilih gerakan yang sesuai cerita serial itu.
- Tiap serial BOLEH menambah gerakan baru yang belum ada di kosakata ini —
  asal dicatat di lembar serial itu (naskah.md: nama gerakan + parameter +
  momennya) dan tetap mengikuti filosofi di atas. Bila gerakan baru itu
  dipakai lagi di serial berikut, kosakata di skill diperbarui pada revisi
  berikutnya.
- Gerakan TIDAK dikunci ke satu tokoh saja — gerakan yang sama boleh dipakai
  tokoh berbeda dengan penyesuaian (berjalan pelan untuk Mbah Kamil yang
  bertongkat TIDAK SAMA gambarnya dengan berjalan pelan untuk pocong yang
  melayang, tapi keduanya memakai entri "berjalan pelan" yang sama).
- Contoh kalimat narasi di bawah ini bervariasi antar serial (jenazah,
  pocong, kuntilanak, peniru, sumur, rumah tua, dapur) — jangan semua
  gerakan dicontohkan dari satu serial saja.
- Parameter ditulis seperti fungsi `person()`: `step` 0..1 = fase langkah
  kaki, `headFlip` 0..1 = kepala menoleh, `armF`/`armB` = lengan depan /
  belakang, `lean` = membungkuk, `eye` = ekspresi mata, `dur` = durasi
  gerakan dalam detik, `amp` = amplitudo dalam px. Angka-angka ini panduan
  awal — ukur ulang di lembar kontak bila terlihat salah (§11).

**Tanda pemakai:** `[M]` = hanya manusia; `[H]` = hanya hantu; `[M+H]` = manusia dan hantu. Dalam versi gratis ini, kelompok A–H dipakai manusia, kelompok L khusus hantu, kelompok S (genggaman) hanya manusia. Kelompok I–K, M, N–R (lari lengkap, interaksi benda, ibadah, gerakan kelompok, duduk-berdiri lanjutan, dan gerakan tambahan tangan/kaki/berbaring) tidak termasuk dalam versi gratis ini — kosakata lengkap 107 gerakan ada di versi lengkap di Agensi.io.

#### A. Berjalan

| Gerakan | Parameter | Cocok untuk serial | Contoh kalimat narasi |
|---|---|---|---|
| Berjalan pelan masuk | `walk(step 0..1, dur 2–3 dtk)` | Serial rumah — tokoh masuk ruangan gelap | "Rian melangkah pelan ke ruang tengah." |
| Berjalan melintasi frame | `walk(step 0..1, dur 3–4 dtk, arah kiri→kanan)` | Serial eksterior/kampung | "Mbah Kamil berjalan pelan di jalan tanah depan rumah." |
| Langkah terseret | `walk(step 0..0,4, dur 4 dtk)` | Serial pocong — kaki terikat | "Langkahnya terseret, seperti kaki yang lupa caranya berjalan." |
| Berhenti mendadak | `walk → stand (dur 0,5 dtk)` | Semua serial — mendengar suara | "Ia berhenti. Di ujung lorong, ada yang berdiri." |
| Berjalan mundur | `walk(mundur, step 0..1)` | Serial peniru — tokoh ketakutan | "Rian mundur selangkah. Yang di depannya tersenyum." |
| Berjalan pelan bertongkat | `walk(step 0..1, tongkat, lean)` | Serial sesepuh — Mbah Kamil | "Mbah Kamil datang pelan, tongkatnya mengetuk tanah." |

#### B. Gerakan tangan

| Gerakan | Parameter | Cocok untuk serial | Contoh kalimat narasi |
|---|---|---|---|
| Mengulur tangan | `armF(ulur, dur 1,5 dtk)` | Semua serial — mencapai sesuatu | "Tangannya terulur ke arah pintu yang terbuka." |
| Menunjuk | `armF(tunjuk, dur 1 dtk)` | Serial peniru — tuduhan | "Jari Ibu Rian menunjuk ke kursi itu." |
| Memegang | `armF(genggam)` | Serial rumah — memegang lengan/gagang | "Rian memegang lengan ibunya erat-erat." |
| Membuka pintu | `armF(gagang, dorong/tarik, dur 2 dtk)` | Serial rumah — pintu | "Tangannya memegang gagang pintu, lalu mendorongnya pelan." |
| Mengintip dari balik pintu | `armF(pegang pintu) + headFlip` | Serial rumah | "Dari balik pintu, Rian mengintip ke ruang tengah." |
| Mengetuk pintu | `armF(ketuk ×3, dur 1,5 dtk)` | Serial rumah — tamu | "Tiga ketukan. Pelan. Dari luar." |
| Menutupi wajah | `armF(tutup wajah, dur 1 dtk)` | Serial peniru ketahuan | "Ia menutupi wajahnya dengan kedua tangan." |
| Merapat (tangan merapat) | `armF(rapat)` | Serial jenazah — berjaga | "Rian duduk berjaga, tangannya merapat." |
| Mengangkat tangan | `armF(angkat, dur 1 dtk)` | Semua serial — panik | "Kedua tangan Ibu Rian terangkat." |
| Menyalakan lampu minyak | `armF(nyala, dur 1,5 dtk)` | Serial rumah | "Rian menyalakan lampu minyak di meja." |
| Meniup lampu | `armF(tiup, dur 1 dtk)` | Serial rumah | "Ia meniup lampu itu. Ruangan jadi gelap." |
| Membuka jendela | `armF(dorong jendela, dur 2 dtk)` | Serial kuntilanak — dari luar | "Jendela dibuka. Angin malam masuk." |

#### C. Gerakan kaki

| Gerakan | Parameter | Cocok untuk serial | Contoh kalimat narasi |
|---|---|---|---|
| Melangkah | `step 0..1` | Semua serial | "Ia melangkah ke depan sumur itu." |
| Tersandung | `step → stumble (dur 0,5 dtk)` | Serial lari/eksterior | "Ia tersandung batu di jalan tanah." |
| Menapak tanpa suara | `step(0..1, pelan, dur 3 dtk)` | Serial peniru — menyelinap | "Langkahnya tidak bersuara sama sekali." |
| Berdiri bertumpu tongkat | `stand(tongkat, lean)` | Serial sesepuh | "Mbah Kamil berdiri, bertumpu pada tongkatnya." |

#### D. Gerakan kepala

| Gerakan | Parameter | Cocok untuk serial | Contoh kalimat narasi |
|---|---|---|---|
| Menoleh | `headFlip 0..1` | Semua serial | "Rian menoleh ke arah jendela." |
| Mengangguk | `head(angguk, dur 1 dtk)` | Serial sesepuh — setuju | "Mbah Kamil mengangguk pelan." |
| Menggeleng | `head(geleng, dur 1,5 dtk)` | Serial peniru — menolak | "Ia menggeleng. Bukan. Itu bukan Rian." |
| Menunduk | `head(tunduk)` | Serial jenazah — duka | "Rian menunduk di samping tandu." |
| Mendongak | `head(dongak, dur 1,5 dtk)` | Serial kuntilanak — ke atas | "Ia mendongak ke atap yang gelap." |
| Menoleh perlahan ke arah suara | `headFlip(pelan, dur 2 dtk)` | Semua serial | "Kepalanya menoleh perlahan ke arah suara itu." |

#### E. Gerakan badan

| Gerakan | Parameter | Cocok untuk serial | Contoh kalimat narasi |
|---|---|---|---|
| Membungkuk | `lean` | Serial sesepuh/jenazah — berjaga | "Rian membungkuk menjaga jenazah." |
| Berbalik badan | `turn(180°, dur 1,5 dtk)` | Serial peniru | "Ia berbalik. Di belakangnya, tidak ada siapa-siapa." |
| Bersandar | `lean(dinding)` | Serial rumah — lelah/takut | "Ibu Rian bersandar di dinding, napasnya berat." |
| Membeku | `freeze(dur 1–2 dtk)` | Semua serial — ketakutan | "Ia membeku. Tidak bergerak sama sekali." |
| Menegakkan badan | `lean → 0 (dur 1,5 dtk)` | Serial sesepuh — waspada | "Mbah Kamil menegakkan badannya." |
| Merunduk | `lean(dalam, dur 1 dtk)` | Serial rumah — bersembunyi | "Ia merunduk di balik bangku bambu." |

#### F. Ekspresi wajah

| Gerakan | Parameter | Cocok untuk serial | Contoh kalimat narasi |
|---|---|---|---|
| Mata melotot | `eye(melotot)` | Serial peniru — kaget | "Matanya melotot. Itu bukan wajah Rian." |
| Senyum tipis | `eye + mulut(senyum tipis)` | Serial peniru — TELL | "Bibirnya tersenyum tipis." |
| Mulut terbuka | `mulut(terbuka, dur 1 dtk)` | Semua serial — kaget | "Mulutnya terbuka, tapi tidak ada suara." |
| Mata celah | `eye(celah)` | Serial pocong/peniru | "Matanya tinggal celah gelap." |
| Mata menunduk | `eye(tunduk)` | Serial jenazah — duka | "Matanya menunduk ke lantai." |

#### G. Napas dan gemetar

| Gerakan | Parameter | Cocok untuk serial | Contoh kalimat narasi |
|---|---|---|---|
| Napas berat | `napas(berat, bahu naik-turun)` | Serial rumah — panik | "Napas Ibu Rian berat." |
| Napas tertahan | `napas(tahan, dur 2 dtk)` | Semua serial — hening | "Ia menahan napas. Hening." |
| Bahu naik-turun | `bahu(naik-turun, amp 4 px)` | Serial takut | "Bahunya naik-turun mengikuti napasnya." |
| Gemetar ketakutan | `gemetar(amp 2–3 px)` | Semua serial | "Tangannya gemetar memegang cangkir." |

#### H. Transisi duduk-berdiri

| Gerakan | Parameter | Cocok untuk serial | Contoh kalimat narasi |
|---|---|---|---|
| Bangun dari duduk | `sit → stand (dur 2 dtk)` | Serial jenazah | "Rian bangun dari duduknya di tikar." |
| Jatuh terduduk | `stand → sit (dur 1 dtk)` | Semua serial — lemas | "Kakinya lemas. Ia jatuh terduduk." |
| Berlutut | `kneel (dur 1,5 dtk)` | Serial jenazah — memeluk | "Ibu Rian berlutut memeluk anaknya." |
| Berjongkok | `squat(tangan lutut / tangan tanah, dur 1–1,5 dtk)` [M] | Serial sumur — mengintip; serial pohon pisang — memeriksa tanah | "Rian berjongkok di tepi sumur." |
| Berjongkok memeriksa tanah | `squat(periksa, dur 1,5 dtk)` [M] | Serial pohon pisang — tokoh memeriksa tanah di dekat pohon pisang | "Tokoh berjongkok di dekat pohon pisang, tangannya menyentuh tanah." |
| Berjongkok tangan bertumpu di tanah | `squat(tangan tanah, dur 1,5 dtk)` [M] | Serial pohon pisang/sumur — menahan badan sambil mengintip ke bawah | "Satu tangannya bertumpu di tanah. Di bawah sana, ada yang bergerak." |
| Bersembunyi di balik pintu/tiang | `squat + lean(tiang)` | Serial rumah | "Ia bersembunyi di balik pintu." |

#### L. Gerakan hantu

| Gerakan | Parameter | Cocok untuk serial | Contoh kalimat narasi |
|---|---|---|---|
| Muncul dari gelap | `fade-in (dur 2–3 dtk)` | Serial kuntilanak | "Dari gelap, sosok putih itu muncul." |
| Menghilang perlahan | `fade-out (dur 2–3 dtk)` | Serial kuntilanak/peniru | "Sosok itu menghilang perlahan." |
| Melayang mendekat | `float(mendekat, dur 3 dtk)` | Serial kuntilanak/pocong | "Sosok itu melayang mendekat." |
| Melayang pelan | `float(amp 6 px, dur 3 dtk)` | Serial pocong/perempuan putih | "Pocong itu melayang pelan di lorong." |
| Kepala menoleh perlahan | `headFlip(pelan, dur 2–3 dtk)` | Serial hantu — ke arah suara | "Kepalanya menoleh perlahan ke arah suara itu." |
| Kain kafan berkibar | `kain(kibar, amp 4 px)` | Serial pocong | "Kain kafannya berkibar pelan." |
| Bayangan bergerak sendiri | `bayangan(geser, dur 2 dtk)` | Serial peniru/rumah | "Bayangannya bergerak sendiri, tanpa tubuh." |
| Menyalin gerakan korban | `salin(gerak Rian)` | Serial peniru — TELL | "Ia berjalan persis seperti Rian berjalan." |
| Tangan muncul dari kafan | `armF(muncul, dur 2 dtk)` | Serial jenazah — momen kunci | "Tangan pucat itu muncul dari dalam kafan." |

#### S. Genggaman (grip)

Kelompok ini memakai spesifikasi "Genggaman (`grip`)" di §3 (jari
melingkar, gagang di tengah telapak, ibu jari berlawanan, tidak ada yang
melayang/menembus). Tanda pemakai sama seperti kelompok lain:
`[M]` = hanya manusia. Hantu TIDAK memakai grip (§3.2 L berlaku untuk
mereka); jenazah TIDAK memegang apa pun.

| Gerakan | Parameter | Cocok untuk serial | Contoh kalimat narasi |
|---|---|---|---|
| Menggenggam parang | `armF(genggam parang, grip1)` | Serial pohon pisang [M] | "Tokoh menggenggam parang erat." |
| Menggenggam cangkul dua tangan | `armF(genggam cangkul, grip2) + armB(genggam cangkul, grip2)` | Serial kampung/eksterior — menggali/menancap [M] | "Ia menggenggam cangkul dengan kedua tangan." |
| Menjinjing ember | `armF(jinjing ember)` | Serial rumah/sumur — membawa air [M] | "Ia menjinjing ember berisi air." |
| Membawa petromak | `armF(genggam petromak, grip1)` | Serial rumah — malam, cahaya berpindah [M] | "Tangannya menggenggam pegangan petromak." |
| Berjongkok menggenggam parang | `squat + armF(genggam parang, grip1)` | Serial pohon pisang [M] | "Tokoh berjongkok, parang tergenggam erat di tangannya." |

> **Catatan versi gratis:** kosakata di atas memuat 64 dari 107 gerakan (kelompok A–H, L, S). Kelompok I–K, M, N–R ada di versi lengkap.

Bila satu gerakan tidak ada di kosakata ini, tambahkan ke lembar serial
(naskah.md) dengan format yang sama — nama, parameter, cocok untuk serial
seperti apa, contoh kalimat narasi — lalu lanjutkan; kosakata di skill
diperbarui pada revisi berikutnya bila gerakan itu dipakai lagi.


### 3.4 Gerakan Kaki & Tangan yang Realistis (v1.5)

Kaki dan tangan tiap karakter harus bergerak LEBIH REALISTIS — kecuali yang terbang (kuyang + banaspati, dikecualikan di bawah). Bagian ini TIDAK menambah jumlah gerakan — ia menjelaskan CARA menggambar gerakan kaki dan tangan yang sudah ada di §3.2 supaya anatominya benar. Filosofi tetap: sedikit, pelan, wayang-like, satu
gerakan per ketukan, terkunci ke narasi. Realistis di sini berarti anatomi
geraknya benar, bukan geraknya lebih banyak.

**Aturan umum (berlaku untuk semua gerakan kaki dan tangan):**
- Kaki yang menapak HARUS menapak lantai — tidak melayang, tidak meluncur.
  Saat badan maju, kaki tumpu diam di tanah dan kaki ayun yang bergerak
  (telapak tumpu dijaga di lantai oleh geometri, badan bergeser).
- Tangan dan kaki tidak pernah menembus badan, benda, atau lantai.
- Satu gerakan per ketukan: kaki bergerak ATAU tangan bergerak dalam satu
  ketukan narasi — kecuali gerakan yang memang berpasangan (berjalan: kaki +
  ayunan tangan; berlari: kaki + ayunan tangan).
- Semua angka di bawah ini panduan awal untuk figur ~700 px — ukur ulang di lembar kontak bila terlihat salah
  (§11).

**Siklus berjalan (dipakai semua gerakan jalan §3.2 A dan C):**
- Satu langkah penuh (`step` 0..1) = 4 fase: (1) tumit tumpu menyentuh
  lantai, (2) telapak datar menapak penuh, (3) jinjit mendorong badan maju,
  (4) kaki ayun lewat di samping kaki tumpu.
- Lutut menekuk saat kaki ayun melewati kaki tumpu (tekuk ~15–20 px pada
  figur 700 px); telapak kaki ayun terangkat dari lantai saat mengayun
  (jinjit ~10–15 px); badan turun sedikit (bob ~3 px) saat kaki tumpu lurus.
- Ayunan tangan BERLAWANAN dengan kaki: kaki kiri maju → tangan kanan
  mengayun ke depan; kaki kanan maju → tangan kiri mengayun ke depan.
  Tangan berayun dari bahu, siku sedikit menekuk, amplitudo ayunan tangan
  ~1/2 panjang langkah kaki. Tangan yang memegang sesuatu (tongkat, cangkir,
  tangan anak) TIDAK mengayun — ia memegang.
- Durasi: satu langkah 0,8–1,2 dtk untuk jalan pelan; 0,6–0,8 dtk untuk
  jalan biasa. Jangan lebih cepat — ini horor, bukan kejar-kejaran.

**Variasi berjalan per tipe karakter:**
- Anak kecil: langkah pendek (1/2 panjang langkah
  dewasa), ayunan tangan lebih cepat mengikuti langkah, badan lebih tegak,
  kaki terangkat lebih tinggi saat mengayun.
- Orang tua bertongkat (Mbah Kamil): langkah pelan (dur 1,2–1,5 dtk per
  langkah), tongkat maju bersama kaki yang berlawanan (tongkat + kaki kiri,
  lalu kaki kanan), menapak ke tanah SEBELUM kaki menapak; badan sedikit
  membungkuk (lean); tangan yang memegang tongkat tidak mengayun.
- Perempuan bergaun: kaki hanya terlihat sedikit di
  bawah gaun saat melangkah — telapak muncul dari balik gaun bergantian
  kiri-kanan; gaun bergoyang pelan mengikuti langkah (amp 2–3 px); tangan
  merapat atau memegang ujung gaun saat berjalan cepat.
- Hantu berkain (pocong): TIDAK berjalan — melompat. Saat di udara kain
  mengembang sedikit, saat mendarat badan memipih (sy 0,94); tangan TIDAK mengayun (terikat di dalam kafan); kaki tidak terlihat
  (terbungkus kafan, terikat).
- Hantu perempuan melayang (kuntilanak, sundel bolong, perempuan putih, wewe
  gombel): kaki TIDAK menapak lantai — gaun sampai lantai, figur melayang
  4–6 px di atas lantai; geraknya melayang maju dalam denyut (bukan langkah);
  tangan menjuntai atau terulur pelan, tidak mengayun seperti berjalan.
- Peniru: memakai siklus berjalan tokoh yang ditirunya persis (TELL-nya ada
  di wajah, bukan di langkah).

**Siklus lari (dipakai gerakan lari §3.2 I dan O):**
- Ada fase kedua kaki lepas dari tanah bersamaan (fase melayang); lutut
  menekuk lebih dalam daripada berjalan; badan condong ke depan (lean
  ~10–15°); kepala tetap tegak menatap arah lari.
- Ayunan tangan LEBIH BESAR daripada berjalan: siku menekuk ~90°, ayunan
  depan-belakang penuh, seirama dengan langkah (tangan berlawanan dengan
  kaki, sama seperti berjalan).
- Durasi: satu langkah 0,4–0,6 dtk. Lari panik: ayunan tangan lebih liar
  tapi tetap terkendali (tidak kartun berlebihan), panjang langkah tidak
  beraturan (bervariasi ±20%), badan condong lebih dalam.
- Saat berhenti mendadak dari lari: satu langkah pengereman (kaki depan
  menapak kuat, badan condong ke belakang sebentar, dur 0,5 dtk), lalu
  berdiri.

**Duduk dan berdiri dari duduk (dipakai gerakan §3.2 H dan N):**
- Duduk dari berdiri: badan turun perlahan (dur 1,5 dtk), lutut menekuk
  ~90°, telapak tetap menapak lantai sampai badan sampai di kursi/tikar;
  tangan boleh menahan ke kursi/tikar sebagai tumpuan; punggung tegak atau
  sedikit membungkuk.
- Duduk bersila: kedua kaki menyilang di atas tikar, telapak tidak menapak
  lantai; tangan di pangkuan atau memegang cangkir; punggung tegak.
- Duduk di kursi: paha sejajar lantai, telapak menapak lantai, punggung
  bersandar atau tegak; tangan bertumpu di paha/lutut atau merapat di
  pangkuan.
- Berdiri dari duduk: tangan menekan paha/kursi sebagai tumpuan, badan naik
  perlahan (dur 2 dtk), lutut lurus terakhir; orang tua memakai tongkat
  sebagai tumpuan tambahan (tongkat menapak dulu, baru badan naik).
- Berlutut: satu lutut menapak lantai, lutut lain menekuk 90° dengan telapak
  menapak; tangan boleh bertumpu di lutut yang terangkat.

**Tangan (berlaku untuk semua gerakan tangan §3.2 B, J, P):**
- Jari digambar sesuai fungsinya: saat memegang, jari melingkung di benda
  (bukan telapak datar menempel); saat menunjuk, telunjuk lurus dan jari
  lain menggenggam; saat melambai, telapak terbuka dan pergelangan yang
  bergerak (bukan seluruh lengan kaku); saat menutup mulut/wajah, jari
  merapat, telapak menempel.
- Tangan yang memegang tongkat: genggaman di gagang, ibu jari di sisi
  berlawanan dari jari lain; tangan tidak meluncur di sepanjang gagang saat
  berjalan.
- Tangan yang menggenggam BENDA (`grip1` / `grip2` / `jinjing`, kelompok
  §3.2 S): jari melingkar di gagang, sumbu gagang lewat tengah telapak,
  ibu jari berlawanan — spesifikasi lengkap di "Genggaman (`grip`)" §3;
  gagang kayu digenggam penuh, pegangan kawat 2–3 jari + telapak,
  pegangan atas petromak digenggam dari atas.
- Tangan yang menggenggam tangan tokoh lain: kedua telapak bersentuhan, jari
  saling mengunci pelan — bukan dua telapak menumpuk.
- Gemetar (takut): tangan bergetar amp 2–3 px — getaran di pergelangan dan
  jari, bukan seluruh lengan bergoyang.

**Yang DIKECUALIKAN:**
- Kuyang dan banaspati TIDAK memakai spesifikasi kaki/tangan ini — mereka
  terbang (kepala melayang, tanpa kaki dan tanpa tangan). Gerakannya tetap melayang seperti di §3.2 L.
  Jangan menggambar kaki atau tangan untuk keduanya, dan jangan memaksa
  mereka "berjalan".
- Jenazah duduk juga tidak berjalan — ia bergeser bersama kursinya; kakinya terbungkus kafan dan tetap menapak lantai depan kursi.

**Verifikasi di lembar kontak (§11):** kaki tumpu di lantai pada tiap frame
langkah; lutut menekuk saat kaki ayun; tangan berlawanan dengan kaki saat
berjalan/berlari; jari melingkung saat memegang; tidak ada tangan/kaki yang
menembus benda; kuyang dan banaspati tetap tanpa kaki/tangan.

### 3.3 DNA Karakter — Konsistensi Antar Part (v1.4)

Satu tokoh harus tetap tokoh yang sama dari Part 1 sampai TAMAT — wajah,
tubuh, suara, dan warna pengenalnya tidak boleh berubah diam-diam antar
part. DNA karakter adalah kunci identitasnya: diukur dari contoh, digambar
ulang dengan kontur dan proporsi yang sama, lalu dicek dengan overlay.

**Dokumen DNA per tokoh — PERMANEN vs DINAMIS.** Tabel karakter §3 adalah
dokumen DNA tiap tokoh — JANGAN diduplikasi; yang ditambahkan di sini hanya
dua kolom konsep yang berlaku untuk semua tokoh:

- **PERMANEN — tidak boleh berubah tanpa alasan cerita:** struktur wajah,
  bentuk mata/hidung/bibir/rahang/telinga, warna kulit dasar, identitas
  rambut/penutup kepala, proporsi tubuh dan tinggi dasar, ciri khas fisik,
  identitas suara, warna pengenal.
- **DINAMIS — boleh berubah mengikuti cerita, tiap perubahan harus punya
  alasan cerita:** ekspresi dan emosi, posisi tubuh dan gerakan, pakaian
  (kotor/basah/robek), kebersihan, luka dan memar, kondisi fisik akibat
  perjalanan cerita.

Contoh per tokoh kunci (rujuk tabel §3 untuk ukuran pastinya):

- **Rian:** permanen — peci tinggi meruncing atap datar + pita terang,
  panel dada biru-abu, proporsi ~7,5–8 kepala, tinggi ~700 px; dinamis —
  wajahnya pucat saat ketakutan, bajunya kotor setelah semalaman berjaga,
  tangannya gemetar.
- **Ibu Rian:** permanen — hijab pink/mauve tudung bulat + juntai-V, gaun
  sampai lantai, proporsi ~7 kepala; dinamis — hijabnya kusut saat panik,
  gaunnya basah/berdebu setelah berlari.
- **Mbah Kamil:** permanen — peci datar rendah, sarung kotak-kotak, tongkat
  kayu, lebih pendek dan sedikit membungkuk (~6,5 kepala); dinamis —
  napasnya terengah setelah berjalan jauh, sarungnya kotor lumpur.
- **Jenazah berkafan:** permanen — kapsul putih yang berpendar, pita TELL
  di atas kepala, jahitan putus-putus di belakang kepala; dinamis — kain
  kafan makin kusam/kotor seiring part, tangan pucat muncul dari kafan di
  momen kunci.
- **Pocong:** permanen — kolom tegak meruncing ke titik di kaki, wajah
  pucat hijau-abu berbingkai tudung bundar, anyaman kotak + pita lilit
  diagonal; dinamis — noda gelap di kain bertambah, kain makin kusam.
- **Peniru:** permanen — SAMA PERSIS dengan Rian di wide shot (sengaja
  identik: peci, panel dada, proporsi); dinamis — hanya di close-up senyum
  tipis + mata celah yang membedakannya, dan itu TELL-nya; jangan pernah
  memberi Peniru ciri pembeda di wide shot.

**Checklist referensi visual 360° — lembar referensi serial berikutnya.**
Pustaka sudah punya full-body + bust per tokoh; untuk serial berikutnya,
lengkapi lembar referensi tiap tokoh dengan checklist baku ini (latar
netral, pencahayaan memudahkan identifikasi):

1. Tampak samping (kiri dan kanan) — bentuk peci/hijab/tudung dari
   samping, garis hidung dan dagu.
2. Tampak belakang — juntai hijab ke punggung, pita jenazah dari belakang,
   jahitan kafan.
3. Close-up mata — bentuk mata, celah mata Peniru, mata setengah tertutup
   Pocong.
4. Detail tangan — jari, genggaman tongkat Mbah Kamil, tangan pucat
   jenazah.
5. Detail kaki — langkah, ujung sarung, kaki meruncing Pocong.

**Continuity lock antar part serial 3–6.** Part berikutnya mulai tepat dari
frame terakhir part sebelumnya bila adegan berlanjut: pertahankan pose,
arah pandangan, benda di tangan, kondisi luka dan pakaian; lanjutkan
gerakan yang belum selesai (langkah yang tertahan, tangan yang terulur);
jangan ubah lokasi tanpa transisi; pertahankan arah masuk/keluar dan
hubungan posisi antar tokoh. Bila part baru membuka adegan lain, catat di
lembar serial (naskah.md) kondisi terakhir tiap tokoh — pose, luka,
pakaian, benda di tangan — supaya tidak ada yang berubah diam-diam.

**Checklist QC per klip — 15 pemeriksaan fokus karakter.** Sebelum satu
klip dinyatakan selesai, periksa semuanya; bila satu saja menyimpang:
JANGAN terima, identifikasi penyimpangannya, perbaiki, pakai lagi referensi
utama, periksa ulang:

1. Wajah identik dengan referensi. 2. Mata/hidung/pipi/bibir konsisten.
3. Rambut/penutup kepala tetap sama. 4. Warna kulit konsisten.
5. Proporsi tubuh tetap. 6. Anatomi tangan dan kaki normal.
7. Pakaian sesuai adegan. 8. Aksesori konsisten (peci, tongkat, pita).
9. Suara sesuai karakter. 10. Gerakan dan ekspresi natural.
11. Posisi sesuai klip sebelumnya. 12. Kondisi luka dan properti konsisten.
13. Tidak ada perubahan wajah selama video. 14. Tidak ada perubahan
karakter ketika kamera berpindah. 15. Kualitas gambar sesuai gaya (kartun
2D datar malam indigo + rim light, bukan realisme).

**Aturan prioritas: identitas lebih penting daripada variasi visual.** Satu
karakter punya satu DNA dari awal sampai akhir serial — perubahan sudut
kamera, pencahayaan, ekspresi, emosi, gerakan, dan posisi tubuh tidak boleh
menghasilkan karakter baru. Metode yang dipakai: ukur dulu dari contoh, jiplak kontur dan proporsi dari contoh, pertahankan TELL, verifikasi dengan overlay + hitung piksel berbeda. Detail realisme yang
tidak terbaca di kartun 2D datar (pori-pori, detail gusi/lidah, ruas jari)
TIDAK dipakai — DNA di sini hanya yang terlihat di gaya ini.

## 4. Struktur cerita per bagian

Pola tetap tiap bagian: (1) hook tanya langsung ke penonton ("Kalau kamu...")
+ pantangan di 5 detik pertama; (2) pelanggaran pantangan; (3) 2–3 kejadian
aneh dengan satu "TELL"; (4) peringatan sesepuh kampung; (5) cliffhanger atau
penutup refleksi.

Pemetaan struktur 7 bagian ke serial 3–6 bagian (angka §6). Tujuh ketukan
cerita TETAP — yang lentur adalah jumlah part video: ketukan 4–5 (eskalasi)
dibagi ke semua part tengah, ketukan 6–7 selalu di part terakhir.

| Bagian serial | Isi (7 bagian) | Fungsi |
|---|---|---|
| Part 1 | 1 Cold open + 2 Pengenalan + 3 Awal kejanggalan | Hook + pantangan; tokoh & kehidupan normal; kejadian aneh pertama (kecil tapi mengganggu, sosok belum terlihat); TELL ditanam |
| Part tengah (Part 2 … Part N−1) | 4 Konflik + 5 Puncak horor | Tokoh mencari penjelasan, ancaman mendekat; peringatan sesepuh + penjelasan mitos; ancaman TERLIHAT; TELL mulai terbayar; keputusan tokoh punya akibat nyata — dibagi bertahap ke semua part tengah, satu tingkat ancaman naik per part |
| Part terakhir (Part N, TAMAT) | 6 Plot twist + 7 Penutup | Pengungkapan logis terhubung ke petunjuk bagian 3–4; refleksi + pelurusan akidah (§12) |

**Panduan memanjangkan busur (3 part vs 6 part):**
- **3 part (eskalasi padat):** satu part tengah berisi konflik + puncak sekaligus; TELL ditanam di Part 1 dan langsung dibayar di part tengah; cocok untuk cerita yang bahannya ringkas.
- **4–6 part (eskalasi bertahap):** tiap part tengah menaikkan SATU tingkat ancaman (satu kejadian aneh baru + satu petunjuk baru per part tengah); TELL boleh ditanam lebih dalam — petunjuk kecil di part awal, terbayar di part akhir; peringatan sesepuh jatuh di tengah busur, tepat sebelum teror naik.
- **Jangan menambah part hanya untuk memanjangkan** — tiap part tengah WAJIB punya satu kejadian aneh baru dan satu petunjuk baru; bila cerita tidak punya bahan untuk part tambahan, pilih jumlah part yang lebih sedikit. Jumlah part yang dipilih ditulis di kepala naskah (mis. "Serial 5 part") dan dipakai konsisten di judul ("PART n"), naskah, dan shot list.

Ciri serial dipakai hanya kalau bahannya memang ada di cerita: judul berpola
"Jangan ___", larangan dari orang tua disebut di Part 1, pelanggarannya terjadi
di Part 1–2, tokoh selamat (atau tidak) karena pamali di part-part tengah
sampai terakhir.

## 5. Aturan TELL & petunjuk (misteri yang adil)

- **Satu TELL per cerita** — detail kecil yang bisa ditebak penonton sebelum
  tokohnya (dua simpul ikatan kepala; tali kepala yang hilang; luka pecahan
  kaca di telapak tangan; rambut dari batang pisang). Penonton diberi petunjuk
  yang SAMA dengan tokoh; twist terasa adil, bukan asal kaget.
- **Tiap twist punya minimal DUA petunjuk** yang sudah muncul sebelumnya.
  Tulis tabel "Petunjuk yang ditanam" di naskah: petunjuk | muncul di bagian
  mana | terbayar di bagian mana. Twist tanpa petunjuk ditulis ulang.
- **Cold open boleh memakai ulang shot dari puncak horor** (scene sama, potongan
  waktu berbeda) — tidak menambah gambar baru.
- **Kejutan mendadak (jumpscare) paling banyak 2 per cerita.** Seram lewat yang
  TIDAK dijelaskan, bukan lewat gore. Jangan mengulang jenis ketakutan yang
  sama (kalau suara dari bawah lantai sudah dipakai, ketakutan berikutnya harus
  berbeda: sesuatu yang terlihat, sesuatu yang hilang, seseorang yang berubah).
- **Antagonis punya satu ciri visual** yang bisa jadi siluet (kain di leher,
  sandal sebelah) — penonton mengenalinya dari jauh.

## 6. Aturan naskah & kunci kata

- **Bahasa:** Indonesia (bawaan). Kalimat sehari-hari yang enak didengar — naskah
  ini untuk telinga, bukan untuk dibaca. Kalimat pendek-pendek, banyak titik.
  Selalu ada detail yang bisa dihitung atau didengar (tiga ketukan, tiga belas
  pohon, empat puluh hari).
- **Tempo VO Indonesia terukur: ~97 kata per menit.** Jumlah kata DIKUNCI dari
  target durasi — hitung dulu, tulis sesuai jatah, jangan lebih:

| Bagian | Jatah kata (150–190 dtk/bagian) | Jatah kata (padat 90 dtk/bagian) |
|---|---|---|
| Part 1: 1 Cold open | ~35–45 | ~20 |
| Part 1: 2 Pengenalan | ~75–95 | ~45 |
| Part 1: 3 Awal kejanggalan | ~130–170 | ~80 |
| Part tengah: 4 Konflik | ~120–155 | ~70 |
| Part tengah: 5 Puncak horor | ~120–155 | ~70 |
| Part terakhir: 6 Plot twist | ~130–170 | ~80 |
| Part terakhir: 7 Penutup + pelurusan | ~110–140 | ~70 |
| **Total serial (3 part)** | **~720–930 kata (~7,5–9,5 mnt)** | **~435 kata (~4,5 mnt)** |

- **Tiap part tengah tambahan (part 4–6)** menambah ~120–155 kata (padat ~70
  kata) — satu ketukan eskalasi tambahan; serial 6 part ≈ 1.080–1.395 kata
  (~11–14,5 mnt). Jumlah part ditulis di kepala naskah dan dipakai konsisten.

- **Satu paragraf atau baris = satu blok baca.** `//` untuk jeda panjang. Dialog
  diawali `[NAMA]`, paling banyak ~12 kata per baris dialog. Pikiran tokoh dan
  penjelasan dijadikan narasi. Ucapan tokoh dijadikan baris dialog; kalimat
  panjang dipecah jadi pendek-pendek.
- **Tiap adegan punya tujuan:** memperkenalkan, menanam petunjuk, menaikkan
  ancaman, atau membayar petunjuk. Adegan tanpa tujuan dibuang.
- **Tokoh utama punya motivasi dan kelemahan** — dan kelemahan itulah yang
  membuat larangan dilanggar.
- **Urutan boleh digeser** supaya larangan muncul sebelum pelanggaran dan
  penjelasan mitos jatuh di tengah, tepat sebelum teror naik.
- **Tulis dengan kalimat sendiri.** Jangan menyalin kalimat penulis lain.

## 7. Subtitle

- Posisi: TENGAH BAWAH, sans-serif putih, satu baris di layar. Kata kunci
  kuning/amber (= petunjuk misteri).
- Panjang: narasi maksimal ~44 karakter per baris, dialog 60 karakter; kalimat
  panjang dipecah di koma. Jangan pecah di singkatan atau angka ("02.13").
- Waktu subtitle mengikuti VO: bila timing otomatis tersedia (Whisper), pakai
  itu dan periksa baris dengan kecocokan di bawah 0,8 dengan tangan; bila tidak,
  waktu dihitung dari batas segmen audio (audio dirender per segmen, §9).
- Isi penting scene berada di atas y=1300; subtitle di y=1392 ke bawah; bagian
  bawah gambar digelapkan supaya subtitle terbaca.

## 8. Tanpa watermark

- **Video horor TANPA watermark.** Jangan menggambar watermark di video horor.
- Tanpa watermark, video lebih mudah dipakai ulang orang lain — yang menjaga adalah cerita + suara narator yang khas, bukan tanda di layar.
- Verifikasi ronde 1 (§11) TIDAK lagi memeriksa watermark — gantinya,
  periksa subtitle: tidak menutupi wajah dan tidak keluar frame.

## 9. Suara

- **Jujur soal pustaka suara: skill ini TIDAK menyertakan pustaka suara.**
  Jalur yang dipakai skill ini adalah jalur SINTETIS (sepenuhnya dibuat dari
  kode/suara dasar). Bila kamu punya folder pustaka suara, buat katalognya dulu
  (kategori, durasi, titik puncak) sebelum dipakai; jangan memakai file yang
  belum didengar/diperiksa.
- **SFX seperlunya saja** (kursi kayu bergeser, ketukan, gelas pecah, benda berat
  jatuh, langkah, derit pintu, sesuatu merangkak di atap). Pilih dari nama dan
  angka katalog saja bila memakai pustaka; periksa lewat laporan level — suara
  tidak bisa didengarkan dari sini, jadi sebutkan file apa dipakai di menit
  berapa untuk momen kunci, supaya mudah diganti bila perlu.
- **Musik latar MASUK.** Horor dari narasi + hening + musik + efek suara. Musik diredam di bawah narasi (bed ~25 dB di bawah narasi — lihat kurva level di bawah). Ambience sintetis: jangkrik, kodok, sungai, api unggun (disintesis); suasana malam desa, tangis, jeritan manusia, musik Nusantara — dihindari atau diganti tekstur.
- **Larangan suara (mutlak):** tanpa azan, tanpa ayat Al-Qur'an, tanpa tangis
  bayi, tanpa kokok ayam sebagai efek; jeritan diganti gabungan riser + tekstur
  + gesek, bukan jeritan sintetis; jangan pakai file jumpscare/geram yang
  isinya belum diketahui sebelum didengar.
- **Penempatan:** dentuman besar (pintu dibanting, wajah terungkap) ditaruh di
  JEDA antar ucapan, bukan di atas kata; cari jedanya dari potongan VO, lalu
  geser gerakan gambar ke detik yang sama.
- **Kurva ketegangan:** 0 sampai 1,2 sepanjang cerita; bed (drone/pad) naik-turun
  mengikuti kurva. **Target level:** VO sekitar -15,6 LUFS; ambience sekitar
  -33 LUFS di bagian tenang dan -29 sampai -25 LUFS di bagian tegang (di atas
  -24 terlalu keras di bawah VO); hasil akhir sekitar -16 LUFS dengan puncak
  sampel di bawah -1 dBFS. Periksa laporan LUFS per 30 detik; ubah level sampai
  tidak ada jendela bertanda masalah.
- **Hening:** pakai hening dengan sengaja (mis. setelah "Lalu diam") dan potong
  ke sunyi di kalimat terakhir — hening adalah efek suara juga.

## 10. VO — narasi

- **Suara:** narasi TTS berbahasa Indonesia yang tenang (pilih suara narator
  yang tenang dan pelan). Gaya: tenang, pelan, misterius, dekat ke mikrofon,
  nyaris berbisik di momen seram; jeda panjang antar kalimat; menahan diri
  dan dingin, tidak teatrikal.
- **Render per segmen** berdasarkan tag intonasi: [curious]/[calm] speed
  100, [excited] speed 105, [short pause] jeda hening 0,4 dtk, [pause]
  0,25 dtk, [long pause] 0,8 dtk; tag platform TTS lain dibuang dari teks.
  Untuk horor, kecepatan bawaan 100 — tenang, jangan dipercepat.
- **RENDER ORDER: audio dulu, lalu gambar mengikuti audio.** Jangan menggambar
  sebelum audio selesai dan durasinya terukur (ffprobe). Jeda antar segmen
  0,3 dtk, 1,0 dtk di akhir; durasi video = durasi VO + ~1 detik kartu akhir.

## 11. Alur produksi

1. **Naskah:** tulis naskah 7 bagian (§4, §6) + tabel "Petunjuk yang ditanam" +
   daftar shot (satu scene rata-rata 8–12 detik; batas scene di jeda antar
   subtitle; gerakan dikunci ke kalimat, bukan ke detik yang diketik tangan).
   Sebutkan jumlah kata dan perkiraan durasi sebelum merekam/render.
2. **Audio:** render VO per segmen (§10) → gabung + jeda → ukur durasi. Kalau VO melewati target lebih dari 8%, berhenti dan putuskan: terima durasi ini, percepat VO, atau pangkas naskah. Jangan lanjut sebelum diputuskan.
3. **Gambar:** gambar frame mengikuti audio (shot statis + push-in pelan pada
   gambar seram; gerakan sedikit dan pelan — kamera maju 5–10%, api berkedip,
   satu gerakan lengan (pilih dari kosakata §3.2); pergantian pose boleh
   langsung dengan kedip singkat).
4. **Lembar kontak / storyboard SEBELUM render penuh:** potret satu frame per
   scene, gabung jadi lembar, LIHAT SEMUA. Yang paling sering salah: kepala
   atau badan figur tertutup lantai/tiang/elemen gelap; bentuk tidak terbaca;
   elemen bergerak tidak muncul; scene malam terlalu gelap sehingga siluet
   hilang; arah jalan tokoh tidak cocok denah; benda penting terpotong tepi
   atau tertimbun area subtitle; kabut tidak menutupi wajah/TELL.
   Perbaiki sampai
   semua terbaca. Lalu minta persetujuan sebelum render penuh (kirim lembar storyboard; cukup sebut nomor scene yang perlu diperbaiki) — render penuh baru dimulai setelah disetujui.
5. **Render penuh:** ffmpeg 30 fps, crf 20, veryfast; satu MP4 per scene,
   sambung dengan concat demuxer `-c copy`. Scene yang diperbaiki cukup
   dirender ulang sendiri.
6. **Suara:** campur VO + ambience (§9) → mux `-c:v copy -c:a aac -b:a 192k
   -movflags +faststart`.
7. **Verifikasi 2 ronde SEBELUM kirim (wajib):** ronde 1 PIKSEL — frame
   kunci diperbesar per zona (wajah/tangan/TELL, tepi siluet, subtitle);
   ronde 2 VISUAL — tonton video utuh (cerita, sinkron subtitle,
   tidak ada yang melayang, kerapian rapi, kafan utuh). Catat cacatnya, perbaiki,
   verifikasi ulang. Jangan lanjut bila ada satu ronde yang gagal.
8. **Kirim:** MP4 + tiga thumbnail untuk dinilai. Simpan file kerja per serial dalam satu folder (naskah.md, audio/, frames/, clips/, final.mp4).

## 12. Penutup TAMAT + pelurusan akidah (WAJIB di part terakhir)

Setiap serial DITUTUP dengan dua hal, dalam urutan ini:

1. **Refleksi** — satu kalimat yang membekas, pola: "yang paling mengerikan
   malam itu bukanlah [hal yang terlihat]. Melainkan, [hal yang lebih dalam:
   sesuatu memakai suaranya / memanggil ibunya / hampir mengambil seluruh
   kehidupannya]." Diikuti satu pertanyaan untuk komentar.
2. **Pelurusan akidah** — sampaikan dengan kalimat narator yang tenang, isinya
   tetap: cerita ini FIKsi; orang yang sudah meninggal TIDAK kembali ke dunia;
   yang menyerupai orang mati adalah jin; perlindungan yang benar adalah dzikir
   dan doa (mis. Ayat Kursi), bukan jimat atau ritual; jenazah segera
   dimakamkan dan jangan ditinggal sendirian (makruh + menjaga dari gangguan
   setan). Jangan mengubah isi pelurusan ini menjadi takhayul baru.

## 13. Batasan syariat (WAJIB — pelanggaran = video tidak jadi)

1. **Jangan pakai azan sebagai ancaman horor** — dalam bentuk apa pun.
2. **Jenazah digambarkan hormat:** kafan utuh, tanpa gore, tanpa tubuh terbuka,
   tanpa aurat, tanpa adegan menghinakan mayit. Jangan tunjukkan mayit
   terbuka/rusak/dipermainkan.
3. **Jangan sajikan takhayul sebagai fakta.** "Jenazah tidak boleh ditinggal
   sendirian" ada dasarnya (makruh meninggalkan jenazah sendirian sebelum
   dikuburkan; menjaganya dari gangguan setan). Tapi "kucing melompati jenazah
   → arwah bangkit dan dikuasai roh jahat" adalah kepercayaan rakyat (khurafat),
   BUKAN ajaran Islam.
4. **Pocong/makhluk sebagai tokoh fiksi saja** — jangan digambarkan sebagai
   arwah orang mati yang gentayangan (arwah tidak gentayangan dalam Islam).
   Kalau dipakai, penutup (§12) harus menjelaskan: ini fiksi; yang menyerupai
   adalah jin.
5. **Jangan pakai ayat Al-Qur'an atau azan sebagai efek suara horor /
   jumpscare.**
6. **Lafaz "Ya Allah" sebagai seruan kaget** adalah ucapan Muslim yang wajar —
   bukan pelanggaran; tapi jangan jadikan lafaz Allah bahan lelucon horor.
7. **Figur perempuan berbaju putih berambut panjang** — tokoh fiksi; jangan
   kaitkan dengan akidah; figurnya tertutup (tidak menampilkan aurat).
8. **Jangan meniru cara donasi/request cerita berbayar.**
9. **Hindari kisah yang intinya** bunuh diri, kekerasan seksual, atau kekerasan
   pada anak.
10. **Bila cerita diklaim kisah nyata:** harus bersumber — minimal 2 situs
    berbeda, dibuka dan dibaca (bukan cuplikan pencarian); hal gaib tidak
    dinyatakan sebagai fakta ("menurut kesaksiannya", "warga percaya",
    "tercatat bahwa"); fiksi TIDAK PERNAH dilabeli kisah nyata di judul,
    deskripsi, atau thumbnail. Bawaan skill ini: cerita adalah FIKSI.

## 14. Yang TIDAK dilakukan skill ini

- Skill ini berdiri sendiri — jangan mencampur isinya ke skill lain.
- Bukan format panjang 4–9 menit satu cerita utuh (itu format skill lain) —
  format skill ini serial 3–6 bagian.
- Tidak memakai generator gambar AI; tidak memakai pustaka suara yang tidak
  ada; tidak menjanjikan video mustahil dibajak; tidak memakai azan/ayat
  sebagai efek dalam keadaan apa pun.

## 15. Riwayat versi

- **v1:** dibuat dari riset video referensi horor kampung (formula "JANGAN...", serial 3 bagian, TELL, gaya malam indigo + lampu amber) + teknik karakter siluet yang diadopsi (struktur 7 bagian, kunci kata, kurva ketegangan, target LUFS, larangan suara) + pelajaran gaya (proporsi ~7,5 kepala, peci silinder, rim light geser 3 px, simpul TELL pita di atas kepala, Ibu Rian berhijab pink, Mbah Kamil sarung kotak-kotak + tongkat).
- **v1.1:** revisi KARAKTER — §3 ditulis ulang jadi TABEL KARAKTER gaya `PT` (peran, motivasi/kelemahan, proporsi, kepala + penutup, pakaian + warna, ciri siluet pembeda, BENTUK SILUET, aksen pucat, warna pengenal, pose) + aturan bentuk siluet gabungan (siluet hitam murni ala wayang #0d0805 + rim light tipis, uji wayang, keterbacaan lawan latar) + aturan tokoh baru wajib masuk tabel dulu.
- **v1.2:** revisi GERAKAN — §3.2 Kosakata Gerakan (77 gerakan, 13 kelompok) + §3.1 aturan tambahan (aturan kaki, anatomi pocong ramping + 5 ikatan, jenazah vs pocong, Peniru bukan biru, gerakan karakter bukan kamera) + §8 tanpa watermark.
- **v1.3:** revisi JUMLAH PART — serial tidak lagi tetap 3 bagian; minimal 3 part, maksimal 6 part, tergantung cerita; part terakhir yang menutup TAMAT + pelurusan akidah (§12); §4 dan §6 menyesuaikan.
- **v1.4:** revisi DNA KARAKTER — §3.3 DNA Karakter (PERMANEN vs DINAMIS, contoh per tokoh kunci) + checklist referensi visual 360° + continuity lock antar part + checklist QC 15 pemeriksaan + aturan prioritas (identitas lebih penting daripada variasi visual).
- **v1.5:** revisi GERAKAN LENGKAP — §3.2 dilengkapi dari 77 gerakan (13 kelompok) menjadi 107 gerakan (18 kelompok: N. Duduk & berdiri, O. Lari lengkap, P. Gerakan tangan tambahan, Q. Gerakan kaki tambahan, R. Berbaring & ibadah tambahan, S. Genggaman). Versi gratis ini memuat 64 gerakan (kelompok A–H, L, S) + §3.4 Gerakan Kaki & Tangan yang Realistis (siklus berjalan 4 fase, variasi per tipe karakter, siklus lari, duduk/berdiri, anatomi tangan; dikecualikan: kuyang dan banaspati).
- **v1.6:** revisi KABUT — §2 Kabut sebagai elemen atmosfer resmi (pita horizontal + kabut tanah, kapan dipakai, cara menggambar, batasan).
- **v1.7:** revisi BENDA LATAR — §2 Pustaka benda latar: 37 objek/fungsi di `latar_horor.py` + 4 latar komposit, aturan 3 lapis BG/MG/FG, aturan menapak + bayangan kontak, PATOKAN POHON, QC latar 7 butir.
- **v1.8:** revisi LATAR — 70 bangunan kode (25 rumah jadul + 25 rumah modern + 20 bangunan kampung) + 6 aset gambar di `aset/` + perbaikan `banana_leaf()`; musik horor + SFX masuk formula horor. Versi gratis ini memuat 28 bangunan contoh (10 + 10 + 8) dan tanpa aset gambar PNG.
- **v1.9:** revisi LATAR + POSE — 20 benda kampung kode + 7 vegetasi tanah + pose jongkok (`squat`) + 3 varian genggaman (`grip1`/`grip2`/`jinjing`, kelompok S baru §3.2). Versi gratis ini memuat 4 vegetasi tanah contoh.

**Pasangan landscape:** skill ini punya kembaran landscape (Horror Village Video AI Landscape, 16:9) dengan isi yang sama — keduanya diperbarui bersama dengan nomor versi yang sama.

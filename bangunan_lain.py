#!/usr/bin/env python3
"""Bangunan lain — Horror Village v1.9 (modul pendamping latar_horor v1.7).

8 bangunan kampung contoh (versi gratis; 20 lengkap di versi berbayar) malam digambar dengan KODE (Python + PIL), tanpa
generator gambar AI. Modul ini TIDAK mengimpor latar_horor di top-level
(menghindari circular import — latar_horor.py yang akan mengimpor modul
ini); ia hanya memakai objek Latar yang dilewatkan (L.x, L.y, L.L,
L.contact_shadow, L.radial_glow) + konstanta warna LOKAL di bawah.

Konvensi (sama seperti latar_horor.py):
- Tiap bangunan = satu fungsi `nama(L, cu, cv, s=1.0)`; (cu, cv) =
  TENGAH alas bangunan di garis tanah; s = skala (ukuran bawaan
  menyesuaikan jenis bangunan). Semua panjang desain dalam satuan
  H/1920; di dalam fungsi dikali `u = L.s * s` menjadi px kanvas.
- WAJIB: bentuk khas terbaca + L.contact_shadow() di alas. Semua
  menapak tanah / tiang menapak. TIDAK ADA yang melayang.
- 0 piksel merah-darah: tidak ada warna dengan R>180, G<70, B<70.
  Merah bendera digambar sebagai merah-malam (158,52,48) — R<180.
- Tanpa watermark, tanpa orang. Masjid/mushola digambar hormat
  (bersih, kubah + menara rapih); TIDAK ADA azan/ayat sebagai elemen
  visual; tidak ada darah/gore.
- Deterministik: tidak ada random di modul ini.
"""
from PIL import Image, ImageDraw

# ---------------------------------------------------------------- palet lokal
# (disalin dari latar_horor.py v1.7 seperlunya — modul ini berdiri sendiri)
WALL_WHITE = (226, 226, 214)
WALL_WHITE_SH = (178, 178, 166)
WALL_CREAM = (214, 196, 160)
CONCRETE = (148, 148, 144)
CONCRETE_D = (104, 104, 100)
CONCRETE_L = (178, 178, 172)
WOOD = (52, 38, 26)
WOOD_D = (30, 21, 14)
WOOD_L = (64, 44, 28)
WOOD_MID = (96, 66, 40)
ROOF = (14, 12, 22)
ROOF_EDGE = (110, 70, 50)
ROOF_ZINC = (96, 104, 116)
IJUK = (56, 42, 22)
IJUK_L = (78, 58, 30)
BAMBOO = (52, 88, 44)
BAMBOO_D = (30, 55, 28)
BAMBOO_L = (120, 140, 70)
WIN_LIT = (255, 180, 90)
WIN_DARK = (24, 28, 48)
WIN_FRAME = (40, 54, 96)
AMBER = (255, 179, 71)
AMBER_DEEP = (255, 123, 0)
GOLD = (217, 164, 65)
DOME_GREEN = (28, 96, 74)
DOME_GREEN_D = (20, 70, 54)
DOME_TEAL = (24, 80, 78)
DOOR_DARK = (12, 10, 18)
STONE = (58, 56, 52)
FLAG_RED = (158, 52, 48)      # merah bendera versi malam (R<180, lolos cek darah)
FLAG_WHITE = (222, 222, 216)
TIKAR = (150, 120, 70)
TEAL = (36, 90, 96)
GOODS_BLUE = (60, 90, 140)
GOODS_GREEN = (40, 110, 70)
METAL = (120, 120, 124)
WARN_YELLOW = (235, 200, 60)




# ---------------------------------------------------------------- helper
def _glow(L, cx, cy, r_units):
    """Glow amber di titik kanvas (cx, cy); r dalam satuan H/1920."""
    L.radial_glow(cx / L.W, cy / L.H, r_units, (255, 170, 70), 80)


def _win(d, x, y, w, h, lit=True, u=1.0):
    """Jendela 4-kotak: kusen + kaca (menyala amber / gelap) + palang."""
    d.rectangle([x - 5 * u, y - 5 * u, x + w + 5 * u, y + h + 5 * u], fill=C(WIN_FRAME))
    d.rectangle([x, y, x + w, y + h], fill=C(WIN_LIT if lit else WIN_DARK))
    bar = C((120, 70, 30)) if lit else C(WIN_FRAME)
    d.line([x + w / 2, y, x + w / 2, y + h], fill=bar, width=max(2, int(3 * u)))
    d.line([x, y + h / 2, x + w, y + h / 2], fill=bar, width=max(2, int(3 * u)))


def _arch_door(d, cx, cy, w, h, u=1.0, frame=GOLD):
    """Pintu lengkung: kusen + daun pintu gelap + garis tengah."""
    d.rectangle([cx - w / 2 - 5 * u, cy - h * 0.62, cx + w / 2 + 5 * u, cy],
                fill=C(frame))
    d.rectangle([cx - w / 2, cy - h * 0.55, cx + w / 2, cy], fill=C(DOOR_DARK))
    d.pieslice([cx - w / 2, cy - h, cx + w / 2, cy - h * 0.1], 180, 360,
               fill=C(DOOR_DARK))
    d.line([cx, cy - h * 0.95, cx, cy], fill=C(WOOD_D), width=max(2, int(3 * u)))


def _dome(d, cx, base_y, r, color, u=1.0):
    """Kubah bawang: badan bulat + puncak runcing + tiang + bola emas."""
    d.ellipse([cx - r, base_y - r * 0.85, cx + r, base_y + r * 0.30], fill=C(color))
    d.polygon([(cx - r * 0.95, base_y - r * 0.05), (cx, base_y - r * 1.5),
               (cx + r * 0.95, base_y - r * 0.05)], fill=C(color))
    d.line([cx, base_y - r * 1.5, cx, base_y - r * 1.85], fill=C(GOLD),
           width=max(2, int(r * 0.06)))
    d.ellipse([cx - r * 0.12, base_y - r * 2.05, cx + r * 0.12, base_y - r * 1.8],
              fill=C(GOLD))


def _minaret(d, x, base_y, w, h, color, dome_color, u=1.0):
    """Menara: badan + balkon emas + kubah kecil di puncak. Alas di tanah."""
    d.rectangle([x - w / 2, base_y - h, x + w / 2, base_y], fill=C(color))
    # garis badan (panel vertikal) supaya tidak polos
    d.line([x, base_y - h + 10 * u, x, base_y - 10 * u], fill=C(WALL_WHITE_SH),
           width=max(1, int(2 * u)))
    by = base_y - h * 0.72
    d.rectangle([x - w / 2 - 6 * u, by, x + w / 2 + 6 * u, by + 10 * u], fill=C(GOLD))
    _dome(d, x, base_y - h, w * 0.95, dome_color, u)


def _gable(d, cx, top_y, w, h, color, over=18, u=1.0):
    """Atap pelana (segitiga) dengan lis tepi + garis lereng supaya
    bentuk atap gelap tetap terbaca di langit malam."""
    d.polygon([(cx - w / 2 - over * u, top_y), (cx, top_y - h),
               (cx + w / 2 + over * u, top_y)], fill=C(color))
    d.line([cx - w / 2 - over * u, top_y, cx, top_y - h],
           fill=C(ROOF_EDGE), width=max(2, int(3 * u)))
    d.line([cx, top_y - h, cx + w / 2 + over * u, top_y],
           fill=C(ROOF_EDGE), width=max(2, int(3 * u)))
    d.line([cx - w / 2 - over * u, top_y, cx + w / 2 + over * u, top_y],
           fill=C(ROOF_EDGE), width=max(2, int(4 * u)))


def _limas(d, cx, top_y, w, h, color, over=16, u=1.0):
    """Atap limas (trapesium, bubungan pendek)."""
    d.polygon([(cx - w / 2 - over * u, top_y), (cx - w * 0.18, top_y - h),
               (cx + w * 0.18, top_y - h), (cx + w / 2 + over * u, top_y)],
              fill=C(color))
    d.line([cx - w / 2 - over * u, top_y, cx + w / 2 + over * u, top_y],
           fill=C(ROOF_EDGE), width=max(2, int(4 * u)))


def _bench(d, x, y, w, h, u=1.0):
    """Bangku kayu: papan duduk + 2 kaki menapak tanah (y = garis tanah)."""
    d.rectangle([x - w / 2, y - h, x + w / 2, y - h + 14 * u], fill=C(WOOD_L))
    for lx in (x - w / 2 + 12 * u, x + w / 2 - 12 * u):
        d.rectangle([lx - 5 * u, y - h + 14 * u, lx + 5 * u, y], fill=C(WOOD_D))


def _kentongan(d, x, y, w, h, u=1.0):
    """Kentongan: 2 tiang + bedug kayu mendatar bercelah. y = garis tanah.
    Tiang pakai WOOD_L (terang) supaya terbaca di tanah gelap malam."""
    d.rectangle([x - w / 2 - 6 * u, y - h, x - w / 2 + 6 * u, y], fill=C(WOOD_L))
    d.rectangle([x + w / 2 - 6 * u, y - h, x + w / 2 + 6 * u, y], fill=C(WOOD_L))
    d.rounded_rectangle([x - w / 2, y - h * 0.78, x + w / 2, y - h * 0.42],
                        radius=int(h * 0.14), fill=C(WOOD_L))
    d.line([x - w * 0.28, y - h * 0.60, x + w * 0.28, y - h * 0.60],
           fill=C(WOOD_D), width=max(2, int(3 * u)))


def _ijuk_lines(d, x0, y0, x1, y1, n, u=1.0):
    """Garis-garis ijuk mengikuti atap (untuk tekstur atap ijuk)."""
    for k in range(1, n):
        t = k / n
        xa = x0 + (x1 - x0) * t
        d.line([xa, y0 + (y1 - y0) * t * 0.4, xa, y1 - (y1 - y0) * t * 0.3],
               fill=C(IJUK_L), width=max(1, int(2 * u)))


# ================================================================= MASJID
def masjid_kampung(L, cu, cv, s=1.0):
    """Masjid kampung: dinding putih + kubah hijau kecil + 1 menara,
    jendela menyala amber, pintu lengkung."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 250 * s, 12)
    w, h = 430 * u, 250 * u
    # menara kanan (alas di tanah, di samping bangunan)
    _minaret(d, cx + 248 * u, cy, 44 * u, 430 * u, WALL_WHITE, DOME_GREEN, u)
    # dinding + lis atas emas + bayangan sisi kanan
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy], fill=C(WALL_WHITE))
    d.rectangle([cx + w / 2 - 14 * u, cy - h, cx + w / 2, cy], fill=C(WALL_WHITE_SH))
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy - h + 10 * u], fill=C(GOLD))
    # kubah di tengah atap
    _dome(d, cx, cy - h, 95 * u, DOME_GREEN, u)
    # jendela menyala (glow dulu, lalu jendela)
    for wx in (cx - 132 * u, cx + 132 * u):
        _glow(L, wx + 28 * u, cy - h + 105 * u, 130 * s)
        _win(d, wx, cy - h + 60 * u, 56 * u, 90 * u, lit=True, u=u)
    # pintu lengkung tengah
    _arch_door(d, cx, cy, 70 * u, 150 * u, u)




def mushola(L, cu, cv, s=1.0):
    """Mushola / langgar kecil: tanpa menara, atap limas + bola emas,
    dinding krem, jendela menyala."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 155 * s, 10)
    w, h = 270 * u, 210 * u
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy], fill=C(WALL_CREAM))
    d.rectangle([cx + w / 2 - 12 * u, cy - h, cx + w / 2, cy], fill=C((186, 168, 134)))
    _limas(d, cx, cy - h, w, 120 * u, ROOF, u=u)
    d.ellipse([cx - 9 * u, cy - h - 138 * u, cx + 9 * u, cy - h - 120 * u],
              fill=C(GOLD))
    for wx in (cx - 105 * u, cx + 105 * u - 44 * u):
        _glow(L, wx + 22 * u, cy - h + 95 * u, 100 * s)
        _win(d, wx, cy - h + 60 * u, 44 * u, 70 * u, lit=True, u=u)
    _arch_door(d, cx, cy, 60 * u, 130 * u, u)



# ============================================================== POS RONDA
def posronda_kayu(L, cu, cv, s=1.0):
    """Pos ronda kayu: panggung kecil di atas tiang + atap pelana +
    kentongan di samping. Tiang menapak tanah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 170 * s, 10)
    w, h = 240 * u, 150 * u
    deck_y = cy - 70 * u
    # tiang panggung (4 tiang menapak tanah) + tangga
    for fx in (-0.42, -0.14, 0.14, 0.42):
        d.rectangle([cx + w * fx - 6 * u, deck_y, cx + w * fx + 6 * u, cy],
                    fill=C(WOOD_D))
    d.polygon([(cx + w * 0.30, cy), (cx + w * 0.30, deck_y),
               (cx + w * 0.62, cy)], fill=C(WOOD))
    # lantai panggung
    d.rectangle([cx - w / 2 - 10 * u, deck_y - 12 * u, cx + w / 2 + 10 * u, deck_y],
                fill=C(WOOD_L))
    # dinding papan + garis papan vertikal
    d.rectangle([cx - w / 2, deck_y - 12 * u - h, cx + w / 2, deck_y - 12 * u],
                fill=C(WOOD))
    px = cx - w / 2 + 22 * u
    while px < cx + w / 2:
        d.line([px, deck_y - 12 * u - h, px, deck_y - 12 * u], fill=C(WOOD_D),
               width=max(1, int(2 * u)))
        px += 22 * u
    _gable(d, cx, deck_y - 12 * u - h, w, 90 * u, ROOF, u=u)
    # jendela menyala + pintu gelap
    _glow(L, cx - 60 * u, deck_y - 90 * u, 100 * s)
    _win(d, cx - 88 * u, deck_y - 12 * u - 120 * u, 56 * u, 70 * u, lit=True, u=u)
    d.rectangle([cx + 30 * u, deck_y - 12 * u - 120 * u, cx + 86 * u, deck_y - 12 * u],
                fill=C(DOOR_DARK))
    # kentongan di samping kanan (alas di tanah)
    _kentongan(d, cx + 185 * u, cy, 90 * u, 110 * u, u)






# ================================================================== WARUNG
def warung_kopi(L, cu, cv, s=1.0):
    """Warung kopi: los kayu terbuka, lampu gantung menyala di teras,
    meja + 2 bangku, papan nama bergambar cangkir."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 180 * s, 11)
    w, h = 300 * u, 220 * u
    # tiang depan + dinding belakang papan
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy], fill=C(WOOD))
    px = cx - w / 2 + 22 * u
    while px < cx + w / 2:
        d.line([px, cy - h, px, cy], fill=C(WOOD_D), width=max(1, int(2 * u)))
        px += 22 * u
    for fx in (-0.48, 0.48):
        d.rectangle([cx + w * fx - 7 * u, cy - h - 20 * u, cx + w * fx + 7 * u, cy],
                    fill=C(WOOD_L))
    _gable(d, cx, cy - h, w + 40 * u, 85 * u, ROOF, over=22, u=u)
    # papan nama di bawah atap + cangkir
    d.rectangle([cx - 90 * u, cy - h - 62 * u, cx + 90 * u, cy - h - 14 * u],
                fill=C(WOOD_D))
    d.rectangle([cx - 24 * u, cy - h - 54 * u, cx + 16 * u, cy - h - 24 * u],
                fill=C(AMBER))
    d.arc([cx + 16 * u, cy - h - 50 * u, cx + 38 * u, cy - h - 28 * u], -90, 90,
          fill=C(AMBER), width=max(2, int(3 * u)))
    # meja kasir + lampu gantung menyala dari lis atap
    d.rectangle([cx - 130 * u, cy - 95 * u, cx + 130 * u, cy - 80 * u], fill=C(WOOD_L))
    d.rectangle([cx - 120 * u, cy - 80 * u, cx - 108 * u, cy], fill=C(WOOD_D))
    d.rectangle([cx + 108 * u, cy - 80 * u, cx + 120 * u, cy], fill=C(WOOD_D))
    lx, ly = cx, cy - h - 8 * u
    _glow(L, lx, ly + 55 * u, 140 * s)
    d.line([lx, ly, lx, ly + 34 * u], fill=C((120, 95, 60)), width=max(2, int(3 * u)))
    d.rounded_rectangle([lx - 20 * u, ly + 34 * u, lx + 20 * u, ly + 78 * u],
                        radius=int(9 * u), fill=C(AMBER), outline=C((120, 70, 30)),
                        width=max(2, int(3 * u)))
    # 2 bangku di depan meja
    _bench(d, cx - 95 * u, cy, 90 * u, 45 * u, u)
    _bench(d, cx + 95 * u, cy, 90 * u, 45 * u, u)








# =================================================================== SAUNG
def saung_bambu(L, cu, cv, s=1.0):
    """Saung bambu (gazebo sawah): 4 tiang bambu + lantai panggung bambu +
    atap ijuk limas. Tiang menapak tanah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 175 * s, 10)
    w, h = 300 * u, 230 * u
    floor_y = cy - 50 * u
    # tiang pancang lantai panggung (menapak tanah)
    for fx in (-0.44, 0.44):
        d.rectangle([cx + w * fx - 6 * u, floor_y, cx + w * fx + 6 * u, cy],
                    fill=C(BAMBOO_D))
    # lantai bambu
    d.rectangle([cx - w / 2 - 10 * u, floor_y - 12 * u, cx + w / 2 + 10 * u, floor_y],
                fill=C(BAMBOO_L))
    px = cx - w / 2
    while px < cx + w / 2:
        d.line([px, floor_y - 12 * u, px, floor_y], fill=C(BAMBOO_D),
               width=max(1, int(2 * u)))
        px += 16 * u
    # 4 tiang bambu (dari lantai ke atap)
    for fx in (-0.46, 0.46):
        d.rectangle([cx + w * fx - 7 * u, cy - h, cx + w * fx + 7 * u, floor_y],
                    fill=C(BAMBOO))
        d.line([cx + w * fx - 7 * u, cy - h * 0.55, cx + w * fx + 7 * u, cy - h * 0.55],
               fill=C(BAMBOO_D), width=max(2, int(3 * u)))
    # atap ijuk limas + tekstur
    _limas(d, cx, cy - h, w + 70 * u, 130 * u, IJUK, over=30, u=u)
    for k in range(1, 5):
        yy = cy - h - 130 * u + k * 28 * u
        half = (w / 2 + 30 * u) * (1 - k * 0.15)
        d.line([cx - half, yy, cx + half, yy], fill=C(IJUK_L), width=max(1, int(2 * u)))
    # bangku kecil di dalam saung
    d.rectangle([cx - 70 * u, floor_y - 34 * u, cx + 70 * u, floor_y - 22 * u],
                fill=C(BAMBOO))
    d.rectangle([cx - 62 * u, floor_y - 22 * u, cx - 54 * u, floor_y],
                fill=C(BAMBOO_D))
    d.rectangle([cx + 54 * u, floor_y - 22 * u, cx + 62 * u, floor_y],
                fill=C(BAMBOO_D))





# ================================================================ LAINNYA
def balai_desa(L, cu, cv, s=1.0):
    """Balai desa: gedung balai dinding putih + atap limas + papan nama
    berbingkai emas + anak tangga + jendela menyala."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 285 * s, 13)
    w, h = 520 * u, 280 * u
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy], fill=C(WALL_WHITE))
    d.rectangle([cx + w / 2 - 14 * u, cy - h, cx + w / 2, cy], fill=C(WALL_WHITE_SH))
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy - h + 10 * u], fill=C(GOLD))
    _limas(d, cx, cy - h, w, 140 * u, ROOF, u=u)
    # papan nama di tengah atas (bingkai emas, isi gelap polos)
    d.rectangle([cx - 105 * u, cy - h + 24 * u, cx + 105 * u, cy - h + 78 * u],
                fill=C(GOLD))
    d.rectangle([cx - 97 * u, cy - h + 32 * u, cx + 97 * u, cy - h + 70 * u],
                fill=C((24, 28, 44)))
    d.line([cx - 80 * u, cy - h + 51 * u, cx + 80 * u, cy - h + 51 * u],
           fill=C(GOLD), width=max(2, int(3 * u)))
    # jendela menyala kiri-kanan
    for wx in (cx - 205 * u, cx + 205 * u - 60 * u):
        _glow(L, wx + 30 * u, cy - h + 155 * u, 120 * s)
        _win(d, wx, cy - h + 110 * u, 60 * u, 90 * u, lit=True, u=u)
    # pintu ganda tengah + anak tangga
    d.rectangle([cx - 52 * u, cy - 170 * u, cx + 52 * u, cy], fill=C(DOOR_DARK))
    d.line([cx, cy - 170 * u, cx, cy], fill=C(WOOD_D), width=max(2, int(3 * u)))
    d.rectangle([cx - 52 * u, cy - 170 * u, cx + 52 * u, cy - 160 * u], fill=C(GOLD))
    d.rectangle([cx - 78 * u, cy - 8 * u, cx + 78 * u, cy], fill=C(CONCRETE_D))
    d.rectangle([cx - 60 * u, cy - 18 * u, cx + 60 * u, cy - 8 * u], fill=C(CONCRETE))


def sekolah_dasar(L, cu, cv, s=1.0):
    """Sekolah dasar: gedung 1 lantai memanjang + atap pelana + tiang
    bendera merah-putih (merah malam, R<180) di depan kiri."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 310 * s, 13)
    w, h = 560 * u, 240 * u
    # tiang bendera (kiri, alas di tanah) + bendera berkibar
    fx = cx - 330 * u
    d.line([fx, cy, fx, cy - 420 * u], fill=C(METAL), width=max(3, int(7 * u)))
    d.ellipse([fx - 6 * u, cy - 428 * u, fx + 6 * u, cy - 416 * u], fill=C(GOLD))
    d.polygon([(fx, cy - 416 * u), (fx + 95 * u, cy - 406 * u),
               (fx + 95 * u, cy - 386 * u), (fx, cy - 376 * u)], fill=C(FLAG_RED))
    d.polygon([(fx, cy - 396 * u), (fx + 95 * u, cy - 386 * u),
               (fx + 95 * u, cy - 366 * u), (fx, cy - 356 * u)], fill=C(FLAG_WHITE))
    # gedung + lis
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy], fill=C(WALL_CREAM))
    d.rectangle([cx + w / 2 - 12 * u, cy - h, cx + w / 2, cy], fill=C((186, 168, 134)))
    d.rectangle([cx - w / 2, cy - 16 * u, cx + w / 2, cy], fill=C((160, 140, 108)))
    _gable(d, cx, cy - h, w, 90 * u, ROOF, u=u)
    # 4 jendela (2 menyala, 2 gelap) + pintu tengah
    for k, (wx, lit) in enumerate(((cx - 225 * u, True), (cx - 125 * u, False),
                                   (cx + 65 * u, False), (cx + 165 * u, True))):
        if lit:
            _glow(L, wx + 28 * u, cy - h + 105 * u, 100 * s)
        _win(d, wx, cy - h + 60 * u, 56 * u, 90 * u, lit=lit, u=u)
    d.rectangle([cx - 34 * u, cy - 150 * u, cx + 34 * u, cy], fill=C(DOOR_DARK))
    d.rectangle([cx - 34 * u, cy - 150 * u, cx + 34 * u, cy - 140 * u], fill=C(WOOD_L))


def lumbung_padi(L, cu, cv, s=1.0):
    """Lumbung padi: badan anyaman di atas 4 tiang tinggi + atap ijuk
    curam + tangga sandar. Tiang menapak tanah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 165 * s, 10)
    w, bh = 260 * u, 170 * u
    stilt_h = 150 * u
    body_y = cy - stilt_h
    # 4 tiang (depan 2 terang, belakang 2 gelap)
    for fx in (-0.42, 0.42):
        d.rectangle([cx + w * fx - 8 * u, body_y, cx + w * fx + 8 * u, cy],
                    fill=C(WOOD_L))
    for fx in (-0.30, 0.30):
        d.rectangle([cx + w * fx - 6 * u, body_y, cx + w * fx + 6 * u, cy],
                    fill=C(WOOD_D))
    # lantai + badan anyaman (garis horizontal)
    d.rectangle([cx - w / 2 - 12 * u, body_y - 12 * u, cx + w / 2 + 12 * u, body_y],
                fill=C(WOOD_D))
    d.rectangle([cx - w / 2, body_y - 12 * u - bh, cx + w / 2, body_y - 12 * u],
                fill=C(WOOD_MID))
    yy = body_y - 12 * u - bh + 22 * u
    while yy < body_y - 12 * u:
        d.line([cx - w / 2, yy, cx + w / 2, yy], fill=C(WOOD_D),
               width=max(1, int(2 * u)))
        yy += 22 * u
    # atap ijuk curam (limas tinggi)
    _limas(d, cx, body_y - 12 * u - bh, w + 50 * u, 150 * u, IJUK, over=24, u=u)
    for k in range(1, 5):
        yyl = body_y - 12 * u - bh - 150 * u + k * 32 * u
        half = (w / 2 + 24 * u) * (1 - k * 0.16)
        d.line([cx - half, yyl, cx + half, yyl], fill=C(IJUK_L),
               width=max(1, int(2 * u)))
    # tangga sandar di kanan (rel + anak tangga, kaki di tanah)
    tx0, tx1 = cx + 150 * u, cx + 205 * u
    d.line([tx0, cy, tx1, body_y], fill=C(WOOD_L), width=max(3, int(7 * u)))
    d.line([tx0 + 26 * u, cy, tx1 + 26 * u, body_y], fill=C(WOOD_L),
           width=max(3, int(7 * u)))
    for k in range(1, 5):
        t = k / 5
        lx = tx0 + (tx1 - tx0) * t
        ly = cy + (body_y - cy) * t
        d.line([lx, ly, lx + 26 * u, ly], fill=C(WOOD_L), width=max(2, int(5 * u)))








# ============================================================== registri
BANGUNAN_LAIN = {
    "masjid_kampung": masjid_kampung,
    "mushola": mushola,
    "posronda_kayu": posronda_kayu,
    "warung_kopi": warung_kopi,
    "saung_bambu": saung_bambu,
    "balai_desa": balai_desa,
    "sekolah_dasar": sekolah_dasar,
    "lumbung_padi": lumbung_padi,
}


# ============================================================== harness uji
if __name__ == "__main__":
    import os
    import sys

    HERE = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, HERE)
    from latar_horor import Latar  # noqa: E402  (hanya di harness uji)
    from PIL import ImageFont  # noqa: E402

    OUT = os.path.join(HERE, "frames-bangunan")
    os.makedirs(OUT, exist_ok=True)

    # --- 20 frame individual (portrait 540x960) ---------------------------
    for name, fn in BANGUNAN_LAIN.items():
        L = Latar(540, 960)
        L.sky()
        L.stars(60, seed=7)
        L.moon(0.78, 0.13, 60)
        L.ground()
        fn(L, 0.5, 0.82, s=1.0)
        L.img.save(os.path.join(OUT, f"{name}.png"))

    # --- katalog portrait 1080x1920 (5 kolom x 4 baris) -------------------
    L = Latar(1080, 1920)
    L.sky()
    L.stars()
    L.moon()
    L.distant_trees()
    L.ground()
    L.road()
    rows_p = [
        ["masjid_besar", "masjid_kampung", "lumbung_padi", "balai_desa", "sekolah_dasar"],
        ["masjid_minimalis", "mushola", "gardu_listrik", "toko_kelontong", "warung_kelontong"],
        ["posronda_kayu", "posronda_beton", "warung_kopi", "warung_makan", "saung_besar"],
        ["posronda_bambu", "warung_rokok", "saung_bambu", "saung_kayu", "kandang"],
    ]
    row_v = [0.70, 0.785, 0.87, 0.955]
    col_u = [0.13, 0.29, 0.46, 0.63, 0.80]
    try:
        font = ImageFont.load_default(size=18)
    except TypeError:
        font = ImageFont.load_default()
    dd = ImageDraw.Draw(L.img)
    for r, names in enumerate(rows_p):
        for c, name in enumerate(names):
            BANGUNAN_LAIN[name](L, col_u[c], row_v[r], s=0.32)
            dd.text((L.x(col_u[c]), L.y(row_v[r]) + 8), name, fill=(205, 205, 200, 255),
                    font=font, anchor="ma")
    L.img.save(os.path.join(HERE, "katalog-portrait.png"))

    # --- katalog landscape 1920x1080 (10 kolom x 2 baris) ------------------
    L = Latar(1920, 1080)
    L.sky()
    L.stars()
    L.moon()
    L.distant_trees()
    L.ground()
    L.road()
    rows_l = [
        ["masjid_besar", "masjid_kampung", "masjid_minimalis", "mushola", "balai_desa",
         "sekolah_dasar", "lumbung_padi", "gardu_listrik", "toko_kelontong", "warung_kelontong"],
        ["posronda_kayu", "posronda_bambu", "posronda_beton", "warung_kopi", "warung_makan",
         "warung_rokok", "saung_bambu", "saung_kayu", "saung_besar", "kandang"],
    ]
    row_vl = [0.78, 0.95]
    dd = ImageDraw.Draw(L.img)
    for r, names in enumerate(rows_l):
        for c, name in enumerate(names):
            cu = 0.075 + c * 0.095
            BANGUNAN_LAIN[name](L, cu, row_vl[r], s=0.55)
            dd.text((L.x(cu), L.y(row_vl[r]) + 6), name, fill=(205, 205, 200, 255),
                    font=font, anchor="ma")
    L.img.save(os.path.join(HERE, "katalog-landscape.png"))
    print("OK 20 frame individual + 2 katalog")

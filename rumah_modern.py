#!/usr/bin/env python3
"""Rumah modern — Horror Village v1.9.

10 varian contoh rumah jaman sekarang (versi gratis; 25 varian lengkap di versi berbayar), digambar dengan KODE (Python + PIL),
bukan generator gambar AI. Modul pendamping `latar_horor.py` v1.7
(akan diimpor dari sana — JANGAN import latar_horor di top-level
modul ini, hindari circular import).

Konvensi (sama seperti latar_horor.py):
- Tiap rumah = satu fungsi `nama(L, cu, cv, s=1.0)`.
- (cu, cv) = TENGAH alas bangunan di garis tanah; s = skala.
- Semua panjang ditulis dalam satuan portrait (H/1920) lalu dikali
  `k = L.L(1) * s` menjadi px kanvas — jadi fungsi yang sama bekerja
  di portrait (1080x1920) maupun landscape (1920x1080).
- Fungsi hanya memakai objek L yang dilewatkan (L.x, L.y, L.L,
  L.contact_shadow, L.radial_glow) + konstanta warna LOKAL di bawah.
- WAJIB: dinding + atap khas + pintu + jendela (sebagian menyala
  amber WIN_LIT) + L.contact_shadow() di alas. Semua menapak tanah,
  TIDAK ADA yang melayang. 0 piksel merah-darah (tidak ada warna
  R>180, G<70, B<70). Tanpa watermark, tanpa orang.
- Deterministik: tidak ada random di modul ini.
"""
import math

from PIL import ImageDraw

# ---------------------------------------------------------------- palet
# (disalin dari latar_horor.py v1.7 yang dibutuhkan + warna rumah modern)
WIN_LIT = (255, 180, 90)       # jendela menyala amber
WIN_DARK = (24, 28, 48)        # jendela gelap
WIN_FRAME = (40, 54, 96)       # kusen jendela
AMBER = (255, 179, 71)
AMBER_DEEP = (255, 123, 0)
GOLD = (217, 164, 65)
BUSH = (14, 34, 22)
BUSH_LIT = (24, 52, 32)
GRASS = (16, 22, 14)
STONE = (58, 56, 52)

WALL_WHITE = (226, 228, 232)   # dinding putih modern
WALL_WHITE_D = (188, 192, 200) # putih bayangan / sisi gelap
WALL_CREAM = (232, 222, 196)   # krem
WALL_GREY = (128, 132, 140)    # abu-abu
WALL_GREY_D = (88, 92, 100)    # abu-abu gelap
WALL_GREY_L = (168, 172, 180)  # abu-abu terang
BRICK = (122, 74, 52)          # bata ekspos
BRICK_D = (96, 56, 40)
BRICK_MORTAR = (150, 118, 96)
WOOD_MOD = (122, 88, 56)       # kayu modern
WOOD_MOD_D = (88, 62, 38)
WOOD_DARK = (74, 52, 34)
ROOF_DARK = (28, 30, 38)       # atap datar / seng gelap
ROOF_GREY = (52, 56, 64)
ROOF_TILE = (96, 52, 44)       # genteng (bukan merah-darah: R=96)
ROOF_TILE_D = (74, 40, 34)
ROOF_EDGE = (110, 70, 50)
CONCRETE = (96, 96, 100)       # beton / pagar tembok
CONCRETE_D = (70, 70, 76)
IRON = (20, 22, 28)            # besi hitam
IRON_L = (52, 56, 64)
GLASS_DARK = (38, 66, 88)      # kaca gelap malam
GLASS_BLUE = (120, 170, 200)   # kaca pantul bulan
ALU = (176, 182, 190)          # aluminium
PASTEL_BLUE = (168, 196, 220)  # pastel biru muda
PASTEL_BLUE_D = (138, 168, 196)
PASTEL_PINK = (226, 182, 180)  # pastel pink (G=182, aman)
PASTEL_GREEN = (170, 200, 180) # pastel hijau
PASTEL_CREAM = (238, 228, 200)
POOL = (40, 110, 140)          # air kolam malam
POOL_LIT = (70, 160, 190)
FLOWER_Y = (240, 200, 90)
FLOWER_P = (210, 150, 190)
LEAF_LIT = (34, 84, 52)


# ---------------------------------------------------------------- helper
def _rect(d, x, y, w, h, col):
    d.rectangle([x, y, x + w, y + h], fill=col + (255,))


def _win(L, d, x, y, w, h, lit=True, frame=WIN_FRAME, mull=True):
    """Jendela: kusen + kaca (menyala amber / gelap) + tiang tengah.
    (x, y) = sudut kiri-atas kaca, sudah dalam px kanvas."""
    f = L.L(6)
    d.rectangle([x - f, y - f, x + w + f, y + h + f], fill=frame + (255,))
    if lit:
        L.radial_glow((x + w / 2) / L.W, (y + h / 2) / L.H, 130, (255, 170, 70), 55)
        d.rectangle([x, y, x + w, y + h], fill=WIN_LIT + (255,))
    else:
        d.rectangle([x, y, x + w, y + h], fill=WIN_DARK + (255,))
    if mull:
        mc = (120, 70, 30) if lit else frame
        mw = max(2, int(L.L(4)))
        d.line([x + w / 2, y, x + w / 2, y + h], fill=mc + (255,), width=mw)
        d.line([x, y + h / 2, x + w, y + h / 2], fill=mc + (255,), width=mw)


def _win_bars(L, d, x, y, w, h, lit=True, n=3):
    """Jendela lebar dengan jeruji vertikal (besi hitam)."""
    _win(L, d, x, y, w, h, lit=lit, frame=IRON, mull=False)
    mw = max(2, int(L.L(4)))
    for i in range(1, n + 1):
        bx = x + w * i / (n + 1)
        d.line([bx, y, bx, y + h], fill=IRON + (255,), width=mw)


def _door(L, d, x, ybot, w, h, col=(30, 26, 22), frame=WOOD_DARK):
    """Pintu: kusen + daun pintu + gagang. ybot = alas pintu (tanah)."""
    f = L.L(5)
    d.rectangle([x - f, ybot - h - f, x + w + f, ybot], fill=frame + (255,))
    d.rectangle([x, ybot - h, x + w, ybot], fill=col + (255,))
    d.line([x + w / 2, ybot - h, x + w / 2, ybot], fill=frame + (255,),
           width=max(2, int(L.L(3))))
    kx = x + w - L.L(13)
    d.ellipse([kx - L.L(4), ybot - h / 2 - L.L(4), kx + L.L(4), ybot - h / 2 + L.L(4)],
              fill=GOLD + (255,))


def _gable(d, x0, ytop, w, h, col, over=16):
    """Atap pelana (segitiga) + lis bawah."""
    d.polygon([(x0 - over, ytop), (x0 + w / 2, ytop - h),
               (x0 + w + over, ytop)], fill=col + (255,))
    d.line([x0 - over, ytop, x0 + w + over, ytop], fill=ROOF_EDGE + (255,),
           width=max(3, int(over * 0.28)))


def _flat(d, x0, ytop, w, th, col, over=10):
    """Atap datar: pelat tipis menjorok."""
    d.rectangle([x0 - over, ytop - th, x0 + w + over, ytop], fill=col + (255,))


def _shed(d, x0, ytop, w, h_hi, h_lo, th, col, over=12):
    """Atap miring satu arah (shed): tinggi di kiri, rendah di kanan."""
    d.polygon([(x0 - over, ytop - h_hi), (x0 + w + over, ytop - h_lo),
               (x0 + w + over, ytop - h_lo + th),
               (x0 - over, ytop - h_hi + th)], fill=col + (255,))


def _parapet(d, x0, ytop, w, h, col):
    """Parapet: dinding atap datar menjulang di atas pelat."""
    d.rectangle([x0, ytop - h, x0 + w, ytop], fill=col + (255,))


def _bush(d, x, ybase, w, h, col=BUSH):
    """Semak 3 gumpal, pangkal menapak tanah."""
    for dx, dy, rw, rh in ((-0.30, -0.28, 0.32, 0.45), (0.0, -0.52, 0.36, 0.58),
                           (0.30, -0.28, 0.32, 0.45)):
        d.ellipse([x + dx * w - rw * w, ybase + dy * h - rh * h,
                   x + dx * w + rw * w, ybase + dy * h + rh * h],
                  fill=col + (255,))


def _garden_lamp(L, d, x, ybase, h):
    """Lampu taman: tiang pendek + kepala amber menyala + glow."""
    d.line([x, ybase, x, ybase - h], fill=IRON + (255,), width=max(3, int(L.L(6))))
    L.radial_glow(x / L.W, (ybase - h) / L.H, 110, (255, 170, 70), 70)
    r = L.L(11)
    d.rounded_rectangle([x - r, ybase - h - r, x + r, ybase - h + r * 0.6],
                        radius=int(r * 0.5), fill=AMBER + (255,),
                        outline=(120, 70, 30, 255), width=max(2, int(L.L(2))))


def _fence_iron(L, d, x0, ybase, x1, h, gate_x=None, gate_w=None):
    """Pagar besi hitam: jeruji vertikal + 2 rel + tiang ujung.
    gate_x/gate_w (px kanvas): celah gerbang — jeruji dilewati di sana."""
    mw = max(2, int(L.L(4)))
    step = L.L(20)
    x = x0
    while x <= x1:
        if gate_x is None or not (gate_x <= x <= gate_x + gate_w):
            d.line([x, ybase - h, x, ybase], fill=IRON + (255,), width=mw)
        x += step
    for ry in (0.28, 0.72):
        d.line([x0, ybase - h * ry, x1, ybase - h * ry], fill=IRON_L + (255,),
               width=max(3, int(L.L(6))))
    for px in (x0, x1):
        d.rectangle([px - L.L(7), ybase - h - L.L(8), px + L.L(7), ybase],
                    fill=IRON + (255,))


def _fence_wall(L, d, x0, ybase, x1, h, col=CONCRETE):
    """Pagar tembok rendah + pilar di kedua ujung."""
    d.rectangle([x0, ybase - h, x1, ybase], fill=col + (255,))
    d.line([x0, ybase - h, x1, ybase - h], fill=CONCRETE_D + (255,),
           width=max(3, int(L.L(5))))
    for px in (x0, x1):
        d.rectangle([px - L.L(9), ybase - h - L.L(14), px + L.L(9), ybase],
                    fill=CONCRETE_D + (255,))


def _garage_door(L, d, x, ybot, w, h):
    """Pintu garasi: panel abu + garis-garis horizontal + gagang."""
    d.rectangle([x, ybot - h, x + w, ybot], fill=WALL_GREY_L + (255,))
    d.rectangle([x, ybot - h, x + w, ybot], outline=IRON + (255,),
                width=max(2, int(L.L(3))))
    for i in range(1, 5):
        yy = ybot - h + h * i / 5
        d.line([x + L.L(6), yy, x + w - L.L(6), yy], fill=WALL_GREY_D + (255,),
               width=max(2, int(L.L(3))))
    d.rectangle([x + w / 2 - L.L(16), ybot - h / 2 - L.L(4),
                 x + w / 2 + L.L(16), ybot - h / 2 + L.L(4)],
                fill=IRON + (255,))


def _carport(L, d, x0, ybase, w, h, col=ROOF_DARK):
    """Carport: 2 tiang + atap datar tipis. Pelat duduk TEPAT di atas
    tiang (cacat ronde 2: pelat melayang 14 px di atas tiang). Menapak
    di tanah."""
    _flat(d, x0, ybase - h, w, L.L(12), col, over=L.L(8))
    for px in (x0 + L.L(10), x0 + w - L.L(10)):
        d.rectangle([px - L.L(6), ybase - h, px + L.L(6), ybase],
                    fill=IRON + (255,))


def _pool(L, d, x, ybase, w, h):
    """Kolam kecil: elips air + pantulan bulan + glow lampu."""
    L.radial_glow(x / L.W, (ybase - h / 2) / L.H, 120, (70, 160, 190), 45)
    d.ellipse([x - w / 2, ybase - h, x + w / 2, ybase], fill=POOL + (255,))
    d.ellipse([x - w * 0.32, ybase - h * 0.8, x + w * 0.32, ybase - h * 0.25],
              fill=POOL_LIT + (255,))
    d.ellipse([x - w * 0.32, ybase - h * 0.8, x + w * 0.32, ybase - h * 0.25],
              outline=(200, 230, 240, 255), width=max(2, int(L.L(3))))


def _tree_small(L, d, x, ybase, h):
    """Pohon kecil: batang + tajuk 2 gumpal, menapak tanah."""
    d.line([x, ybase, x, ybase - h * 0.55], fill=(38, 28, 20, 255),
           width=max(3, int(L.L(9))))
    for dx, dy, r in ((-0.18, -0.62, 0.30), (0.16, -0.68, 0.32), (0.0, -0.85, 0.30)):
        d.ellipse([x + dx * h - r * h, ybase + dy * h - r * h * 0.7,
                   x + dx * h + r * h, ybase + dy * h + r * h * 0.7],
                  fill=BUSH_LIT + (255,))
    L.contact_shadow(x / L.W, ybase / L.H, 26, 7)

# ------------------------------------------------------------------ 1-13
def rumah_minimalis_1lt(L, cu, cv, s=1.0):
    """Kotak putih 1 lantai, atap datar, jendela kaca besar menyala."""
    d = ImageDraw.Draw(L.img)
    bx, by, k = L.x(cu), L.y(cv), L.L(1) * s
    w, h = 340 * k, 210 * k
    x0 = bx - w / 2
    L.contact_shadow(cu, cv, 200 * s, 12 * s)
    _rect(d, x0, by - h, w, h, WALL_WHITE)
    _rect(d, x0, by - h, w, 26 * k, WALL_WHITE_D)  # lis atas
    _flat(d, x0, by - h, w, 14 * k, ROOF_DARK, over=14 * k)
    _win(L, d, x0 + 26 * k, by - h + 46 * k, 150 * k, 110 * k, lit=True)
    _win(L, d, x0 + 196 * k, by - h + 46 * k, 60 * k, 110 * k, lit=False)
    _door(L, d, x0 + w - 78 * k, by, 58 * k, 130 * k)
    _rect(d, x0 - 20 * k, by - 10 * k, w + 40 * k, 10 * k, CONCRETE_D)  # plint


def rumah_minimalis_2lt(L, cu, cv, s=1.0):
    """2 lantai: bawah abu, atas putih, balkon kaca lantai 2."""
    d = ImageDraw.Draw(L.img)
    bx, by, k = L.x(cu), L.y(cv), L.L(1) * s
    w, h1, h2 = 320 * k, 190 * k, 190 * k
    x0 = bx - w / 2
    L.contact_shadow(cu, cv, 190 * s, 12 * s)
    _rect(d, x0, by - h1, w, h1, WALL_GREY)
    _rect(d, x0, by - h1 - h2, w, h2, WALL_WHITE)
    _flat(d, x0, by - h1 - h2, w, 14 * k, ROOF_DARK, over=14 * k)
    # balkon kaca lantai 2: lantai menjorok + railing kaca
    bal_y = by - h1
    _rect(d, x0 - 14 * k, bal_y - 12 * k, w + 28 * k, 12 * k, CONCRETE)
    d.rectangle([x0 - 10 * k, bal_y - 72 * k, x0 + w + 10 * k, bal_y - 12 * k],
                outline=GLASS_BLUE + (255,), width=max(2, int(L.L(3))))
    d.line([x0 - 10 * k, bal_y - 72 * k, x0 + w + 10 * k, bal_y - 72 * k],
           fill=ALU + (255,), width=max(3, int(L.L(5))))
    _win(L, d, x0 + 24 * k, by - h1 - h2 + 40 * k, 120 * k, 110 * k, lit=True)
    _win(L, d, x0 + 176 * k, by - h1 - h2 + 40 * k, 120 * k, 110 * k, lit=False)
    _win(L, d, x0 + 24 * k, by - h1 + 40 * k, 90 * k, 100 * k, lit=True)
    _door(L, d, x0 + w - 84 * k, by, 60 * k, 140 * k)


def rumah_cluster(L, cu, cv, s=1.0):
    """Modern cluster: krem + atap pelana genteng, pagar rendah + carport."""
    d = ImageDraw.Draw(L.img)
    bx, by, k = L.x(cu), L.y(cv), L.L(1) * s
    w, h = 280 * k, 200 * k
    x0 = bx - w / 2 - 30 * k
    L.contact_shadow(cu, cv, 230 * s, 12 * s)
    _rect(d, x0, by - h, w, h, WALL_CREAM)
    _gable(d, x0, by - h, w, 90 * k, ROOF_TILE, over=16 * k)
    _win(L, d, x0 + 24 * k, by - h + 44 * k, 80 * k, 90 * k, lit=True)
    _win(L, d, x0 + 124 * k, by - h + 44 * k, 80 * k, 90 * k, lit=False)
    _door(L, d, x0 + w - 66 * k, by, 52 * k, 120 * k)
    # carport kanan
    cx0 = x0 + w + 12 * k
    _carport(L, d, cx0, by, 130 * k, 150 * k)
    # pagar rendah putih di depan (menapak, tidak menutup pintu)
    _fence_wall(L, d, x0 - 30 * k, by, x0 + w + 150 * k, 42 * k, col=WALL_WHITE_D)
    _bush(d, x0 + 40 * k, by, 60 * k, 40 * k)


def rumah_subsidi_36(L, cu, cv, s=1.0):
    """Tipe 36 kecil: atap pelana, pintu tengah, carport sederhana kiri."""
    d = ImageDraw.Draw(L.img)
    bx, by, k = L.x(cu), L.y(cv), L.L(1) * s
    w, h = 250 * k, 170 * k
    x0 = bx - w / 2 + 40 * k
    L.contact_shadow(cu, cv, 210 * s, 11 * s)
    _rect(d, x0, by - h, w, h, WALL_CREAM)
    _rect(d, x0, by - h, 14 * k, h, WALL_GREY_L)  # lis sudut
    _gable(d, x0, by - h, w, 80 * k, ROOF_TILE, over=14 * k)
    _win(L, d, x0 + 20 * k, by - h + 40 * k, 64 * k, 70 * k, lit=True)
    _win(L, d, x0 + w - 84 * k, by - h + 40 * k, 64 * k, 70 * k, lit=False)
    _door(L, d, x0 + w / 2 - 26 * k, by, 52 * k, 110 * k)
    # carport sederhana kiri: tiang + pelat
    _carport(L, d, x0 - 130 * k, by, 115 * k, 130 * k, col=ROOF_GREY)


def rumah_garasi(L, cu, cv, s=1.0):
    """Rumah + garasi menempel di samping + carport di depan garasi."""
    d = ImageDraw.Draw(L.img)
    bx, by, k = L.x(cu), L.y(cv), L.L(1) * s
    w, h = 250 * k, 210 * k
    x0 = bx - (w + 150 * k) / 2
    L.contact_shadow(cu, cv, 240 * s, 12 * s)
    _rect(d, x0, by - h, w, h, WALL_WHITE)
    _gable(d, x0, by - h, w, 85 * k, ROOF_DARK, over=14 * k)
    _win(L, d, x0 + 22 * k, by - h + 40 * k, 76 * k, 90 * k, lit=True)
    _win(L, d, x0 + 118 * k, by - h + 40 * k, 76 * k, 90 * k, lit=False)
    _door(L, d, x0 + w - 70 * k, by, 54 * k, 130 * k)
    # garasi menempel kanan, lebih pendek
    gx0, gh = x0 + w, 150 * k
    _rect(d, gx0, by - gh, 150 * k, gh, WALL_GREY)
    _flat(d, gx0, by - gh, 150 * k, 12 * k, ROOF_DARK, over=8 * k)
    _garage_door(L, d, gx0 + 14 * k, by, 122 * k, 118 * k)
    # carport di depan garasi
    _carport(L, d, gx0 - 6 * k, by, 162 * k, 190 * k)










def rumah_taman(L, cu, cv, s=1.0):
    """Rumah putih + taman depan: semak, bunga, lampu taman menyala."""
    d = ImageDraw.Draw(L.img)
    bx, by, k = L.x(cu), L.y(cv), L.L(1) * s
    w, h = 300 * k, 200 * k
    x0 = bx - w / 2
    L.contact_shadow(cu, cv, 230 * s, 12 * s)
    _rect(d, x0, by - h, w, h, WALL_WHITE)
    _flat(d, x0, by - h, w, 14 * k, ROOF_DARK, over=14 * k)
    _gable(d, x0, by - h - 14 * k, w, 70 * k, ROOF_TILE, over=14 * k)
    _win(L, d, x0 + 24 * k, by - h + 44 * k, 84 * k, 92 * k, lit=True)
    _win(L, d, x0 + 124 * k, by - h + 44 * k, 84 * k, 92 * k, lit=False)
    _door(L, d, x0 + w - 72 * k, by, 56 * k, 128 * k)
    # taman depan: 2 semak + bunga + lampu taman + jalan batu
    _bush(d, bx - 150 * k, by, 90 * k, 56 * k)
    _bush(d, bx + 150 * k, by, 90 * k, 56 * k, col=BUSH_LIT)
    for fx, fy, fc in ((-170, -52, FLOWER_Y), (-130, -46, FLOWER_P),
                       (140, -50, FLOWER_Y), (175, -44, FLOWER_P)):
        d.ellipse([bx + fx * k - L.L(5), by + fy * k - L.L(5),
                   bx + fx * k + L.L(5), by + fy * k + L.L(5)], fill=fc + (255,))
    _garden_lamp(L, d, bx - 95 * k, by, 52 * k)
    _garden_lamp(L, d, bx + 95 * k, by, 52 * k)
    # jalan setapak batu ke pintu: elips datar DI TANAH (depan rumah),
    # bukan di dinding (cacat ronde 2: batu menempel di muka dinding)
    for i, sx in enumerate((-18, 0, 18)):
        d.ellipse([bx + sx * k - 18 * k, by + (4 + i * 10) * k,
                   bx + sx * k + 18 * k, by + (12 + i * 10) * k],
                  fill=STONE + (255,))


def rumah_atap_datar(L, cu, cv, s=1.0):
    """Atap datar + parapet tinggi, jendela pita horizontal."""
    d = ImageDraw.Draw(L.img)
    bx, by, k = L.x(cu), L.y(cv), L.L(1) * s
    w, h = 340 * k, 190 * k
    x0 = bx - w / 2
    L.contact_shadow(cu, cv, 200 * s, 12 * s)
    _rect(d, x0, by - h, w, h, WALL_GREY_L)
    _parapet(d, x0, by - h, w, 34 * k, WALL_GREY_D)
    _flat(d, x0 - 6 * k, by - h - 34 * k, w + 12 * k, 10 * k, ROOF_DARK, over=0)
    # jendela pita horizontal (3 panel sejajar)
    for i, lit in enumerate((True, False, True)):
        _win(L, d, x0 + (24 + i * 102) * k, by - h + 48 * k, 86 * k, 80 * k,
             lit=lit, mull=False)
    _door(L, d, x0 + w / 2 - 28 * k, by, 56 * k, 120 * k)
    _rect(d, x0, by - 8 * k, w, 8 * k, CONCRETE_D)


def ruko(L, cu, cv, s=1.0):
    """Rumah toko 2 lantai: etalase bawah menyala + papan nama + hunian atas."""
    d = ImageDraw.Draw(L.img)
    bx, by, k = L.x(cu), L.y(cv), L.L(1) * s
    w, h1, h2 = 300 * k, 200 * k, 190 * k
    x0 = bx - w / 2
    L.contact_shadow(cu, cv, 180 * s, 12 * s)
    _rect(d, x0, by - h1, w, h1, WALL_CREAM)
    _rect(d, x0, by - h1 - h2, w, h2, WALL_WHITE)
    _flat(d, x0, by - h1 - h2, w, 14 * k, ROOF_DARK, over=12 * k)
    # papan nama toko (pita amber gelap di antara lantai)
    _rect(d, x0, by - h1 - 34 * k, w, 34 * k, (60, 44, 20))
    L.radial_glow(bx / L.W, (by - h1 - 17 * k) / L.H, 150, (255, 170, 70), 40)
    _rect(d, x0 + 20 * k, by - h1 - 28 * k, w - 40 * k, 22 * k, AMBER_DEEP)
    # etalase bawah: kaca besar menyala + pintu toko kaca
    _win(L, d, x0 + 18 * k, by - h1 + 44 * k, 150 * k, 120 * k, lit=True, mull=False)
    _door(L, d, x0 + w - 76 * k, by, 58 * k, 150 * k, col=(40, 50, 70), frame=IRON)
    # lantai atas: 2 jendela + balkon mini
    _win(L, d, x0 + 24 * k, by - h1 - h2 + 44 * k, 84 * k, 100 * k, lit=True)
    _win(L, d, x0 + 124 * k, by - h1 - h2 + 44 * k, 84 * k, 100 * k, lit=False)
    d.line([x0 + 16 * k, by - h1 - h2 + 158 * k, x0 + w - 16 * k, by - h1 - h2 + 158 * k],
           fill=IRON + (255,), width=max(3, int(L.L(5))))


def rumah_balkon(L, cu, cv, s=1.0):
    """2 lantai + balkon lantai 2 berpagar besi, pintu balkon kaca."""
    d = ImageDraw.Draw(L.img)
    bx, by, k = L.x(cu), L.y(cv), L.L(1) * s
    w, h1, h2 = 320 * k, 190 * k, 180 * k
    x0 = bx - w / 2
    L.contact_shadow(cu, cv, 190 * s, 12 * s)
    _rect(d, x0, by - h1, w, h1, WALL_WHITE)
    _rect(d, x0, by - h1 - h2, w, h2, WALL_GREY_L)
    _gable(d, x0, by - h1 - h2, w, 80 * k, ROOF_TILE, over=16 * k)
    # balkon: lantai menjorok + pagar besi vertikal
    bal_y = by - h1
    _rect(d, x0 + 30 * k, bal_y - 12 * k, 200 * k, 12 * k, CONCRETE)
    for i in range(12):
        bx2 = x0 + (36 + i * 16) * k
        d.line([bx2, bal_y - 66 * k, bx2, bal_y - 12 * k], fill=IRON + (255,),
               width=max(2, int(L.L(4))))
    d.line([x0 + 30 * k, bal_y - 66 * k, x0 + 230 * k, bal_y - 66 * k],
           fill=IRON + (255,), width=max(3, int(L.L(5))))
    # pintu kaca ke balkon + jendela atas
    _win(L, d, x0 + 60 * k, by - h1 - h2 + 40 * k, 130 * k, 130 * k, lit=True)
    _win(L, d, x0 + 230 * k, by - h1 - h2 + 40 * k, 66 * k, 100 * k, lit=False)
    _win(L, d, x0 + 24 * k, by - h1 + 40 * k, 84 * k, 100 * k, lit=True)
    _door(L, d, x0 + w - 80 * k, by, 58 * k, 136 * k)

# ------------------------------------------------------------------ 14-25


















def rumah_townhouse(L, cu, cv, s=1.0):
    """Deret 2 lantai: 2 unit berdempet (putih + krem), atap menyatu."""
    d = ImageDraw.Draw(L.img)
    bx, by, k = L.x(cu), L.y(cv), L.L(1) * s
    uw, h1, h2 = 210 * k, 180 * k, 170 * k
    x0 = bx - uw
    L.contact_shadow(cu, cv, 250 * s, 12 * s)
    # unit kiri (putih) + unit kanan (krem), dinding pemisah gelap
    _rect(d, x0, by - h1, uw, h1, WALL_WHITE)
    _rect(d, x0, by - h1 - h2, uw, h2, WALL_WHITE)
    _rect(d, x0 + uw, by - h1, uw, h1, WALL_CREAM)
    _rect(d, x0 + uw, by - h1 - h2, uw, h2, WALL_CREAM)
    d.line([x0 + uw, by - h1 - h2, x0 + uw, by], fill=WALL_GREY_D + (255,),
           width=max(3, int(L.L(5))))
    _flat(d, x0, by - h1 - h2, uw * 2, 14 * k, ROOF_DARK, over=12 * k)
    for ux in (x0, x0 + uw):
        _win(L, d, ux + 20 * k, by - h1 - h2 + 36 * k, 90 * k, 96 * k, lit=True)
        _win(L, d, ux + 124 * k, by - h1 - h2 + 36 * k, 66 * k, 96 * k, lit=False)
        _win(L, d, ux + 20 * k, by - h1 + 36 * k, 90 * k, 96 * k, lit=False)
        _door(L, d, ux + 124 * k, by, 56 * k, 128 * k)






# ------------------------------------------------------------------ katalog
RUMAH_MODERN = {
    "rumah_minimalis_1lt": rumah_minimalis_1lt,
    "rumah_minimalis_2lt": rumah_minimalis_2lt,
    "rumah_cluster": rumah_cluster,
    "rumah_subsidi_36": rumah_subsidi_36,
    "rumah_garasi": rumah_garasi,
    "ruko": ruko,
    "rumah_balkon": rumah_balkon,
    "rumah_taman": rumah_taman,
    "rumah_atap_datar": rumah_atap_datar,
    "rumah_townhouse": rumah_townhouse,
}


if __name__ == "__main__":
    print(f"{len(RUMAH_MODERN)} varian rumah modern siap.")

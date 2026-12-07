#!/usr/bin/env python3
"""Benda kampung — Horror Village v1.9 (modul benda_kampung).

20 benda kampung malam digambar dengan KODE (Python + PIL), tanpa
generator gambar AI. Gabungan tiga modul pekerja v1.9 (benda_alat.py 7,
benda_rumah.py 7, benda_api.py 6) menjadi SATU modul — palet + helper
`C()` disatukan tanpa duplikasi; nilai palet yang BERBEDA antar modul
asal dipertahankan dengan nama berbeda (METAL_D/METAL_DK, METAL_L/
METAL_LT, DARK/DARK_DEEP) supaya render byte-identik dengan frame
pekerja. Modul ini TIDAK mengimpor latar_horor di top-level
(menghindari circular import); ia hanya memakai objek Latar yang
dilewatkan (L.x, L.y, L.L, L.contact_shadow, L.radial_glow) +
konstanta warna LOKAL di bawah.

Konvensi (sama seperti bangunan_lain.py v1.8):
- Tiap benda = satu fungsi `nama(L, cu, cv, s=1.0)`; (cu, cv) =
  TENGAH alas benda di garis tanah; s = skala. Semua panjang desain
  dalam satuan H/1920; di dalam fungsi dikali `u = L.s * s` menjadi
  px kanvas.
- WAJIB: bentuk khas terbaca + L.contact_shadow() di alas. Semua
  benda menapak tanah. TIDAK ADA yang melayang.
- 0 piksel merah-darah: tidak ada warna dengan R>180, G<70, B<70.
  Baja pakai abu-biru; kayu cokelat gelap; rim light warna bulan;
  api/lampu pakai amber (255,179,71) — G=179, aman.
- Tanpa teks, tanpa watermark, tanpa orang.
- Deterministik: tidak ada random di modul ini.

Benda kunci: `parang` — senjata tokoh utama di cerita pohon pisang, digambar
paling rapih (bilah melengkung satu sisi tajam utuh + gagang kayu utuh
dengan paku keling, berdiri tegak bilah ke atas).
"""
import math

from PIL import Image, ImageDraw

# ---------------------------------------------------------------- palet lokal
STEEL = (150, 160, 175)       # baja abu-biru
STEEL_L = (200, 210, 220)     # baja tepi terang
STEEL_D = (105, 115, 130)     # baja gelap / bilah sisi
IRON = (72, 78, 90)           # besi tempa gelap (linggis)
IRON_L = (130, 138, 152)      # sorot tepi besi
MOON = (180, 190, 220)        # rim light warna bulan
WOOD = (52, 38, 26)
WOOD_D = (30, 21, 14)
WOOD_L = (64, 44, 28)
WOOD_MID = (96, 66, 40)
RIVET = (190, 195, 205)       # paku keling baja terang
BAMBOO = (52, 88, 44)
BAMBOO_D = (30, 55, 28)
BAMBOO_L = (120, 140, 70)
ANYAM = (150, 120, 70)        # anyaman bambu / tikar
ANYAM_D = (110, 85, 45)       # anyaman gelap (garis)
ANYAM_L = (175, 145, 95)      # anyaman terang (rim)
CLAY = (140, 90, 60)          # tanah liat
CLAY_D = (105, 62, 40)
CLAY_L = (170, 115, 78)
METAL = (120, 120, 124)       # logam abu
METAL_D = (85, 85, 90)
METAL_L = (160, 160, 165)
DARK = (20, 20, 24)
WATER = (40, 60, 80)          # air di dalam gayung (gelap, bukan merah)
AMBER = (255, 179, 71)
AMBER_LIT = (255, 180, 90)
AMBER_DEEP = (255, 123, 0)      # G=123, aman dari cek darah
GOLD = (217, 164, 65)
METAL_DK = (70, 72, 78)
METAL_LT = (170, 172, 178)
GONI = (150, 130, 90)
GONI_D = (110, 94, 62)
GONI_L = (178, 160, 118)
TALI = (168, 140, 92)
TALI_D = (120, 98, 60)
TALI_L = (198, 172, 122)
KAIN = (96, 78, 58)
KAIN_D = (64, 50, 36)
DARK_DEEP = (12, 10, 18)


def C(c):
    """Warna RGB -> RGBA opak."""
    return (c[0], c[1], c[2], 255)


# ---------------------------------------------------------------- helper
def _handle(d, cx, cy, w, h, u):
    """Gagang kayu tegak: badan membulat + serat tengah + ujung bawah
    rata menapak tanah (cy = garis tanah)."""
    d.rounded_rectangle([cx - w / 2, cy - h, cx + w / 2, cy],
                        radius=int(w * 0.28), fill=C(WOOD_MID),
                        outline=C(WOOD_D), width=max(2, int(3 * u)))
    d.line([cx, cy - h + 12 * u, cx, cy - 12 * u], fill=C(WOOD_D),
           width=max(1, int(2 * u)))



def _rivet(d, cx, cy, r, u):
    """Paku keling bulat baja terang."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=C(RIVET),
              outline=C(STEEL_D), width=max(1, int(2 * u)))



def _glow(L, cx, cy, r_units):
    """Glow amber di titik kanvas (cx, cy); r dalam satuan H/1920."""
    L.radial_glow(cx / L.W, cy / L.H, r_units, (255, 170, 70), 80)



# ==================================================================== PARANG
def parang(L, cu, cv, s=1.0):
    """Parang (benda kunci cerita pohon pisang): bilah melengkung satu sisi
    tajam utuh + gagang kayu utuh berpaku keling, berdiri tegak bilah
    ke atas, pangkal gagang menapak tanah. Rim light bulan di mata bilah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 55 * s, 11)
    # --- bilah: punggung lurus di kiri, mata melengkung di kanan, ujung runcing
    blade = [(cx - 34 * u, cy - 200 * u),
             (cx - 34 * u, cy - 540 * u),
             (cx - 22 * u, cy - 595 * u),
             (cx + 2 * u, cy - 622 * u),
             (cx + 26 * u, cy - 585 * u),
             (cx + 40 * u, cy - 500 * u),
             (cx + 42 * u, cy - 400 * u),
             (cx + 34 * u, cy - 290 * u),
             (cx + 22 * u, cy - 200 * u)]
    d.polygon(blade, fill=C(STEEL))
    # punggung bilah lebih gelap (jalur kiri)
    d.line([(cx - 29 * u, cy - 210 * u), (cx - 29 * u, cy - 530 * u),
            (cx - 16 * u, cy - 582 * u)], fill=C(STEEL_D),
           width=max(3, int(8 * u)))
    # rim light bulan di sepanjang mata bilah (kanan)
    d.line([(cx + 6 * u, cy - 608 * u), (cx + 28 * u, cy - 572 * u),
            (cx + 40 * u, cy - 490 * u), (cx + 40 * u, cy - 400 * u),
            (cx + 32 * u, cy - 295 * u), (cx + 20 * u, cy - 212 * u)],
           fill=C(MOON), width=max(2, int(3 * u)))
    # --- pelindung tangan (guard) baja di pangkal bilah
    d.rectangle([cx - 48 * u, cy - 212 * u, cx + 48 * u, cy - 192 * u],
                fill=C(STEEL_D))
    d.line([cx - 48 * u, cy - 210 * u, cx + 48 * u, cy - 210 * u],
           fill=C(STEEL_L), width=max(1, int(2 * u)))
    # --- gagang kayu utuh + 2 paku keling + tutup pangkal
    _handle(d, cx, cy, 48 * u, 192 * u, u)
    _rivet(d, cx, cy - 148 * u, 6 * u, u)
    _rivet(d, cx, cy - 58 * u, 6 * u, u)
    d.rectangle([cx - 24 * u, cy - 14 * u, cx + 24 * u, cy], fill=C(WOOD_D))

# =================================================================== CANGKUL
def cangkul(L, cu, cv, s=1.0):
    """Cangkul: gagang panjang tegak, mata cangkul lebar di bawah
    menapak tanah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 95 * s, 11)
    # --- gagang panjang + tutup ujung atas membulat
    d.rectangle([cx - 13 * u, cy - 640 * u, cx + 13 * u, cy - 80 * u],
                fill=C(WOOD_L))
    d.ellipse([cx - 13 * u, cy - 654 * u, cx + 13 * u, cy - 626 * u],
              fill=C(WOOD_L))
    d.line([cx, cy - 620 * u, cx, cy - 110 * u], fill=C(WOOD_D),
           width=max(1, int(2 * u)))
    # --- soket (sambungan gagang-mata)
    d.rectangle([cx - 20 * u, cy - 100 * u, cx + 20 * u, cy - 68 * u],
                fill=C(STEEL_D))
    # --- mata cangkul: trapesium melebar ke bawah, alas rata di tanah
    d.polygon([(cx - 28 * u, cy - 95 * u), (cx + 28 * u, cy - 95 * u),
               (cx + 72 * u, cy - 18 * u), (cx + 72 * u, cy),
               (cx - 72 * u, cy), (cx - 72 * u, cy - 18 * u)],
              fill=C(STEEL))
    # rusuk tengah + sorot tepi bawah mata
    d.line([cx, cy - 88 * u, cx, cy - 12 * u], fill=C(STEEL_D),
           width=max(2, int(3 * u)))
    d.line([cx - 70 * u, cy - 6 * u, cx + 70 * u, cy - 6 * u],
           fill=C(STEEL_L), width=max(2, int(4 * u)))

# ===================================================================== GOLOK
def golok(L, cu, cv, s=1.0):
    """Golok: lebih pendek & tebal dari parang, bilah lurus ujung
    membulat, gagang kayu tebal berpaku keling."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 60 * s, 11)
    # --- bilah lurus ujung membulat (tebal: lebar 84u)
    d.rounded_rectangle([cx - 42 * u, cy - 480 * u, cx + 42 * u, cy - 180 * u],
                        radius=int(40 * u), fill=C(STEEL))
    # punggung bilah gelap (jalur kiri, mulai di bawah sudut membulat)
    d.rectangle([cx - 42 * u, cy - 420 * u, cx - 28 * u, cy - 180 * u],
                fill=C(STEEL_D))
    # rim light bulan di mata bilah (kanan)
    d.line([(cx + 38 * u, cy - 450 * u), (cx + 38 * u, cy - 195 * u)],
           fill=C(MOON), width=max(2, int(3 * u)))
    # --- pelindung tangan kecil
    d.rectangle([cx - 46 * u, cy - 192 * u, cx + 46 * u, cy - 176 * u],
                fill=C(STEEL_D))
    # --- gagang kayu tebal + 2 paku keling + tutup pangkal
    _handle(d, cx, cy, 56 * u, 176 * u, u)
    _rivet(d, cx, cy - 132 * u, 7 * u, u)
    _rivet(d, cx, cy - 52 * u, 7 * u, u)
    d.rectangle([cx - 28 * u, cy - 14 * u, cx + 28 * u, cy], fill=C(WOOD_D))

# ====================================================================== ARIT
def arit(L, cu, cv, s=1.0):
    """Arit (sabit): bilah melengkung sabit di atas, gagang kayu pendek
    di bawah menapak tanah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 70 * s, 11)
    # --- bilah sabit: pita melengkung (busur luar R=170, dalam R=140,
    # pusat di kanan pangkal bilah) — pangkal busur mendarat tepat di
    # atas gagang, ujung meruncing ke kanan
    ox, oy = cx + 130 * u, cy - 170 * u
    r_out, r_in = 170 * u, 140 * u
    pts = []
    for deg in range(175, 14, -5):
        a = math.radians(deg)
        pts.append((ox + r_out * math.cos(a), oy - r_out * math.sin(a)))
    pts.append((cx + 310 * u, cy - 200 * u))  # ujung runcing
    for deg in range(15, 176, 5):
        a = math.radians(deg)
        pts.append((ox + r_in * math.cos(a), oy - r_in * math.sin(a)))
    d.polygon(pts, fill=C(STEEL))
    # rim light bulan di sepanjang busur luar (kuadran atas-kanan)
    d.arc([ox - r_out, oy - r_out, ox + r_out, oy + r_out], 185, 345,
          fill=C(MOON), width=max(2, int(3 * u)))
    # --- ferrule baja di pangkal bilah
    d.rectangle([cx - 22 * u, cy - 188 * u, cx + 22 * u, cy - 156 * u],
                fill=C(STEEL_D))
    # --- gagang kayu pendek + 1 paku keling
    _handle(d, cx, cy, 40 * u, 156 * u, u)
    _rivet(d, cx, cy - 80 * u, 6 * u, u)
    d.rectangle([cx - 20 * u, cy - 12 * u, cx + 20 * u, cy], fill=C(WOOD_D))

# ===================================================================== KAPAK
def kapak(L, cu, cv, s=1.0):
    """Kapak: gagang kayu tegak, kepala kapak di atas (mata tajam
    mengembang ke kanan, terbaca)."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 50 * s, 11)
    # --- gagang kayu tegak (menembus mata kapak sedikit di atas kepala)
    d.rectangle([cx - 15 * u, cy - 520 * u, cx + 15 * u, cy], fill=C(WOOD_L))
    d.line([cx, cy - 500 * u, cx, cy - 20 * u], fill=C(WOOD_D),
           width=max(1, int(2 * u)))
    # --- kepala kapak: pangkal (poll) kiri + mata mengembang ke kanan
    d.polygon([(cx - 58 * u, cy - 512 * u), (cx + 35 * u, cy - 512 * u),
               (cx + 92 * u, cy - 488 * u), (cx + 108 * u, cy - 460 * u),
               (cx + 92 * u, cy - 432 * u), (cx + 35 * u, cy - 408 * u),
               (cx - 58 * u, cy - 408 * u)], fill=C(STEEL))
    # poll (pangkal kepala) lebih gelap
    d.rectangle([cx - 58 * u, cy - 512 * u, cx - 28 * u, cy - 408 * u],
                fill=C(STEEL_D))
    # rim light bulan di mata tajam (tepi kanan)
    d.line([(cx + 92 * u, cy - 486 * u), (cx + 106 * u, cy - 460 * u),
            (cx + 92 * u, cy - 434 * u)], fill=C(MOON),
           width=max(2, int(3 * u)))
    # baji kayu di atas mata (ujung gagang menembus kepala)
    d.rectangle([cx - 8 * u, cy - 522 * u, cx + 8 * u, cy - 506 * u],
                fill=C(WOOD_D))

# =================================================================== LINGGIS
def linggis(L, cu, cv, s=1.0):
    """Linggis: batang besi tegak, ujung pahat pipih di bawah menapak
    tanah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 35 * s, 10)
    # --- tutup atas (ujung pukul) sedikit melebar
    d.rectangle([cx - 16 * u, cy - 612 * u, cx + 16 * u, cy - 594 * u],
                fill=C(STEEL_D))
    # --- batang besi tegak + sorot tepi kiri supaya terbaca di malam
    d.rectangle([cx - 12 * u, cy - 600 * u, cx + 12 * u, cy - 70 * u],
                fill=C(IRON))
    d.line([(cx - 8 * u, cy - 590 * u), (cx - 8 * u, cy - 80 * u)],
           fill=C(IRON_L), width=max(2, int(3 * u)))
    # --- ujung pahat: meruncing pipih, alas rata menapak tanah
    d.polygon([(cx - 12 * u, cy - 70 * u), (cx + 12 * u, cy - 70 * u),
               (cx + 22 * u, cy), (cx - 22 * u, cy)], fill=C(STEEL))
    d.line([cx - 20 * u, cy - 3 * u, cx + 20 * u, cy - 3 * u],
           fill=C(STEEL_L), width=max(2, int(3 * u)))

# =============================================================== GARPU TANAH
def garpu_tanah(L, cu, cv, s=1.0):
    """Garpu tanah: gagang kayu tegak, kepala 4 gigi baja ke bawah
    menapak tanah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 85 * s, 11)
    # --- gagang kayu tegak
    d.rectangle([cx - 15 * u, cy - 560 * u, cx + 15 * u, cy - 170 * u],
                fill=C(WOOD_L))
    d.line([cx, cy - 540 * u, cx, cy - 195 * u], fill=C(WOOD_D),
           width=max(1, int(2 * u)))
    # --- ferrule baja (sambungan gagang-kepala)
    d.rectangle([cx - 19 * u, cy - 188 * u, cx + 19 * u, cy - 156 * u],
                fill=C(STEEL_D))
    # --- palang kepala + sorot atas
    d.rectangle([cx - 66 * u, cy - 165 * u, cx + 66 * u, cy - 135 * u],
                fill=C(STEEL))
    d.line([cx - 66 * u, cy - 162 * u, cx + 66 * u, cy - 162 * u],
           fill=C(STEEL_L), width=max(1, int(2 * u)))
    # --- 4 gigi: pipih, ujung meruncing, puncak gigi menapak tanah
    for gx in (-48, -16, 16, 48):
        x = cx + gx * u
        d.polygon([(x - 8 * u, cy - 140 * u), (x + 8 * u, cy - 140 * u),
                   (x + 8 * u, cy - 20 * u), (x, cy),
                   (x - 8 * u, cy - 20 * u)], fill=C(STEEL))
    # sorot tepi gigi kiri terluar
    d.line([(cx - 54 * u, cy - 135 * u), (cx - 54 * u, cy - 22 * u)],
           fill=C(STEEL_L), width=max(1, int(2 * u)))

# ==================================================================== EMBER
def ember(L, cu, cv, s=1.0):
    """Ember logam duduk di tanah: badan trapesium (atas lebih lebar),
    bibir atas, gagang busur tipis di atas badan, 2 rusuk vertikal."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 95 * s, 14)
    top_w, bot_w, h = 150 * u, 118 * u, 170 * u
    rim_y = cy - h
    # badan: trapesium + sisi kanan lebih gelap
    d.polygon([(cx - bot_w / 2, cy), (cx - top_w / 2, rim_y),
               (cx + top_w / 2, rim_y), (cx + bot_w / 2, cy)], fill=C(METAL))
    d.polygon([(cx + top_w / 2 - 22 * u, rim_y), (cx + top_w / 2, rim_y),
               (cx + bot_w / 2, cy), (cx + bot_w / 2 - 18 * u, cy)],
              fill=C(METAL_D))
    # bibir atas (pita logam) + rusuk vertikal
    d.rectangle([cx - top_w / 2 - 4 * u, rim_y - 10 * u,
                 cx + top_w / 2 + 4 * u, rim_y + 4 * u], fill=C(METAL_L))
    for fx in (-0.22, 0.22):
        x0 = cx + top_w * fx
        x1 = cx + bot_w * fx
        d.line([x0, rim_y + 6 * u, x1, cy - 4 * u], fill=C(METAL_D),
               width=max(1, int(2 * u)))
    # rim light tipis di tepi kiri badan
    d.line([cx - top_w / 2 + 3 * u, rim_y + 8 * u,
            cx - bot_w / 2 + 3 * u, cy - 4 * u], fill=C(MOON),
           width=max(1, int(2 * u)))
    # gagang busur: busur setengah elips tipis di atas bibir,
    # ujungnya menempel di bibir kiri-kanan (tidak menutupi badan)
    d.arc([cx - top_w / 2, rim_y - 62 * u, cx + top_w / 2, rim_y + 62 * u],
          180, 360, fill=C(METAL_D), width=max(2, int(4 * u)))
    d.ellipse([cx - top_w / 2 - 5 * u, rim_y - 15 * u,
               cx - top_w / 2 + 5 * u, rim_y - 5 * u], fill=C(METAL_D))
    d.ellipse([cx + top_w / 2 - 5 * u, rim_y - 15 * u,
               cx + top_w / 2 + 5 * u, rim_y - 5 * u], fill=C(METAL_D))

# =================================================================== GAYUNG
def gayung(L, cu, cv, s=1.0):
    """Gayung/ciduk kecil: mangkuk setengah bulat + gagang pendek miring
    ke kanan atas. Alas mangkuk menapak tanah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 75 * s, 12)
    bw, bh = 96 * u, 58 * u
    # gagang pendek: dari bibir kanan mangkuk miring ke kanan atas
    hx0, hy0 = cx + bw / 2 - 8 * u, cy - bh + 6 * u
    hx1, hy1 = cx + 78 * u, cy - 150 * u
    d.line([hx0, hy0, hx1, hy1], fill=C(BAMBOO), width=max(3, int(9 * u)))
    d.line([hx0, hy0 - 3 * u, hx1, hy1 - 3 * u], fill=C(BAMBOO_L),
           width=max(1, int(2 * u)))
    # mangkuk: setengah bawah elips, alas bulat menapak di cy, bibir di cy-bh
    d.pieslice([cx - bw / 2, cy - 2 * bh, cx + bw / 2, cy], 0, 180,
               fill=C(METAL))
    d.pieslice([cx - bw / 2 + 14 * u, cy - 2 * bh, cx + bw / 2, cy], 0, 180,
               fill=C(METAL_D))
    d.ellipse([cx - bw / 2, cy - bh - 6 * u, cx + bw / 2, cy - bh + 8 * u],
              fill=C(METAL_L))
    d.ellipse([cx - bw / 2 + 8 * u, cy - bh - 2 * u,
               cx + bw / 2 - 8 * u, cy - bh + 4 * u], fill=C(WATER))
    # rim light di tepi kiri mangkuk
    d.arc([cx - bw / 2, cy - 2 * bh, cx + bw / 2, cy], 90, 180,
          fill=C(MOON), width=max(1, int(2 * u)))

# ==================================================================== KENDI
def kendi(L, cu, cv, s=1.0):
    """Kendi tanah liat: badan bulat + alas datar, leher + mulut,
    moncong/cerat di kiri, pegangan di kanan. Duduk di tanah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 95 * s, 14)
    # badan bulat + alas datar menapak tanah
    d.ellipse([cx - 78 * u, cy - 168 * u, cx + 78 * u, cy - 2 * u], fill=C(CLAY))
    d.rectangle([cx - 46 * u, cy - 14 * u, cx + 46 * u, cy], fill=C(CLAY_D))
    # sisi kanan badan lebih gelap + garis sabuk
    d.pieslice([cx - 78 * u, cy - 168 * u, cx + 78 * u, cy - 2 * u], -60, 60,
               fill=C(CLAY_D))
    d.arc([cx - 78 * u, cy - 168 * u, cx + 78 * u, cy - 2 * u], 20, 160,
          fill=C(CLAY_D), width=max(1, int(3 * u)))
    # rim light di tepi kiri badan
    d.arc([cx - 78 * u, cy - 168 * u, cx + 78 * u, cy - 2 * u], 110, 250,
          fill=C(MOON), width=max(1, int(2 * u)))
    # leher + mulut
    d.rectangle([cx - 19 * u, cy - 218 * u, cx + 19 * u, cy - 150 * u],
                fill=C(CLAY))
    d.rectangle([cx + 10 * u, cy - 218 * u, cx + 19 * u, cy - 150 * u],
                fill=C(CLAY_D))
    d.ellipse([cx - 26 * u, cy - 228 * u, cx + 26 * u, cy - 210 * u],
              fill=C(CLAY_L))
    d.ellipse([cx - 16 * u, cy - 224 * u, cx + 16 * u, cy - 214 * u],
              fill=C(CLAY_D))
    # moncong/cerat kiri: tabung miring dari badan ke atas-kiri
    d.line([cx - 66 * u, cy - 118 * u, cx - 112 * u, cy - 188 * u],
           fill=C(CLAY), width=max(3, int(17 * u)))
    d.line([cx - 66 * u, cy - 118 * u, cx - 112 * u, cy - 188 * u],
           fill=C(CLAY_L), width=max(1, int(4 * u)))
    d.ellipse([cx - 122 * u, cy - 198 * u, cx - 102 * u, cy - 178 * u],
              fill=C(CLAY_D))
    # pegangan kanan: garis tebal melengkung leher -> badan
    d.line([cx + 16 * u, cy - 200 * u, cx + 62 * u, cy - 192 * u,
            cx + 72 * u, cy - 140 * u, cx + 56 * u, cy - 116 * u],
           fill=C(CLAY_D), width=max(2, int(8 * u)))

# ==================================================================== BAKUL
def bakul(L, cu, cv, s=1.0):
    """Bakul/keranjang anyaman bambu: badan mengerucut (atas lebih lebar),
    bibir atas, garis anyaman horizontal + vertikal terbaca."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 105 * s, 14)
    top_w, bot_w, h = 196 * u, 132 * u, 140 * u
    top_y = cy - h
    # badan trapesium
    d.polygon([(cx - bot_w / 2, cy), (cx - top_w / 2, top_y),
               (cx + top_w / 2, top_y), (cx + bot_w / 2, cy)], fill=C(ANYAM))
    # garis anyaman horizontal (lebar mengikuti trapesium)
    for k in range(1, 4):
        t = k / 4
        yy = cy - h * t
        half = (bot_w / 2 + (top_w - bot_w) / 2 * t)
        d.line([cx - half, yy, cx + half, yy], fill=C(ANYAM_D),
               width=max(1, int(3 * u)))
    # garis anyaman vertikal (mengikuti kemiringan sisi)
    for fx in (-0.30, -0.10, 0.10, 0.30):
        x0 = cx + bot_w * fx
        x1 = cx + top_w * fx
        d.line([x0, cy - 4 * u, x1, top_y + 4 * u], fill=C(ANYAM_D),
               width=max(1, int(2 * u)))
    # bibir atas: pita anyaman gelap + alas bawah
    d.rectangle([cx - top_w / 2 - 5 * u, top_y - 12 * u,
                 cx + top_w / 2 + 5 * u, top_y + 2 * u], fill=C(WOOD_MID))
    d.rectangle([cx - bot_w / 2, cy - 10 * u, cx + bot_w / 2, cy],
                fill=C(ANYAM_D))
    # rim light di tepi kiri badan
    d.line([cx - top_w / 2 + 4 * u, top_y + 6 * u,
            cx - bot_w / 2 + 4 * u, cy - 12 * u], fill=C(ANYAM_L),
           width=max(1, int(2 * u)))

# ================================================================ SAPU LIDI
def sapu_lidi(L, cu, cv, s=1.0):
    """Sapu lidi: gagang bambu tegak miring sedikit, ikatan di tengah,
    helai lidi mengembang ke bawah menapak tanah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 70 * s, 12)
    # gagang bambu: dari puncak miring sedikit ke titik ikat
    gx0, gy0 = cx - 28 * u, cy - 330 * u
    gx1, gy1 = cx + 2 * u, cy - 140 * u
    d.line([gx0, gy0, gx1, gy1], fill=C(BAMBOO), width=max(3, int(10 * u)))
    d.line([gx0 - 3 * u, gy0, gx1 - 3 * u, gy1], fill=C(BAMBOO_L),
           width=max(1, int(2 * u)))
    # ruas bambu di gagang
    d.line([cx - 20 * u, cy - 260 * u, cx - 12 * u, cy - 260 * u],
           fill=C(BAMBOO_D), width=max(1, int(3 * u)))
    # helai lidi: kipas dari titik ikat melebar ke tanah
    ix, iy = cx + 2 * u, cy - 140 * u
    d.polygon([(ix - 10 * u, iy - 8 * u), (ix + 10 * u, iy - 8 * u),
               (cx + 58 * u, cy), (cx - 58 * u, cy)], fill=C(ANYAM))
    # garis helai: dari titik ikat ke beberapa titik di alas
    for tx in (-52, -34, -17, 0, 17, 34, 52):
        d.line([ix, iy, cx + tx * u, cy - 2 * u], fill=C(ANYAM_D),
               width=max(1, int(2 * u)))
    # ikatan di tengah (pita + 2 lilitan)
    d.rectangle([ix - 16 * u, iy - 12 * u, ix + 16 * u, iy + 12 * u],
                fill=C(WOOD_D))
    d.line([ix - 16 * u, iy - 4 * u, ix + 16 * u, iy - 4 * u],
           fill=C(WOOD_MID), width=max(1, int(2 * u)))
    d.line([ix - 16 * u, iy + 4 * u, ix + 16 * u, iy + 4 * u],
           fill=C(WOOD_MID), width=max(1, int(2 * u)))

# ==================================================================== TIKAR
def tikar(L, cu, cv, s=1.0):
    """Tikar gulung berdiri tegak: gulungan silinder + ujung gulungan
    (elips berlapis) di atas, garis anyaman + 2 tali pengikat terbaca,
    alas menapak tanah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 70 * s, 12)
    w, h = 112 * u, 300 * u
    top_y = cy - h
    # badan gulungan
    d.rectangle([cx - w / 2, top_y, cx + w / 2, cy], fill=C(ANYAM))
    d.rectangle([cx + w / 2 - 14 * u, top_y, cx + w / 2, cy], fill=C(ANYAM_D))
    # garis anyaman vertikal + horizontal
    for fx in (-0.30, -0.10, 0.10, 0.30):
        d.line([cx + w * fx, top_y + 14 * u, cx + w * fx, cy - 4 * u],
               fill=C(ANYAM_D), width=max(1, int(2 * u)))
    for t in (0.28, 0.52, 0.76):
        yy = cy - h * t
        d.line([cx - w / 2, yy, cx + w / 2, yy], fill=C(ANYAM_D),
               width=max(1, int(2 * u)))
    # 2 tali pengikat (pita gelap melintang)
    for t in (0.18, 0.62):
        yy = cy - h * t
        d.rectangle([cx - w / 2, yy - 7 * u, cx + w / 2, yy + 7 * u],
                    fill=C(WOOD_D))
    # ujung gulungan di atas: elips berlapis (lapisan anyaman melingkar)
    d.ellipse([cx - w / 2, top_y - 22 * u, cx + w / 2, top_y + 22 * u],
              fill=C(ANYAM_L))
    d.ellipse([cx - w / 2 + 12 * u, top_y - 14 * u, cx + w / 2 - 12 * u,
               top_y + 14 * u], fill=C(ANYAM))
    d.ellipse([cx - w / 2 + 26 * u, top_y - 7 * u, cx + w / 2 - 26 * u,
               top_y + 7 * u], fill=C(ANYAM_D))
    # rim light di tepi kiri badan
    d.line([cx - w / 2 + 3 * u, top_y + 26 * u, cx - w / 2 + 3 * u, cy - 4 * u],
           fill=C(ANYAM_L), width=max(1, int(2 * u)))

# ============================================================= KURSI BAMBU
def kursi_bambu(L, cu, cv, s=1.0):
    """Kursi bambu kecil: 4 kaki menapak tanah, dudukan anyaman,
    sandaran pendek (2 tiang belakang + 2 bilah), palang penguat."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 100 * s, 14)
    seat_w, seat_y = 170 * u, cy - 150 * u
    # kaki belakang (lebih gelap, agak ke dalam = perspektif depan)
    # naik jadi tiang sandaran
    for fx in (-0.33, 0.33):
        lx = cx + seat_w * fx
        d.rectangle([lx - 7 * u, cy - 258 * u, lx + 7 * u, cy], fill=C(BAMBOO_D))
    # kaki depan (lebih terang)
    for fx in (-0.42, 0.42):
        lx = cx + seat_w * fx
        d.rectangle([lx - 7 * u, seat_y, lx + 7 * u, cy], fill=C(BAMBOO))
    # palang penguat antar kaki depan (dekat tanah) + antar kaki samping
    d.line([cx - seat_w * 0.42, cy - 42 * u, cx + seat_w * 0.42, cy - 42 * u],
           fill=C(BAMBOO_D), width=max(2, int(6 * u)))
    # dudukan anyaman + garis anyaman
    d.rectangle([cx - seat_w / 2 - 8 * u, seat_y - 14 * u,
                 cx + seat_w / 2 + 8 * u, seat_y + 4 * u], fill=C(ANYAM))
    for fx in (-0.30, -0.10, 0.10, 0.30):
        d.line([cx + seat_w * fx, seat_y - 14 * u, cx + seat_w * fx, seat_y + 4 * u],
               fill=C(ANYAM_D), width=max(1, int(2 * u)))
    d.line([cx - seat_w / 2 - 8 * u, seat_y - 5 * u,
            cx + seat_w / 2 + 8 * u, seat_y - 5 * u], fill=C(ANYAM_D),
           width=max(1, int(2 * u)))
    # sandaran pendek: 2 bilah horizontal antar tiang belakang
    for by in (cy - 232 * u, cy - 192 * u):
        d.rectangle([cx - seat_w * 0.33 - 7 * u, by - 9 * u,
                     cx + seat_w * 0.33 + 7 * u, by + 9 * u], fill=C(BAMBOO))
    # rim light di tiang sandaran kiri
    d.line([cx - seat_w * 0.33 - 5 * u, cy - 258 * u,
            cx - seat_w * 0.33 - 5 * u, seat_y], fill=C(BAMBOO_L),
           width=max(1, int(2 * u)))

# ============================================================== PENERANGAN
def petromak(L, cu, cv, s=1.0):
    """Lampu minyak petromak: tangki logam + kaca menyala amber + tudung
    kerucut di atas, duduk di tanah. Nyala hangat dari dalam kaca."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 85 * s, 12)
    # tangki: badan logam membulat + kaki ring + tutup isi minyak
    d.ellipse([cx - 52 * u, cy - 62 * u, cx + 52 * u, cy - 6 * u], fill=C(METAL_DK))
    d.rectangle([cx - 52 * u, cy - 48 * u, cx + 52 * u, cy - 6 * u], fill=C(METAL))
    d.rectangle([cx - 52 * u, cy - 20 * u, cx + 52 * u, cy - 6 * u], fill=C(METAL_DK))
    d.rectangle([cx - 56 * u, cy - 10 * u, cx + 56 * u, cy], fill=C(METAL_DK))
    d.line([cx - 52 * u, cy - 48 * u, cx + 52 * u, cy - 48 * u],
           fill=C(MOON), width=max(1, int(2 * u)))
    # tutup pengisi minyak di sisi kanan tangki
    d.rectangle([cx + 52 * u, cy - 44 * u, cx + 66 * u, cy - 30 * u], fill=C(METAL_LT))
    # glow dulu, lalu kaca menyala di atas tangki
    gx, gy = cx, cy - 118 * u
    _glow(L, gx, gy, 150 * s)
    d.polygon([(cx - 30 * u, cy - 62 * u), (cx - 38 * u, cy - 148 * u),
               (cx + 38 * u, cy - 148 * u), (cx + 30 * u, cy - 62 * u)],
              fill=C(AMBER_LIT))
    # nyala api di dalam kaca (tetes amber tua + inti terang)
    d.polygon([(cx, cy - 148 * u), (cx - 13 * u, cy - 100 * u),
               (cx, cy - 78 * u), (cx + 13 * u, cy - 100 * u)],
              fill=C(AMBER_DEEP))
    d.ellipse([cx - 6 * u, cy - 116 * u, cx + 6 * u, cy - 92 * u], fill=C(AMBER))
    # bingkai kaca (tiang tipis kiri-kanan) + tudung kerucut di atas
    d.line([cx - 36 * u, cy - 62 * u, cx - 42 * u, cy - 152 * u],
           fill=C(METAL_DK), width=max(2, int(4 * u)))
    d.line([cx + 36 * u, cy - 62 * u, cx + 42 * u, cy - 152 * u],
           fill=C(METAL_DK), width=max(2, int(4 * u)))
    d.polygon([(cx - 52 * u, cy - 152 * u), (cx, cy - 196 * u),
               (cx + 52 * u, cy - 152 * u)], fill=C(METAL))
    d.line([cx - 52 * u, cy - 152 * u, cx, cy - 196 * u],
           fill=C(MOON), width=max(1, int(2 * u)))
    # gagang pembawa di atas tudung + kenop kecil
    d.arc([cx - 18 * u, cy - 224 * u, cx + 18 * u, cy - 188 * u], 180, 360,
          fill=C(METAL_LT), width=max(2, int(4 * u)))
    d.ellipse([cx - 5 * u, cy - 201 * u, cx + 5 * u, cy - 191 * u], fill=C(METAL_LT))

# ===================================================================== OBOR
def obor(L, cu, cv, s=1.0):
    """Obor bambu: tongkat bambu tegak menancap di tanah, ujung atas
    terbungkus kain + api amber kecil. Bara kain terbaca gelap di
    bawah api."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 42 * s, 10)
    top_y = cy - 300 * u
    # tongkat bambu (ruas-ruas) menancap sampai ke tanah
    d.rectangle([cx - 9 * u, top_y, cx + 9 * u, cy], fill=C(BAMBOO))
    d.rectangle([cx + 3 * u, top_y, cx + 9 * u, cy], fill=C(BAMBOO_D))
    for ry in (0.30, 0.55, 0.80):
        yy = cy - 300 * u * ry
        d.line([cx - 9 * u, yy, cx + 9 * u, yy], fill=C(BAMBOO_D),
               width=max(2, int(3 * u)))
    # ujung tongkat runcing menancap (segitiga kecil di bawah tanah)
    d.polygon([(cx - 9 * u, cy - 6 * u), (cx + 9 * u, cy - 6 * u),
               (cx, cy + 4 * u)], fill=C(BAMBOO_D))
    # kain pembungkus di ujung atas (gulungan gelap + lilitan tali)
    d.ellipse([cx - 26 * u, top_y - 52 * u, cx + 26 * u, top_y + 6 * u],
              fill=C(KAIN))
    d.ellipse([cx - 26 * u, top_y - 52 * u, cx + 26 * u, top_y - 30 * u],
              fill=C(KAIN_D))
    d.line([cx - 24 * u, top_y - 34 * u, cx + 24 * u, top_y - 34 * u],
           fill=C(TALI_L), width=max(2, int(3 * u)))
    d.line([cx - 22 * u, top_y - 16 * u, cx + 22 * u, top_y - 16 * u],
           fill=C(TALI_L), width=max(2, int(3 * u)))
    # api amber kecil di atas kain (glow tipis + lidah api)
    fx, fy = cx, top_y - 62 * u
    _glow(L, fx, fy, 110 * s)
    d.polygon([(fx, fy - 34 * u), (fx - 16 * u, fy + 8 * u),
               (fx, fy + 22 * u), (fx + 16 * u, fy + 8 * u)],
              fill=C(AMBER_DEEP))
    d.polygon([(fx, fy - 18 * u), (fx - 8 * u, fy + 6 * u),
               (fx, fy + 16 * u), (fx + 8 * u, fy + 6 * u)],
              fill=C(AMBER))

# =================================================================== SENTER
def senter(L, cu, cv, s=1.0):
    """Senter tergeletak horizontal di tanah: badan silinder + kepala
    lensa menyala di kanan, kerucut cahaya redup mengarah ke kanan.
    Kerucut digambar di layer RGBA terpisah + alpha_composite."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 115 * s, 11)
    body_y = cy - 18 * u
    # badan silinder (kiri) + alur grip + tombol
    d.rounded_rectangle([cx - 110 * u, body_y - 16 * u, cx + 30 * u, body_y + 16 * u],
                        radius=int(14 * u), fill=C(METAL_DK))
    d.rounded_rectangle([cx - 110 * u, body_y - 16 * u, cx + 30 * u, body_y - 6 * u],
                        radius=int(10 * u), fill=C(METAL))
    for gx in (-80, -55, -30):
        d.line([cx + gx * u, body_y - 14 * u, cx + gx * u, body_y + 14 * u],
               fill=C((40, 40, 44)), width=max(2, int(3 * u)))
    d.rounded_rectangle([cx - 20 * u, body_y - 22 * u, cx + 6 * u, body_y - 14 * u],
                        radius=int(4 * u), fill=C(AMBER_DEEP))
    # kepala lensa (kanan): ring logam + kaca menyala amber
    d.rectangle([cx + 30 * u, body_y - 24 * u, cx + 78 * u, body_y + 24 * u],
                fill=C(METAL))
    d.rectangle([cx + 30 * u, body_y - 24 * u, cx + 40 * u, body_y + 24 * u],
                fill=C(METAL_DK))
    d.ellipse([cx + 66 * u, body_y - 20 * u, cx + 82 * u, body_y + 20 * u],
              fill=C(AMBER_LIT))
    d.ellipse([cx + 70 * u, body_y - 12 * u, cx + 78 * u, body_y + 12 * u],
              fill=C((255, 225, 160)))
    _glow(L, cx + 78 * u, body_y, 120 * s)
    # kerucut cahaya ke kanan: layer RGBA terpisah, alpha rendah
    layer = Image.new("RGBA", (L.W, L.H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(layer)
    dl.polygon([(cx + 80 * u, body_y - 16 * u), (cx + 80 * u, body_y + 16 * u),
                (cx + 340 * u, body_y + 78 * u), (cx + 340 * u, body_y - 78 * u)],
               fill=(255, 190, 100, 42))
    dl.polygon([(cx + 80 * u, body_y - 10 * u), (cx + 80 * u, body_y + 10 * u),
                (cx + 240 * u, body_y + 42 * u), (cx + 240 * u, body_y - 42 * u)],
               fill=(255, 200, 120, 55))
    L.img.alpha_composite(layer)

# ============================================================== LAINNYA
def tali_tambang(L, cu, cv, s=1.0):
    """Gulungan tali tambang: tumpukan lingkaran konsentris di tanah,
    serat tali terbaca dari garis-garis lengkung + ujung tali menjuntai
    ke kanan. Alas menapak."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 115 * s, 11)
    # alas gulungan (elips pipih selebar gulungan, dasar tumpukan)
    d.ellipse([cx - 88 * u, cy - 34 * u, cx + 88 * u, cy], fill=C(TALI_D))
    # lingkaran konsentris (dari luar ke dalam, makin terang)
    for k, (rx, col) in enumerate((
            (88, TALI), (70, TALI_L), (52, TALI), (34, TALI_L), (18, TALI))):
        ry = rx * 0.42
        d.ellipse([cx - rx * u, cy - 62 * u - ry, cx + rx * u, cy - 62 * u + ry],
                  fill=C(col))
        d.ellipse([cx - rx * u, cy - 62 * u - ry, cx + rx * u, cy - 62 * u + ry],
                  outline=C(TALI_D), width=max(1, int(2 * u)))
    # lubang tengah gulungan (gelap)
    d.ellipse([cx - 10 * u, cy - 66 * u, cx + 10 * u, cy - 58 * u], fill=C(WOOD_D))
    # serat tali: garis lengkung mengikuti lingkaran luar
    for a0 in (200, 250, 300, 340):
        x0 = cx + 78 * u * math.cos(math.radians(a0))
        y0 = cy - 62 * u + 33 * u * math.sin(math.radians(a0))
        x1 = cx + 78 * u * math.cos(math.radians(a0 + 28))
        y1 = cy - 62 * u + 33 * u * math.sin(math.radians(a0 + 28))
        d.line([x0, y0, x1, y1], fill=C(TALI_D), width=max(1, int(2 * u)))
    # ujung tali menjuntai ke kanan, menyentuh tanah
    d.line([cx + 88 * u, cy - 40 * u, cx + 130 * u, cy - 26 * u,
            cx + 150 * u, cy - 6 * u], fill=C(TALI_L),
           width=max(3, int(6 * u)))

# =========================================================== GEROBAK DORONG
def gerobak_dorong(L, cu, cv, s=1.0):
    """Gerobak dorong / angkringan dorong: bak kayu + 2 gagang ke belakang
    + 1 roda depan + 2 kaki belakang menapak tanah."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 175 * s, 11)
    # bak: dinding depan + sisi + lis atas (alas bak di atas roda/kaki)
    bak_y0, bak_y1 = cy - 150 * u, cy - 70 * u
    d.rectangle([cx - 130 * u, bak_y0, cx + 90 * u, bak_y1], fill=C(WOOD_MID))
    d.rectangle([cx - 130 * u, bak_y0, cx - 116 * u, bak_y1], fill=C(WOOD_D))
    d.rectangle([cx - 130 * u, bak_y0, cx + 90 * u, bak_y0 + 10 * u], fill=C(WOOD_L))
    # papan vertikal bak + isi bak (barang gelap + kain penutup)
    px = cx - 130 * u + 26 * u
    while px < cx + 90 * u:
        d.line([px, bak_y0 + 10 * u, px, bak_y1], fill=C(WOOD_D),
               width=max(1, int(2 * u)))
        px += 26 * u
    d.rectangle([cx - 118 * u, bak_y0 - 22 * u, cx + 78 * u, bak_y0], fill=C(GONI_D))
    d.ellipse([cx - 100 * u, bak_y0 - 40 * u, cx - 40 * u, bak_y0 - 14 * u],
              fill=C(GONI))
    d.ellipse([cx - 20 * u, bak_y0 - 34 * u, cx + 40 * u, bak_y0 - 12 * u],
              fill=C(GONI_L))
    # 2 gagang ke belakang (kiri, miring ke atas) + pegangan
    for gy in (-118, -88):
        d.line([cx - 130 * u, cy + gy * u, cx - 215 * u, cy + (gy - 22) * u],
               fill=C(WOOD_L), width=max(3, int(7 * u)))
    d.line([cx - 215 * u, cy - 140 * u, cx - 215 * u, cy - 110 * u],
           fill=C(WOOD_D), width=max(3, int(7 * u)))
    # 2 kaki belakang menapak tanah (di bawah bak kiri) — WOOD_L
    # supaya keduanya terbaca di tanah gelap, tidak menyatu jadi satu
    for fx in (-120, -64):
        d.rectangle([cx + fx * u - 5 * u, bak_y1, cx + fx * u + 5 * u, cy],
                    fill=C(WOOD_L))
    # 1 roda depan (kanan) menapak tanah + jari-jari + as
    wx, wy = cx + 62 * u, cy - 26 * u
    d.ellipse([wx - 30 * u, wy - 30 * u, wx + 30 * u, wy + 30 * u],
              fill=C((20, 20, 24)))
    d.ellipse([wx - 18 * u, wy - 18 * u, wx + 18 * u, wy + 18 * u],
              fill=C(METAL_DK))
    d.line([wx - 16 * u, wy, wx + 16 * u, wy], fill=C(METAL),
           width=max(2, int(3 * u)))
    d.line([wx, wy - 16 * u, wx, wy + 16 * u], fill=C(METAL),
           width=max(2, int(3 * u)))
    d.ellipse([wx - 6 * u, wy - 6 * u, wx + 6 * u, wy + 6 * u], fill=C(METAL_LT))
    # penyangga bak ke roda (garpu)
    d.line([cx + 40 * u, bak_y1, wx - 8 * u, wy - 10 * u],
           fill=C(WOOD_D), width=max(3, int(6 * u)))

# ==================================================================== KARUNG
def karung(L, cu, cv, s=1.0):
    """Karung goni duduk di tanah: badan mengembung + ujung atas terikat
    tali + jahitan putus-putus tipis di badan."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 95 * s, 11)
    # badan mengembung (elips lebar, bawah rata di tanah)
    d.ellipse([cx - 78 * u, cy - 138 * u, cx + 78 * u, cy + 2 * u], fill=C(GONI))
    d.rectangle([cx - 78 * u, cy - 60 * u, cx + 78 * u, cy], fill=C(GONI))
    d.ellipse([cx - 78 * u, cy - 18 * u, cx + 78 * u, cy + 2 * u], fill=C(GONI_D))
    # sisi kanan lebih gelap: busur tebal mengikuti tepi kanan (bukan
    # elips penuh — elips penuh terbaca seperti lubang/pintu gelap)
    d.arc([cx + 34 * u, cy - 138 * u, cx + 78 * u, cy + 2 * u], 270, 90,
          fill=C(GONI_D), width=max(3, int(8 * u)))
    d.arc([cx - 78 * u, cy - 138 * u, cx + 78 * u, cy + 2 * u], 90, 200,
          fill=C(GONI_L), width=max(2, int(3 * u)))
    # lipatan goni (garis lengkung vertikal tipis)
    for dx in (-40, 0, 40):
        d.arc([cx + dx * u - 22 * u, cy - 120 * u, cx + dx * u + 22 * u, cy - 10 * u],
              200, 340, fill=C(GONI_D), width=max(1, int(2 * u)))
    # jahitan putus-putus horizontal di badan (2 baris)
    for jy in (-96, -44):
        xx = cx - 62 * u
        while xx < cx + 62 * u:
            d.line([xx, cy + jy * u, xx + 10 * u, cy + jy * u],
                   fill=C(GONI_D), width=max(1, int(2 * u)))
            xx += 18 * u
    # leher mengerucut + ikatan tali di atas
    d.polygon([(cx - 44 * u, cy - 128 * u), (cx - 18 * u, cy - 168 * u),
               (cx + 18 * u, cy - 168 * u), (cx + 44 * u, cy - 128 * u)],
              fill=C(GONI))
    d.rectangle([cx - 24 * u, cy - 172 * u, cx + 24 * u, cy - 156 * u], fill=C(TALI))
    d.line([cx - 24 * u, cy - 164 * u, cx + 24 * u, cy - 164 * u],
           fill=C(TALI_D), width=max(2, int(3 * u)))
    # ujung kain mencuat di atas ikatan (2 lipatan kecil)
    d.polygon([(cx - 16 * u, cy - 172 * u), (cx - 8 * u, cy - 196 * u),
               (cx + 2 * u, cy - 172 * u)], fill=C(GONI_L))
    d.polygon([(cx + 2 * u, cy - 172 * u), (cx + 12 * u, cy - 190 * u),
               (cx + 20 * u, cy - 172 * u)], fill=C(GONI))

# ================================================================== registri
BENDA_KAMPUNG = {
    "parang": parang,
    "cangkul": cangkul,
    "golok": golok,
    "arit": arit,
    "kapak": kapak,
    "linggis": linggis,
    "garpu_tanah": garpu_tanah,
    "ember": ember,
    "gayung": gayung,
    "kendi": kendi,
    "bakul": bakul,
    "sapu_lidi": sapu_lidi,
    "tikar": tikar,
    "kursi_bambu": kursi_bambu,
    "petromak": petromak,
    "obor": obor,
    "senter": senter,
    "tali_tambang": tali_tambang,
    "gerobak_dorong": gerobak_dorong,
    "karung": karung,
}


# ============================================================== harness uji
if __name__ == "__main__":
    import os
    import sys

    import numpy as np

    HERE = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, HERE)
    from latar_horor import Latar  # noqa: E402  (hanya di harness uji)

    OUT = os.path.join(HERE, "frames-benda")
    os.makedirs(OUT, exist_ok=True)

    def _red_pixels(img):
        """Hitung piksel merah-darah: R>180, G<70, B<70."""
        arr = np.array(img.convert("RGB"))
        mask = (arr[:, :, 0] > 180) & (arr[:, :, 1] < 70) & (arr[:, :, 2] < 70)
        return int(mask.sum())

    total_red = 0
    for name, fn in BENDA_KAMPUNG.items():
        for orient, (W, H, cv) in {
            "portrait": (1080, 1920, 0.82),
            "landscape": (1920, 1080, 0.82),
        }.items():
            L = Latar(W, H)
            L.sky()
            L.stars(60, seed=7)
            L.moon(0.78, 0.13, 60)
            L.ground()
            fn(L, 0.5, cv, s=1.0)
            path = os.path.join(OUT, f"benda-{name}-{orient}.png")
            L.img.save(path)
            n_red = _red_pixels(L.img)
            total_red += n_red
            print(f"{name:15s} {orient:9s} red={n_red}  {path}")
    print(f"OK 40 frame | total piksel merah-darah: {total_red}")

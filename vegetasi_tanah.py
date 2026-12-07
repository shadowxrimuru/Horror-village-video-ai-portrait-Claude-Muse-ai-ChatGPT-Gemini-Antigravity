#!/usr/bin/env python3
"""Vegetasi tanah — Horror Village v1.9 (modul vegetasi_tanah).

4 vegetasi tanah contoh (versi gratis; 7 lengkap di versi berbayar) kampung malam digambar dengan KODE (Python + PIL),
tanpa generator gambar AI. Modul ini TIDAK mengimpor latar_horor di
top-level (menghindari circular import — latar_horor.py yang akan
mengimpor modul ini); ia hanya memakai objek Latar yang dilewatkan
(L.x, L.y, L.L, L.contact_shadow) + konstanta warna LOKAL di bawah.

Konvensi (sama seperti benda_api.py v1.9):
- Tiap vegetasi = satu fungsi `nama(L, cu, cv, s=1.0)`; (cu, cv) =
  TENGAH alas di garis tanah; s = skala. Semua panjang desain dalam
  satuan H/1920; di dalam fungsi dikali `u = L.s * s` menjadi px kanvas.
- WAJIB: bentuk khas terbaca + L.contact_shadow() di alas. Semua
  menapak tanah. TIDAK ADA yang melayang.
- 0 piksel merah-darah: tidak ada warna dengan R>180, G<70, B<70.
  Hijau malam, daun kering, batu abu, air biru gelap — semua aman.
- Tanpa watermark, tanpa orang. Deterministik: tidak ada random.
- MELENGKAPI latar tanah kampung malam, BUKAN mengganti pohon pisang
  patokan. Beda dari yang sudah ada di Latar: grass_tufts() hanya 3
  helai lurus per rumpun dan tersebar acak di sepanjang jalan;
  bush() semak kecil 5 elips; big_rock() satu batu besar. Modul ini
  menambah varian yang BERBEDA: rumpun rapat, ilalang tinggi condong,
  semak lebar berlapis, alang-alang beruas + malai, batu kecil
  tersebar, daun gugur, genangan air.
"""
from PIL import Image, ImageDraw
import math

# ---------------------------------------------------------------- palet lokal
GRASS_D = (30, 55, 28)
GRASS = (52, 88, 44)
GRASS_L = (120, 140, 70)
GRASS_PALE = (168, 178, 110)
STEM = (44, 72, 38)
STEM_D = (30, 50, 28)
PLUME = (205, 205, 185)         # malai alang-alang: putih-pucat, bukan merah
PLUME_D = (170, 170, 150)
LEAF_DRY = (140, 110, 60)
LEAF_DRY_D = (110, 84, 44)
LEAF_DRY_L = (168, 138, 82)
STONE = (104, 104, 100)
STONE_D = (58, 56, 52)
STONE_L = (150, 150, 146)
WATER = (24, 28, 48)
WATER_L = (36, 44, 76)
MOON = (180, 190, 220)          # pantulan bulan: kebiruan, tanpa putih silau
TWIG = (64, 44, 28)




# ---------------------------------------------------------------- helper
def _blade(d, x0, y0, x1, y1, bend, color, w):
    """Helai rumput melengkung halus: kurva Bezier kuadratik dari
    pangkal ke ujung, titik kontrol = tengah + `bend` (px kanvas).
    Disampel 6 titik supaya tidak ada tekukan tajam di tengah."""
    cx0 = x0 + (x1 - x0) * 0.5 + bend
    cy0 = y0 + (y1 - y0) * 0.5
    pts = []
    for k in range(7):
        t = k / 6
        mt = 1 - t
        px = mt * mt * x0 + 2 * mt * t * cx0 + t * t * x1
        py = mt * mt * y0 + 2 * mt * t * cy0 + t * t * y1
        pts.append((px, py))
    d.line(pts, fill=C(color), width=w)


def _flat_leaf(d, cx, cy, w, h, angle_deg, color, vein=True, u=1.0):
    """Daun pipih menempel tanah: elips diputar `angle_deg` + urat tengah.
    (cx, cy) = tengah daun; w = panjang, h = lebar (px kanvas)."""
    n = 16
    a = math.radians(angle_deg)
    ca, sa = math.cos(a), math.sin(a)
    pts = []
    for k in range(n + 1):
        t = 2 * math.pi * k / n
        px, py = (w / 2) * math.cos(t), (h / 2) * math.sin(t)
        pts.append((cx + px * ca - py * sa, cy + px * sa + py * ca))
    d.polygon(pts, fill=C(color))
    if vein:
        ex, ey = (w / 2 - 3 * u) * ca, (w / 2 - 3 * u) * sa
        d.line([(cx - ex, cy - ey), (cx + ex, cy + ey)],
               fill=C(LEAF_DRY_D), width=max(1, int(2 * u)))


# ============================================================== VEGETASI
def rumput(L, cu, cv, s=1.0):
    """Rumpun rumput pendek, RAPAT: 11 helai pendek melengkung dalam
    satu rumpun utuh (lebar ~120, tinggi ~60). Beda dari grass_tufts()
    Latar: itu hanya 3 helai lurus per titik dan tersebar acak di
    sepanjang jalan; ini satu rumpun padat dengan helai menekuk ke
    kiri-kanan dan ujung lebih terang."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 75 * s, 10)
    # (geser pangkal, tinggi, condong ujung, lengkung tengah, warna)
    blades = (
        (-52, 34, -16, -8, GRASS_D), (-42, 48, -12, -6, GRASS),
        (-32, 58, -8, -4, GRASS_L), (-22, 44, -4, -3, GRASS),
        (-12, 56, -2, -2, GRASS_D), (0, 60, 0, 0, GRASS_L),
        (12, 54, 3, 2, GRASS), (22, 46, 6, 3, GRASS_D),
        (32, 57, 10, 5, GRASS_L), (42, 46, 14, 7, GRASS),
        (52, 32, 18, 9, GRASS_D),
    )
    for dx, h, lean, bend, col in blades:
        _blade(d, cx + dx * u, cy, cx + (dx + lean) * u, cy - h * u,
               bend * u, col, max(2, int(4 * u)))
    # ujung pucat tipis pada 3 helai tengah (cahaya bulan)
    for dx, h, lean in ((-32, 58, -8), (0, 60, 0), (32, 57, 10)):
        tx, ty = cx + (dx + lean) * u, cy - h * u
        d.line([(tx, ty), (tx + 2 * u, ty - 6 * u)],
               fill=C(GRASS_PALE), width=max(1, int(2 * u)))


def ilalang(L, cu, cv, s=1.0):
    """Rumput tinggi bergoyang: 6 helai tinggi (~230) condong tetap ke
    kanan + ujung berbunga pucat tipis. Gambar STATIS dengan lean tetap;
    goyangnya urusan animasi, bukan modul ini."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 80 * s, 10)
    # (geser pangkal, tinggi, condong ujung, lengkung tengah, warna)
    blades = (
        (-34, 170, 22, 12, GRASS_D), (-20, 210, 34, 18, GRASS),
        (-8, 232, 44, 24, GRASS_L), (6, 218, 52, 28, GRASS),
        (20, 196, 58, 30, GRASS_D), (34, 158, 62, 32, GRASS),
    )
    for dx, h, lean, bend, col in blades:
        bx = cx + dx * u
        _blade(d, bx, cy, bx + lean * u, cy - h * u,
               bend * u, col, max(2, int(4 * u)))
        # ujung berbunga pucat: kipas 3 garis tipis dari ujung helai
        tx, ty = bx + lean * u, cy - h * u
        for fx, fy in ((-6, -14), (0, -18), (6, -14)):
            d.line([(tx, ty), (tx + fx * u, ty + fy * u)],
                   fill=C(PLUME_D), width=max(1, int(2 * u)))
        d.ellipse([tx - 3 * u, ty - 20 * u, tx + 3 * u, ty - 12 * u],
                  fill=C(PLUME))


def semak(L, cu, cv, s=1.0):
    """Semak lebat rendah: LEBAR (~280) berlapis 2–3 massa daun + ranting
    mencuat. Beda dari bush() Latar: itu semak kecil (150x70, 5 elips
    satu lapis + 3 helai); ini 3 lapis massa (belakang gelap, tengah,
    depan terang) + ranting kayu."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 160 * s, 11)
    w, h = 280 * u, 100 * u
    # lapis belakang (gelap): 3 massa besar
    for dx, dy, rw, rh in ((-0.34, -0.30, 0.32, 0.48), (0.0, -0.42, 0.36, 0.58),
                           (0.34, -0.30, 0.32, 0.48)):
        d.ellipse([cx + dx * w - rw * w, cy + dy * h - rh * h,
                   cx + dx * w + rw * w, cy + dy * h + rh * h],
                  fill=C(GRASS_D))
    # lapis tengah: 4 massa sedang
    for dx, dy, rw, rh in ((-0.42, -0.12, 0.26, 0.36), (-0.14, -0.22, 0.28, 0.42),
                           (0.16, -0.22, 0.28, 0.42), (0.42, -0.12, 0.26, 0.36)):
        d.ellipse([cx + dx * w - rw * w, cy + dy * h - rh * h,
                   cx + dx * w + rw * w, cy + dy * h + rh * h],
                  fill=C(GRASS))
    # lapis depan: 3 massa kecil di bawah (hijau tengah, bukan terang —
    # lapis terang penuh membentuk pita datar yang terbaca seperti awan)
    for dx, dy, rw, rh in ((-0.24, -0.05, 0.20, 0.26), (0.05, -0.08, 0.22, 0.28),
                           (0.30, -0.04, 0.18, 0.24)):
        d.ellipse([cx + dx * w - rw * w, cy + dy * h - rh * h,
                   cx + dx * w + rw * w, cy + dy * h + rh * h],
                  fill=C(GRASS))
    # bintik cahaya bulan kecil di atas massa tengah (bukan pita)
    for dx, dy in ((-0.10, -0.55), (0.12, -0.62), (0.28, -0.45)):
        d.ellipse([cx + dx * w - 3 * u, cy + dy * h - 2 * u,
                   cx + dx * w + 3 * u, cy + dy * h + 2 * u],
                  fill=C(GRASS_PALE))
    # ranting kayu mencuat dari DALAM semak (pangkal di tengah massa,
    # bukan di atas puncak — pangkal di atas puncak terbaca melayang)
    for dx, lean, hh in ((-0.28, -10, 42), (0.02, 4, 54), (0.30, 12, 38)):
        d.line([(cx + dx * w, cy - h * 0.55),
                (cx + dx * w + lean * u, cy - h * 0.55 - hh * u)],
               fill=C(TWIG), width=max(2, int(3 * u)))




def batu_kecil(L, cu, cv, s=1.0):
    """Kelompok 3 batu kecil / kerikil tersebar di tanah (lebar total
    ~180, tinggi ~28). Beda dari big_rock() Latar: itu SATU batu besar
    (120x55, poligon runcing); ini 3 batu kecil terpisah, masing-masing
    poligon tak beraturan + garis tepi atas terang."""
    d = ImageDraw.Draw(L.img)
    cx, cy = L.x(cu), L.y(cv)
    u = L.s * s
    L.contact_shadow(cu, cv, 105 * s, 9)
    # (geser x, lebar, tinggi, miring)
    stones = ((-58, 52, 22, -8), (6, 66, 30, 6), (62, 40, 18, -4))
    for dx, w, h, tilt in stones:
        sx = cx + dx * u
        pts = [(sx - w * u / 2, cy),
               (sx - w * u * 0.34, cy - h * u),
               (sx + w * u * 0.10, cy - h * u * 0.92),
               (sx + w * u * 0.38, cy - h * u * 0.55),
               (sx + w * u / 2, cy)]
        d.polygon(pts, fill=C(STONE))
        # sisi kanan lebih gelap + tepi atas terang (cahaya bulan)
        d.polygon([(sx + w * u * 0.10, cy - h * u * 0.92),
                   (sx + w * u * 0.38, cy - h * u * 0.55),
                   (sx + w * u / 2, cy),
                   (sx + w * u * 0.18, cy)],
                  fill=C(STONE_D))
        d.line([(sx - w * u * 0.34, cy - h * u),
                (sx + w * u * 0.10, cy - h * u * 0.92)],
               fill=C(STONE_L), width=max(1, int(2 * u)))






# ============================================================== registri
VEGETASI_TANAH = {
    "rumput": rumput,
    "ilalang": ilalang,
    "semak": semak,
    "batu_kecil": batu_kecil,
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

    def count_blood_red(path):
        """Hitung piksel merah-darah (R>180, G<70, B<70) di sebuah PNG."""
        arr = np.array(Image.open(path).convert("RGB")).astype(int)
        mask = (arr[..., 0] > 180) & (arr[..., 1] < 70) & (arr[..., 2] < 70)
        return int(mask.sum())

    total_bad = 0
    for name, fn in VEGETASI_TANAH.items():
        for orient, (W, H) in (("portrait", (1080, 1920)),
                               ("landscape", (1920, 1080))):
            L = Latar(W, H)
            L.sky()
            L.stars(60, seed=7)
            L.moon(0.78, 0.13, 60)
            L.ground()
            fn(L, 0.5, 0.82, s=1.0)
            path = os.path.join(OUT, f"veg-{name}-{orient}.png")
            L.img.save(path)
            bad = count_blood_red(path)
            total_bad += bad
            print(f"{name:12s} {orient:9s} merah-darah={bad}  -> {path}")
    print(f"TOTAL merah-darah: {total_bad}  (14 frame)")
    print("OK" if total_bad == 0 else "GAGAL: ada piksel merah-darah!")

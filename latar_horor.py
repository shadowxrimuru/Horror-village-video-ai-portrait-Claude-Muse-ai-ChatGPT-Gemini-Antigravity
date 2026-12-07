#!/usr/bin/env python3
"""Pustaka benda latar — Horror Village v1.9.

v1.8: 6 item memakai gambar aset (PNG transparan) di `aset/` pada versi lengkap; VERSI GRATIS ini tidak menyertakan `aset/` sehingga semua fungsi memakai gambar-kode v1.7 (library tidak pernah rusak).
PATOKAN POHON (lihat bawah): rumpun pisang utama (u=0,917, v=0,677)
s=0,95 + kecil (u=0,838, v=0,648) s=0,55 di KANAN jalan; bulan bebas
(u=0,769, v=0,130) — TIDAK digeser, TIDAK ditutup tajuk.

v1.8 (lanjutan): 28 BANGUNAN KODE contoh pada versi gratis ini — 10 rumah jadul
(`rumah_jadul.py`, dict RUMAH_JADUL), 10 rumah modern (`rumah_modern.py`,
dict RUMAH_MODERN), 8 bangunan lain (`bangunan_lain.py`, dict
BANGUNAN_LAIN: masjid/mushola, pos ronda, warung, saung, balai desa,
sekolah, lumbung). Versi lengkap: 70 bangunan. Registry gabungan `BANGUNAN`
di bawah; tiap bangunan = fungsi `nama(L, cu, cv, s=1.0)` — (cu, cv)
tengah alas di garis tanah, s skala — menapak + bayangan kontak, 0
piksel merah-darah, deterministik. Dipakai di scene jalan malam
(`build_road_bg`) bersama patokan pohon di atas.

v1.9: 20 BENDA KAMPUNG kode (`benda_kampung.py`, dict
BENDA_KAMPUNG: 7 alat kerja, 7 benda rumah, 6 penerangan/lainnya) + 4
VEGETASI TANAH contoh (`vegetasi_tanah.py`, dict VEGETASI_TANAH) — diimpor di
bawah dengan fallback {} bila modul tidak ada. Registry gabungan
`BANGUNAN` (28 kunci) TIDAK DIUBAH isinya.

Gambar latar kampung malam 2D datar dengan KODE (Python + PIL), tanpa
generator gambar AI. Dipakai skill horor portrait (1080x1920) maupun
landscape (1920x1080): SEMUA posisi ditulis dalam FRAKSI kanvas (u = x/W,
v = y/H) dan SEMUA panjang dalam satuan tinggi kanvas (s = H/1920), jadi
satu fungsi yang sama menghasilkan komposisi yang sama persis di kedua
orientasi — hanya skala yang menyesuaikan.

Objek yang digambar (semua dengan kode, tanpa generator gambar AI):
- Dasar: langit gradien, bintang, bulan, siluet pepohonan jauh, palem,
  tanah, jalan tanah melengkung + titik lenyap, rumah papan, pagar bambu,
  pagar kayu rendah, rumpun pisang, rumput liar, lentera (meja teras),
  daun pisang sudut, dinding rumah + pintu + jendela 4-kotak.
- Lentera bambu gantung berayun di tiang pagar (hook); bulan di balik
  tajuk (DITOLAK sebagai patokan — lihat PATOKAN_POHON di bawah).
- Digambar ulang lebih rapih: daun pisang (bilah daun melengkung dengan
  ujung meruncing + tulang tengah + urat samping; ujung daun TIDAK BOLEH
  terpotong tepi frame), pohon palem (tajuk menjuntai, bukan garis
  kipas), rumah panggung (tambah tiang panggung + tangga).
- Baru: pohon rindang berakar (akar TERLIHAT di tanah), rumpun bambu,
  semak, batu besar, gerbang bambu, tiang lampu jalan, sumur tua
  (penutup kayu + katrol + tali + ember), pemakaman (nisan 3 bentuk +
  pagar rendah), jam dinding bundar, tikar, bangku bambu, rak + guci,
  peralatan gantung, ubin + keran kamar mandi, panci + uap, lampu
  minyak meja, kunang-kunang, awan gelap, bayangan kontak.

Aturan menapak (WAJIB, prinsip menapak): setiap objek yang berdiri di tanah
HARUS punya (a) pangkal tepat di garis tanah/horizon-nya, (b) bayangan
kontak (elips gelap, opacity 20-40%) tepat di bawah titik sentuhnya,
(c) TIDAK ADA yang melayang — lentera HARUS punya tali + tiang gantungan
yang jelas, pagar HARUS menapak (tiang sampai tanah), rumah HARUS duduk
di tanah / di atas tiang panggung yang menapak.

PATOKAN POHON: penempatan pohon yang dipakai skill ini.
  Patokan: rumpun di KANAN jalan, pangkal di garis horizon,
    utama (u=0.917, v=0.677) skala 0.95 + kecil (u=0.838, v=0.648)
    skala 0.55; bulan BEBAS di kanan atas (u=0.769, v=0.130) r=95 px
    portrait — TIDAK tertutup tajuk; jalan + tokoh bebas di kiri-tengah;
    pohon TIDAK menutupi jendela menyala (rumpun kecil di sisi LUAR
    rumpun utama, bukan di depan jendela).
  Ditolak: satu pohon raksasa skala 2.0 di TENGAH (u=0.602,
    v=0.672), batang TEPAT di tengah jalan (centerline), tajuk selebar
    ~1150 px menutupi bulan setengah + memaksa rumah kanan digeser.
  Pohon pisang sebagai SUMBU hanya bila ceritanya memang tentang pohon
  itu: sumbu = rumpun di horizon kanan + makhluk di samping batangnya,
  BUKAN pohon raksasa di tengah jalan.
  Konsistensi antar shot: SATU latar jalan dipakai ulang di semua shot
  jalan dalam satu serial — posisi pohon, rumah, pagar, dan titik lenyap
  TIDAK berubah antar shot (hanya tokoh + kabut + jendela yang berubah).

Palet malam: 0 piksel merah-darah —
  tidak ada warna dengan R>180, G<70, B<70 di pustaka ini. Merah-marun
  (88,16,28) hanya sebagai grade dread, bukan darah.
"""
import math
import os
import random

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

# ------------------------------------------- modul bangunan (v1.8–v1.9)
# Lima modul pendamping (kode, tanpa generator gambar AI) — masing-masing
# TIDAK mengimpor latar_horor di top-level, jadi impor langsung di sini
# aman dari circular import. Bila modul tidak ada (paket lama), registry
# kosong dan fungsi latar lama tetap jalan.
try:
    from rumah_jadul import RUMAH_JADUL
    from rumah_modern import RUMAH_MODERN
    from bangunan_lain import BANGUNAN_LAIN
    from benda_kampung import BENDA_KAMPUNG
    from vegetasi_tanah import VEGETASI_TANAH
except ImportError:  # paket lama tanpa modul bangunan/benda
    RUMAH_JADUL = {}
    RUMAH_MODERN = {}
    BANGUNAN_LAIN = {}
    BENDA_KAMPUNG = {}
    VEGETASI_TANAH = {}

BANGUNAN = {**RUMAH_JADUL, **RUMAH_MODERN, **BANGUNAN_LAIN}

# ---------------------------------------------------------------- palet
SKY_TOP = (8, 10, 28)
SKY_MID = (18, 22, 52)
SKY_HOR = (44, 44, 84)
GROUND_TOP = (34, 29, 22)
GROUND_BOT = (16, 13, 10)
ROAD = (64, 48, 32)
ROAD_EDGE = (42, 31, 20)
LEAF = (22, 58, 36)          # daun pisang malam (teal gelap)
LEAF_LIT = (34, 84, 52)      # daun pisang kena cahaya bulan
LEAF_VEIN = (90, 140, 90)
TRUNK = (28, 64, 40)         # batang pisang
PALM_TRUNK = (46, 32, 20)
BIG_TRUNK = (38, 28, 20)     # batang pohon rindang
BIG_LEAF = (16, 44, 28)
BAMBOO = (52, 88, 44)
WOOD = (52, 38, 26)          # dinding rumah papan
WOOD_D = (30, 21, 14)
WOOD_L = (64, 44, 28)
ROOF = (14, 12, 22)
ROOF_EDGE = (110, 70, 50)
WIN_DARK = (24, 28, 48)
WIN_FRAME = (40, 54, 96)
WIN_LIT = (255, 180, 90)
AMBER = (255, 179, 71)
AMBER_DEEP = (255, 123, 0)
MOON = (207, 228, 255)
MOON_SH = (190, 210, 240)
MOON_GLOW = (127, 168, 224)
FOG_RGB = (184, 193, 211)
NISAN = (214, 216, 220)
NISAN_SH = (168, 172, 182)
STONE = (58, 56, 52)
GRASS = (16, 22, 14)
BUSH = (14, 34, 22)
SIL = (8, 11, 26)            # siluet pepohonan jauh
GOLD = (217, 164, 65)

# Geometri jalan (fraksi kanvas; HORIZON + titik lenyap SAMA di semua shot)
HORIZON_V = 1250 / 1920      # 0.651
VP_U, VP_V = 700 / 1080, 1250 / 1920   # (0.648, 0.651)
ROAD_CLINE_UV = [(140 / 1080, 1.0), (300 / 1080, 1750 / 1920),
                 (450 / 1080, 1600 / 1920), (580 / 1080, 1450 / 1920),
                 (670 / 1080, 1330 / 1920), (705 / 1080, 1250 / 1920)]
ROAD_HW_S = [240, 210, 160, 110, 60, 8]   # setengah lebar (satuan H/1920)

# ------------------------------------------------------------------ aset gambar
# Aset gambar — dipotong + dibersihkan (latar terang -> transparan)
# ke aset/ di sebelah file ini, supaya
# ikut masuk paket skill. Dimuat dari path relatif terhadap file .py.
# Bila file aset tidak ketemu, SEMUA fungsi FALLBACK ke gambar-kode v1.7
# (library tidak pernah rusak karena aset hilang).
_ASET_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "aset")
_ASET_CACHE = {}


def _load_aset(name):
    """Muat aset PNG transparan (cache). Kembalikan None bila tak ada."""
    if name in _ASET_CACHE:
        return _ASET_CACHE[name]
    try:
        p = os.path.join(_ASET_DIR, name)
        im = Image.open(p).convert("RGBA") if os.path.exists(p) else None
    except Exception:
        im = None
    _ASET_CACHE[name] = im
    return im


class Latar:
    """Kanvas latar dengan koordinat fraksi. `s` = H/1920 (skala panjang)."""

    def __init__(self, W, H):
        self.W, self.H = W, H
        self.s = H / 1920.0
        self.img = Image.new("RGBA", (W, H), (0, 0, 0, 255))

    def x(self, u):
        return u * self.W

    def y(self, v):
        return v * self.H

    def L(self, px):
        """Panjang dalam px portrait -> px kanvas ini."""
        return px * self.s

    # ---------------------------------------------------------------- util
    def radial_glow(self, cu, cv, r_px, color, amax):
        cx, cy, r = self.x(cu), self.y(cv), self.L(r_px)
        img = self.img
        x0, y0 = max(0, int(cx - r)), max(0, int(cy - r))
        x1, y1 = min(self.W, int(cx + r)), min(self.H, int(cy + r))
        if x1 <= x0 or y1 <= y0:
            return
        yy, xx = np.mgrid[y0:y1, x0:x1]
        d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
        a = np.clip(1.0 - d, 0, 1) ** 2 * amax
        region = np.array(img.crop((x0, y0, x1, y1))).astype(float)
        overlay = np.zeros_like(region)
        overlay[..., 0], overlay[..., 1], overlay[..., 2] = color
        overlay[..., 3] = a
        out_a = region[..., 3] + overlay[..., 3] * (1 - region[..., 3] / 255.0)
        for c in range(3):
            region[..., c] = (region[..., c] * region[..., 3] +
                              overlay[..., c] * overlay[..., 3] *
                              (1 - region[..., 3] / 255.0)) / np.maximum(out_a, 1)
        region[..., 3] = out_a
        img.paste(Image.fromarray(region.astype(np.uint8), "RGBA"), (x0, y0))

    def contact_shadow(self, cu, cv, rx_px, ry_px=None, alpha=70):
        """Bayangan kontak: elips gelap tepat di bawah titik sentuh tanah.
        Digambar di layer terpisah + alpha_composite — ImageDraw langsung
        di RGBA MENIMPA alpha (cacat ronde 1: elips jadi pucat)."""
        layer = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        rx = self.L(rx_px)
        ry = self.L(ry_px if ry_px is not None else max(8, rx_px * 0.18))
        d.ellipse([self.x(cu) - rx, self.y(cv) - ry,
                   self.x(cu) + rx, self.y(cv) + ry],
                  fill=(0, 0, 0, alpha))
        self.img.alpha_composite(layer)

    # ---------------------------------------------------------------- aset
    def paste_aset(self, name, ax, ay, width_px, anchor=(0.5, 0.5), flip=False):
        """Tempel aset PNG transparan (v1.8): lebar = width_px (satuan
        H/1920), tinggi mengikuti aspek asli; titik anchor (fraksi aset)
        diletakkan di (ax, ay) piksel kanvas. flip = cermin horizontal.
        Kembalikan False bila aset tidak ada (pemanggil pakai fallback
        gambar-kode v1.7)."""
        im = _load_aset(name)
        if im is None:
            return False
        if flip:
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        w = int(self.L(width_px))
        h = int(round(w * im.height / im.width))
        if w <= 0 or h <= 0:
            return False
        self.img.alpha_composite(im.resize((w, h), Image.LANCZOS),
                                 (int(ax - anchor[0] * w), int(ay - anchor[1] * h)))
        return True

    def paste_aset_box(self, name, box, mask=None):
        """Tempel aset diskalakan ke box (x0, y0, x1, y1) piksel kanvas;
        mask (mode 'L', ukuran box) memotong bentuknya (mis. trapesium
        atap). Kembalikan False bila aset tidak ada."""
        im = _load_aset(name)
        if im is None:
            return False
        w, h = int(box[2] - box[0]), int(box[3] - box[1])
        if w <= 0 or h <= 0:
            return False
        im2 = im.resize((w, h), Image.LANCZOS)
        if mask is not None:
            m = mask.resize((w, h), Image.LANCZOS) if mask.size != (w, h) else mask
            im2.putalpha(ImageChops.multiply(im2.split()[3], m))
        self.img.alpha_composite(im2, (int(box[0]), int(box[1])))
        return True

    def paste_sky_band(self, u0=0.22, u1=0.72, v0=0.26, v1=0.46):
        """Tempel pita langit malam aset gambar di langit tengah (landscape
        saja; pemanggil yang memeriksa W>H). Tepi di-feather supaya
        menyatu dengan gradien langit. False bila aset tidak ada."""
        im = _load_aset("langit_malam.png")
        if im is None:
            return False
        x0, y0 = int(self.x(u0)), int(self.y(v0))
        x1, y1 = int(self.x(u1)), int(self.y(v1))
        w, h = x1 - x0, y1 - y0
        if w <= 0 or h <= 0:
            return False
        band = im.resize((w, h), Image.LANCZOS)
        m = Image.new("L", (w, h), 0)
        md = ImageDraw.Draw(m)
        fx, fy = int(w * 0.30), int(h * 0.40)
        md.rectangle([fx, fy, w - fx, h - fy], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(max(2, int(self.L(25)))))
        # feather lebar + alpha 0.7: pita harus melebur ke gradien langit,
        # bukan terbaca sebagai persegi (cacat ronde 2 v1.8).
        m = ImageChops.multiply(m, Image.new("L", (w, h), int(255 * 0.7)))
        band.putalpha(ImageChops.multiply(band.split()[3], m))
        self.img.alpha_composite(band, (x0, y0))
        return True

    # ---------------------------------------------------------------- langit
    def sky(self):
        W, H, hor = self.W, self.H, self.y(HORIZON_V)
        d = ImageDraw.Draw(self.img)
        for yy in range(int(hor)):
            f = yy / hor
            c = [int(self._lerp(self._lerp(SKY_TOP[i], SKY_MID[i], f * 1.6),
                                SKY_HOR[i], max(0.0, (f - 0.6) / 0.4)))
                 for i in range(3)]
            d.line([0, yy, W, yy], fill=tuple(c) + (255,))

    @staticmethod
    def _lerp(a, b, u):
        return a + (b - a) * max(0.0, min(1.0, u))

    def stars(self, n=110, seed=7, ymax_v=900 / 1920):
        rnd = random.Random(seed)
        d = ImageDraw.Draw(self.img)
        for _ in range(n):
            xx, yy = rnd.randint(0, self.W - 1), rnd.randint(0, int(self.y(ymax_v)))
            r = rnd.choice([1, 1, 2])
            b = rnd.randint(150, 235)
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(b, b, 255, 255))

    def moon(self, cu=830 / 1080, cv=250 / 1920, r_px=95):
        """Bulan purnama + glow + 3 kawah. Digambar SEBELUM tajuk pohon
        jauh — tapi patokan v1.7: tajuk TIDAK BOLEH menutupinya (lihat
        PATOKAN_POHON). Posisi bawaan = kanan atas, bebas dari pohon."""
        self.radial_glow(cu, cv, 280, MOON_GLOW, 70)
        d = ImageDraw.Draw(self.img)
        cx, cy, r = self.x(cu), self.y(cv), self.L(r_px)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=MOON + (255,))
        for dx, dy, rr in ((55, -50, 16), (10, 20, 16), (-70, 30, 11)):
            d.ellipse([cx + self.L(dx) - self.L(rr), cy + self.L(dy) - self.L(rr),
                       cx + self.L(dx) + self.L(rr), cy + self.L(dy) + self.L(rr)],
                      fill=MOON_SH + (255,))

    def dark_clouds(self):
        """Awan gelap tipis di depan bulan (dipakai sesaat, lalu pergi)."""
        layer = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        for cu, cv, rx, ry in ((0.55, 0.10, 0.16, 0.03), (0.72, 0.16, 0.20, 0.035),
                               (0.30, 0.07, 0.13, 0.025)):
            d.ellipse([self.x(cu) - self.L(rx * 1920), self.y(cv) - self.L(ry * 1920),
                       self.x(cu) + self.L(rx * 1920), self.y(cv) + self.L(ry * 1920)],
                      fill=(10, 12, 30, 160))
        layer = layer.filter(ImageFilter.GaussianBlur(int(self.L(18))))
        self.img.alpha_composite(layer)

    def distant_trees(self):
        """Siluet pepohonan jauh + palem di garis horizon."""
        d = ImageDraw.Draw(self.img)
        hor = self.y(HORIZON_V)
        for tu, th, tw in ((60 / 1080, 130, 180), (330 / 1080, 100, 140),
                           (950 / 1080, 150, 190), (700 / 1080, 90, 120)):
            tx, thp, twp = self.x(tu), self.L(th), self.L(tw)
            d.polygon([(tx, hor), (tx + twp / 2, hor - thp), (tx + twp, hor)],
                      fill=SIL + (255,))
            d.polygon([(tx + self.L(20), hor), (tx + twp / 2, hor - thp - self.L(50)),
                       (tx + twp - self.L(20), hor)], fill=SIL + (255,))
        for pu, ps in ((150 / 1080, 1.0), (1010 / 1080, 0.9)):
            px = self.x(pu)
            top = (px + self.L(6 * ps), hor - self.L(190 * ps))
            # v1.8: aset gambar — palem jauh utuh (pelepah menjuntai + batang
            # melengkung). Anchor = pangkal batang aset (fraksi 0.101 /
            # 0.899 dari crop 432x328) tepat di garis horizon; tinggi
            # ~220 px (setara siluet kode: batang 190 + pelepah).
            # Bila aset tak ada: batang + pelepah gambar-kode v1.7.
            if self.paste_aset("palem_jauh.png", px, hor, 290 * ps,
                               anchor=(0.101, 0.899)):
                continue
            d.line([px, hor, top[0], top[1]],
                   fill=SIL + (255,), width=max(2, int(self.L(10))))
            for a in (-70, -40, -12, 18, 48, 75):
                ex = top[0] + self.L(95 * ps) * math.cos(math.radians(a - 90))
                ey = top[1] + self.L(55 * ps) * math.sin(math.radians(a - 90))
                mx, my = top[0] + (ex - top[0]) * 0.55, top[1] + (ey - top[1]) * 0.55 - self.L(18 * ps)
                d.line([top, (mx, my), (ex, ey + self.L(22 * ps))],
                       fill=SIL + (255,), width=max(2, int(self.L(7))))

    # ---------------------------------------------------------------- tanah
    def ground(self):
        W, hor = self.W, self.y(HORIZON_V)
        d = ImageDraw.Draw(self.img)
        for yy in range(int(hor), self.H):
            f = (yy - hor) / (self.H - hor)
            c = [int(GROUND_TOP[i] + (GROUND_BOT[i] - GROUND_TOP[i]) * f)
                 for i in range(3)]
            d.line([0, yy, W, yy], fill=tuple(c) + (255,))

    def road_x_at(self, y_px):
        pts = [(self.x(u), self.y(v)) for u, v in ROAD_CLINE_UV]
        for i in range(len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            if y1 <= y_px <= y0:
                t = (y0 - y_px) / (y0 - y1)
                return x0 + (x1 - x0) * t
        return pts[-1][0] if y_px < pts[-1][1] else pts[0][0]

    def road(self):
        """Jalan tanah melengkung kiri-bawah -> titik lenyap (VP)."""
        d = ImageDraw.Draw(self.img)
        pts = [(self.x(u), self.y(v)) for u, v in ROAD_CLINE_UV]
        hw = [self.L(h) for h in ROAD_HW_S]
        left = [(x - h, y) for (x, y), h in zip(pts, hw)]
        right = [(x + h, y) for (x, y), h in zip(pts, hw)]
        d.polygon(left + right[::-1], fill=ROAD + (255,))
        d.line(left, fill=ROAD_EDGE + (255,), width=max(2, int(self.L(4))))
        d.line(right, fill=ROAD_EDGE + (255,), width=max(2, int(self.L(4))))
        rnd = random.Random(11)
        for _ in range(26):
            yy = rnd.randint(int(self.y(1300 / 1920)), self.H - 20)
            cx = int(self.road_x_at(yy)) + rnd.randint(-90, 90)
            cy = yy + rnd.randint(-8, 8)
            r = rnd.randint(2, 5)
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(52, 40, 26, 255))

    def grass_tufts(self, n=16, seed=23):
        rnd = random.Random(seed)
        d = ImageDraw.Draw(self.img)
        for _ in range(n):
            yy = rnd.randint(int(self.y(1300 / 1920)), self.H - 10)
            cx = int(self.road_x_at(yy)) + rnd.choice([-1, 1]) * rnd.randint(140, 280)
            for dx, dh in ((-12, 34), (0, 46), (12, 30)):
                d.line([cx + dx, yy, cx + dx + 6, yy - dh], fill=GRASS + (255,),
                       width=max(2, int(self.L(4))))

    def bush(self, cu, cv, w_px=150, h_px=70):
        """Semak gelap — pangkal menapak tanah, bayangan kontak."""
        d = ImageDraw.Draw(self.img)
        cx, cy, w, h = self.x(cu), self.y(cv), self.L(w_px), self.L(h_px)
        for dx, dy, rw, rh in ((-0.32, -0.25, 0.30, 0.42), (0.0, -0.45, 0.36, 0.55),
                               (0.32, -0.25, 0.30, 0.42), (-0.15, -0.15, 0.28, 0.35),
                               (0.18, -0.15, 0.28, 0.35)):
            d.ellipse([cx + dx * w - rw * w, cy + dy * h - rh * h,
                       cx + dx * w + rw * w, cy + dy * h + rh * h],
                      fill=BUSH + (255,))
        for dx in (-0.25, 0.0, 0.25):
            d.line([(cx + dx * w, cy - h * 0.75), (cx + dx * w + self.L(6), cy - h * 1.05)],
                   fill=(24, 52, 32, 255), width=max(2, int(self.L(4))))
        self.contact_shadow(cu, cv, w_px * 0.55, 10)

    def big_rock(self, cu, cv, w_px=120, h_px=55):
        d = ImageDraw.Draw(self.img)
        cx, cy, w, h = self.x(cu), self.y(cv), self.L(w_px), self.L(h_px)
        d.polygon([(cx - w / 2, cy), (cx - w * 0.32, cy - h),
                   (cx + w * 0.25, cy - h * 0.9), (cx + w / 2, cy)],
                  fill=STONE + (255,))
        d.line([cx - w * 0.32, cy - h, cx + w * 0.25, cy - h * 0.9],
               fill=(90, 88, 84, 255), width=max(2, int(self.L(3))))
        self.contact_shadow(cu, cv, w_px * 0.55, 9)

    def fireflies(self, n=14, seed=5, y0_v=1300 / 1920, y1_v=1750 / 1920):
        """Kunang-kunang: titik kuning kecil (jangkrik malam)."""
        rnd = random.Random(seed)
        layer = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        for _ in range(n):
            xx = rnd.randint(0, self.W - 1)
            yy = rnd.randint(int(self.y(y0_v)), int(self.y(y1_v)))
            r = rnd.choice([2, 2, 3])
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(255, 220, 120, 200))
        self.img.alpha_composite(layer)

    # ---------------------------------------------------------------- vegetasi
    def banana_leaf(self, cx, cy, length_px, width_px, angle_deg, color=LEAF):
        """Daun pisang DIGAMBAR ULANG v1.7: bilah melengkung (bukan poligon
        berlian runcing v60/v30 yang terbaca seperti bintang) — pangkal
        sempit, melebar di tengah, ujung meruncing; tulang tengah + urat
        samping; ujung daun TIDAK BOLEH keluar frame (dipendekkan bila
        perlu). (cx, cy) = pangkal daun, sudut 0 = ke kanan."""
        L = self.L(length_px)
        Wd = self.L(width_px)
        # profil lebar: 0 di pangkal -> maks di ~45% -> 0 di ujung
        n = 14
        top, bot = [], []
        for k in range(n + 1):
            t = k / n
            wprof = (math.sin(math.pi * (0.15 + 0.85 * t) ** 0.9) ** 0.8) * Wd / 2
            # lengkung menjuntai: ujung menekuk ke bawah (droop)
            droop = (t ** 2) * L * 0.22
            top.append((t * L, -wprof + droop))
            bot.append((t * L, wprof + droop))
        pts = top + bot[::-1]
        a = math.radians(angle_deg)
        ca, sa = math.cos(a), math.sin(a)
        # pendekkan bila daun keluar frame — cek SELURUH bilah (bbox
        # poligon setelah rotasi), bukan hanya ujung: bilah yang hampir
        # vertikal (sudut -75) ujungnya di dalam frame tapi SISI bilah
        # terpotong tepi (cacat v1.7: daun kanan-atas jalan portrait
        # menempel tepi, margin ~1 px). Margin keamanan 30 px satuan portrait.
        m = self.L(30)

        def _profile(Lloc):
            tp, bt = [], []
            for k in range(n + 1):
                t = k / n
                wprof = (math.sin(math.pi * (0.15 + 0.85 * t) ** 0.9) ** 0.8) * Wd / 2
                droop = (t ** 2) * Lloc * 0.22
                tp.append((t * Lloc, -wprof + droop))
                bt.append((t * Lloc, wprof + droop))
            return tp + bt[::-1]

        def _fits(ploc):
            xs = [cx + px * ca - py * sa for px, py in ploc]
            ys = [cy + px * sa + py * ca for px, py in ploc]
            return (min(xs) >= m and max(xs) <= self.W - m and
                    min(ys) >= m and max(ys) <= self.H - m)

        if not _fits(pts):
            for f in (0.85, 0.7, 0.55, 0.4):
                pts2 = _profile(L * f)
                if _fits(pts2):
                    L, pts = L * f, pts2
                    break
            else:
                return  # daun sepenuhnya di luar frame: jangan gambar
        rot = [(cx + px * ca - py * sa, cy + px * sa + py * ca) for px, py in pts]
        d = ImageDraw.Draw(self.img)
        d.polygon(rot, fill=color + (255,))
        # tulang tengah (mengikuti lengkung)
        mid = []
        for k in range(0, n + 1, 2):
            t = k / n
            droop = (t ** 2) * L * 0.22
            mid.append((cx + (t * L) * ca - droop * sa,
                        cy + (t * L) * sa + droop * ca))
        if len(mid) > 1:
            d.line(mid, fill=LEAF_VEIN + (255,), width=max(2, int(self.L(5))))
        # urat samping
        for k in (3, 6, 9, 12):
            t = k / n
            wprof = (math.sin(math.pi * (0.15 + 0.85 * t) ** 0.9) ** 0.8) * Wd / 2
            droop = (t ** 2) * L * 0.22
            bx, by = t * L, droop
            for sgn in (-1, 1):
                ex2 = bx + self.L(14)
                ey2 = by + sgn * wprof * 0.85
                d.line([(cx + bx * ca - by * sa, cy + bx * sa + by * ca),
                        (cx + ex2 * ca - ey2 * sa, cy + ex2 * sa + ey2 * ca)],
                       fill=LEAF_VEIN + (160,), width=max(1, int(self.L(2))))

    def banana_plant(self, bu, bv, s=1.0, lean=-1):
        """Rumpun pisang: batang + 5 daun mengembang. Pangkal (bu, bv)
        HARUS di garis tanah/horizon; bayangan kontak di pangkal.
        PATOKAN v1.7 (demo 60 dtk): utama (0.917, 0.677) s=0.95,
        kecil (0.838, 0.648) s=0.55."""
        d = ImageDraw.Draw(self.img)
        bx, by = self.x(bu), self.y(bv)
        d.polygon([(bx - self.L(15 * s), by), (bx - self.L(8 * s), by - self.L(260 * s)),
                   (bx + self.L(8 * s), by - self.L(260 * s)), (bx + self.L(15 * s), by)],
                  fill=TRUNK + (255,))
        top = (bx, by - self.L(260 * s))
        for ang, ln, wd in ((-155, 330, 120), (-115, 360, 130), (-75, 340, 120),
                            (-35, 300, 110), (5, 260, 100)):
            self.banana_leaf(top[0] + lean * self.L(30 * s) * math.cos(math.radians(ang)),
                             top[1] + self.L(30 * s) * math.sin(math.radians(ang)),
                             ln * s, wd * s, ang)
        self.contact_shadow(bu, bv, 30 * s, 8)

    def palm_tree(self, pu, pv, s=1.0):
        """Pohon palem DIGAMBAR ULANG v1.7: batang melengkung + 6 pelepah
        menjuntai (dulu garis kipas lurus). Pangkal menapak tanah."""
        d = ImageDraw.Draw(self.img)
        px, py = self.x(pu), self.y(pv)
        top = (px + self.L(6 * s), py - self.L(190 * s))
        d.line([px, py, top[0], top[1]], fill=PALM_TRUNK + (255,),
               width=max(3, int(self.L(10))))
        for a in (-70, -40, -12, 18, 48, 75):
            ex = top[0] + self.L(95 * s) * math.cos(math.radians(a - 90))
            ey = top[1] + self.L(55 * s) * math.sin(math.radians(a - 90))
            # pelepah melengkung: 2 segmen (naik lalu menjuntai ke bawah)
            mx, my = top[0] + (ex - top[0]) * 0.55, top[1] + (ey - top[1]) * 0.55 - self.L(18 * s)
            d.line([top, (mx, my), (ex, ey + self.L(22 * s))],
                   fill=(20, 52, 32, 255), width=max(2, int(self.L(7))))
        self.contact_shadow(pu, pv, 16 * s, 6)

    def big_tree(self, bu, bv, s=1.0):
        """Pohon rindang BARU v1.7 — AKAR TERLIHAT (prinsip menapak): akar
        menjalar di permukaan tanah dari pangkal batang, tajuk 3 gumpal
        daun; bayangan kontak lebar di bawah tajuk."""
        d = ImageDraw.Draw(self.img)
        bx, by = self.x(bu), self.y(bv)
        # akar: 5 garis melengkung dari pangkal ke tanah
        for dx, ln in ((-90, 120), (-45, 90), (0, 70), (45, 90), (90, 120)):
            ex = bx + self.L(dx * s)
            d.line([bx, by - self.L(10 * s), bx + self.L(dx * 0.6 * s), by - self.L(2 * s),
                    (ex, by)], fill=BIG_TRUNK + (255,), width=max(3, int(self.L(8))))
        d.polygon([(bx - self.L(22 * s), by), (bx - self.L(12 * s), by - self.L(300 * s)),
                   (bx + self.L(12 * s), by - self.L(300 * s)), (bx + self.L(22 * s), by)],
                  fill=BIG_TRUNK + (255,))
        # dahan
        top = (bx, by - self.L(300 * s))
        for dx, dy in ((-70, -70), (70, -70), (0, -110)):
            d.line([top, (top[0] + self.L(dx * s), top[1] + self.L(dy * s))],
                   fill=BIG_TRUNK + (255,), width=max(3, int(self.L(9))))
        # tajuk 3 gumpal — pusatnya hanya 70-180 px di atas ujung batang
        # (cacat ronde 2: dy -330..-440 membuat tajuk melayang ~200 px
        # di atas dahan; kini gumpal bawah MENYENTUH ujung batang/dahan)
        for dx, dy, rw, rh in ((-70, -120, 130, 90), (70, -120, 130, 90),
                               (0, -180, 150, 100), (-30, -70, 110, 70), (40, -70, 110, 70)):
            d.ellipse([top[0] + self.L(dx * s) - self.L(rw * s),
                       top[1] + self.L(dy * s) - self.L(rh * s),
                       top[0] + self.L(dx * s) + self.L(rw * s),
                       top[1] + self.L(dy * s) + self.L(rh * s)],
                      fill=BIG_LEAF + (255,))
        # v1.8: aset gambar — tajuk bertekstur (overlay di atas gumpalan kode;
        # bila aset tak ada, gumpalan kode v1.7 tetap jadi tajuknya).
        self.paste_aset("tajuk_rindang.png",
                        top[0], top[1] - self.L(150 * s), 430 * s,
                        anchor=(0.5, 0.5))
        self.contact_shadow(bu, bv, 110 * s, 14)

    def bamboo_clump(self, bu, bv, s=1.0):
        """Rumpun bambu BARU: 5 batang tegak + ruas + daun kecil di ujung.
        Pangkal menapak tanah."""
        d = ImageDraw.Draw(self.img)
        bx, by = self.x(bu), self.y(bv)
        for k, (dx, h, lean) in enumerate(((-36, 330, -8), (-18, 380, -3), (0, 400, 0),
                                           (18, 370, 4), (36, 320, 9))):
            x0 = bx + self.L(dx * s)
            x1 = x0 + self.L(lean * s)
            y1 = by - self.L(h * s)
            d.line([(x0, by), (x1, y1)], fill=BAMBOO + (255,),
                   width=max(3, int(self.L(9))))
            for f in (0.33, 0.66):
                yx = by + (y1 - by) * f
                xx = x0 + (x1 - x0) * f
                d.line([(xx - self.L(7 * s), yx), (xx + self.L(7 * s), yx)],
                       fill=(30, 55, 28, 255), width=max(2, int(self.L(3))))
            for da in (-30, 10, 45):
                ex = x1 + self.L(40 * s) * math.cos(math.radians(da - 90))
                ey = y1 + self.L(40 * s) * math.sin(math.radians(da - 90))
                d.line([(x1, y1), (ex, ey)], fill=BAMBOO + (255,),
                       width=max(2, int(self.L(4))))
        self.contact_shadow(bu, bv, 45 * s, 9)

    # ---------------------------------------------------------------- bangunan
    def house(self, x0u, y0v, w_px, h_px, roof_px, win, door=False, tiny=False,
              stilts=False, lit=True):
        """Rumah papan kayu (duplikat demo 60 dtk, + varian panggung).
        win = (dx_px, dy_px, ww_px, wh_px): posisi jendela sebagai OFFSET
        dari sudut kiri-atas dinding (satuan H/1920, sama seperti w/h) —
        jendela HARUS menempel di dinding, jadi offset relatif, bukan
        fraksi kanvas (cacat landscape v1.7: fraksi kanvas membuat jendela
        jatuh di luar dinding karena lebar rumah skala-H).
        (x0, y0) = sudut kiri-atas dinding; alas dinding HARUS di tanah
        (atau di atas tiang panggung yang menapak tanah)."""
        d = ImageDraw.Draw(self.img)
        x0, y0 = self.x(x0u), self.y(y0v)
        w, h, roof_h = self.L(w_px), self.L(h_px), self.L(roof_px)
        wall = (52, 38, 26) if not tiny else (16, 18, 34)
        if stilts:
            # tiang panggung: 4 tiang dari alas dinding ke tanah
            gy = y0 + h + self.L(110)
            for fx in (0.08, 0.38, 0.68, 0.94):
                d.rectangle([x0 + w * fx - self.L(7), y0 + h,
                             x0 + w * fx + self.L(7), gy], fill=WOOD_D + (255,))
            # tangga ke pintu
            d.polygon([(x0 + w * 0.55, gy), (x0 + w * 0.55, y0 + h),
                       (x0 + w * 0.85, gy)], fill=WOOD + (255,))
            self.contact_shadow((x0 + w * 0.5) / self.W, gy / self.H, w_px * 0.55, 10)
        else:
            self.contact_shadow((x0 + w / 2) / self.W, (y0 + h) / self.H, w_px * 0.55, 10)
        d.rectangle([x0, y0, x0 + w, y0 + h], fill=wall + (255,))
        if not tiny:
            px = x0
            while px < x0 + w:
                d.line([px, y0, px, y0 + h], fill=WOOD_D + (255,),
                       width=max(1, int(self.L(2))))
                px += self.L(22)
            rnd = random.Random(int(x0))
            for _ in range(3):
                kx = rnd.randint(int(x0 + 10), int(x0 + w - 10))
                ky = rnd.randint(int(y0 + 15), int(y0 + h - 15))
                d.ellipse([kx - self.L(4), ky - self.L(6), kx + self.L(4), ky + self.L(6)],
                          outline=WOOD_D + (255,), width=max(1, int(self.L(2))))
        d.polygon([(x0 - self.L(16), y0), (x0 + w / 2, y0 - roof_h),
                   (x0 + w + self.L(16), y0)], fill=ROOF + (255,))
        d.line([x0 - self.L(16), y0, x0 + w + self.L(16), y0],
               fill=ROOF_EDGE + (255,), width=max(3, int(self.L(5))))
        wx, wy = x0 + self.L(win[0]), y0 + self.L(win[1])
        ww, wh = self.L(win[2]), self.L(win[3])
        d.rectangle([wx - self.L(8), wy - self.L(8), wx + ww + self.L(8), wy + wh + self.L(8)],
                    fill=WIN_FRAME + (255,))
        if lit:
            self.radial_glow((wx + ww / 2) / self.W, (wy + wh / 2) / self.H,
                             150, (255, 170, 70), 80)
            d.rectangle([wx, wy, wx + ww, wy + wh], fill=WIN_LIT + (255,))
        else:
            d.rectangle([wx, wy, wx + ww, wy + wh], fill=WIN_DARK + (255,))
        d.line([wx + ww / 2, wy, wx + ww / 2, wy + wh], fill=(120, 70, 30, 255) if lit else WIN_FRAME + (255,),
               width=max(2, int(self.L(4))))
        d.line([wx, wy + wh / 2, wx + ww, wy + wh / 2], fill=(120, 70, 30, 255) if lit else WIN_FRAME + (255,),
               width=max(2, int(self.L(4))))
        if not tiny:
            d.rectangle([wx - self.L(30), wy, wx - self.L(10), wy + wh], fill=(20, 16, 28, 255))
            d.rectangle([wx + ww + self.L(10), wy, wx + ww + self.L(30), wy + wh],
                        fill=(20, 16, 28, 255))
        if door:
            dx0, dy0, dw, dh = x0 + w - self.L(95), y0 + h - self.L(175), self.L(68), self.L(175)
            d.rectangle([dx0 - self.L(6), dy0 - self.L(6), dx0 + dw + self.L(6), dy0 + dh],
                        fill=WOOD_D + (255,))
            d.rectangle([dx0, dy0, dx0 + dw, dy0 + dh], fill=(12, 10, 18, 255))
            d.line([dx0 + dw / 2, dy0, dx0 + dw / 2, dy0 + dh], fill=WOOD_D + (255,),
                   width=max(2, int(self.L(3))))

    # ---------------------------------------------------------------- pagar
    def fence_bamboo(self, x0u, y0v, x1u, y1v, n=9):
        """Pagar bambu miring perspektif (duplikat demo 60 dtk): tiang
        tegak yang MENAPAK tanah + 2 bilah horizontal. Titik awal HARUS
        di tanah."""
        d = ImageDraw.Draw(self.img)
        fx0, fy0, fx1, fy1 = self.x(x0u), self.y(y0v), self.x(x1u), self.y(y1v)
        for k in range(n):
            u = k / (n - 1)
            sx = int(self._lerp(fx0, fx1, u))
            sy = int(self._lerp(fy0, fy1, u))
            sh = int(self._lerp(60, 150, u) * self.s)
            d.rectangle([sx - self.L(7), sy - sh, sx + self.L(7), sy + self.L(6)],
                        fill=(46, 32, 20, 255))
        d.line([(fx0, fy0 - self.L(30)), (fx1, fy1 - self.L(95))],
               fill=(58, 42, 26, 255), width=max(3, int(self.L(8))))
        d.line([(fx0, fy0 - self.L(52)), (fx1, fy1 - self.L(130))],
               fill=(58, 42, 26, 255), width=max(3, int(self.L(8))))

    def fence_wood_low(self, posts):
        """Pagar kayu rendah: posts = [(u, v), ...] tiang menapak tanah
        + 1 bilah horizontal mengikuti tiang."""
        d = ImageDraw.Draw(self.img)
        pts = [(self.x(u), self.y(v)) for u, v in posts]
        for k, (sx, sy) in enumerate(pts):
            d.rectangle([sx - self.L(6), sy - self.L(70 + k * 8), sx + self.L(6), sy + self.L(4)],
                        fill=(46, 32, 20, 255))
        d.line([(pts[0][0] - self.L(10), pts[0][1] - self.L(45)),
                (pts[-1][0] + self.L(10), pts[-1][1] - self.L(55))],
               fill=(58, 42, 26, 255), width=max(3, int(self.L(7))))

    def bamboo_gate(self, cu, cv, w_px=170, h_px=190):
        """Gerbang bambu BARU: 2 tiang menapak + palang atas + anyaman.
        (cu, cv) = tengah alas gerbang."""
        d = ImageDraw.Draw(self.img)
        cx, cy, w, h = self.x(cu), self.y(cv), self.L(w_px), self.L(h_px)
        for sx in (cx - w / 2, cx + w / 2):
            d.rectangle([sx - self.L(9), cy - h, sx + self.L(9), cy + self.L(4)],
                        fill=(46, 32, 20, 255))
        d.rectangle([cx - w / 2 - self.L(10), cy - h, cx + w / 2 + self.L(10),
                     cy - h + self.L(14)], fill=(58, 42, 26, 255))
        for k in range(3):
            yy = cy - h + self.L(40 + k * 55)
            d.line([(cx - w / 2, yy), (cx + w / 2, yy)], fill=BAMBOO + (255,),
                   width=max(3, int(self.L(9))))
        self.contact_shadow(cu, cv, w_px * 0.6, 9)

    # ---------------------------------------------------------------- cahaya
    def streetlamp(self, cu, cv, h_px=330):
        """Tiang lampu jalan BARU: tiang menapak tanah + lengan + kepala
        lampu amber menyala + glow + bayangan kontak."""
        d = ImageDraw.Draw(self.img)
        cx, cy, h = self.x(cu), self.y(cv), self.L(h_px)
        top = (cx, cy - h)
        d.line([(cx, cy), top], fill=(24, 26, 34, 255), width=max(3, int(self.L(10))))
        d.line([top, (cx + self.L(70), top[1] + self.L(14))],
               fill=(70, 72, 84, 255), width=max(4, int(self.L(12))))
        hx, hy = cx + self.L(70), top[1] + self.L(14)
        self.radial_glow((hx) / self.W, (hy + self.L(20)) / self.H, 170, (255, 170, 70), 75)
        d.rectangle([hx - self.L(24), hy - self.L(10), hx + self.L(24), hy + self.L(2)],
                    fill=(24, 26, 34, 255))
        d.rounded_rectangle([hx - self.L(20), hy, hx + self.L(20), hy + self.L(46)],
                            radius=int(self.L(9)), fill=AMBER + (255,),
                            outline=(120, 70, 30, 255), width=max(2, int(self.L(3))))
        self.contact_shadow(cu, cv, 26, 7)

    def hanging_lantern(self, cu, cv, swing_deg=0.0, lit=True):
        """Lentera bambu gantung (duplikat demo 30 dtk): tali dari tiang
        pagar + badan lentera + glow. (cu, cv) = TITIK GANTUNG di ujung
        tiang — tali HARUS terlihat menyambung ke tiang, tidak melayang.
        swing_deg = ayunan pendulum (hook: bergoyang sendiri)."""
        tmp = Image.new("RGBA", (int(self.L(200)) + 4, int(self.L(220)) + 4), (0, 0, 0, 0))
        dd = ImageDraw.Draw(tmp)
        px, py = tmp.width // 2, 0
        dd.line([px, py, px, py + self.L(52)], fill=(120, 95, 60, 255),
                width=max(2, int(self.L(4))))
        body = AMBER if lit else (90, 70, 50)
        dd.rounded_rectangle([px - self.L(26), py + self.L(52), px + self.L(26), py + self.L(118)],
                             radius=int(self.L(12)), fill=body + (255,),
                             outline=(120, 70, 30, 255), width=max(2, int(self.L(3))))
        dd.line([px - self.L(26), py + self.L(74), px + self.L(26), py + self.L(74)],
                fill=(120, 70, 30, 255), width=max(2, int(self.L(3))))
        dd.line([px - self.L(26), py + self.L(96), px + self.L(26), py + self.L(96)],
                fill=(120, 70, 30, 255), width=max(2, int(self.L(3))))
        dd.rectangle([px - self.L(14), py + self.L(44), px + self.L(14), py + self.L(52)],
                     fill=(120, 70, 30, 255))
        tmp = tmp.rotate(swing_deg, resample=Image.BICUBIC, center=(px, py))
        if lit:
            self.radial_glow((self.x(cu) + self.L(40) * math.sin(math.radians(swing_deg))) / self.W,
                             (self.y(cv) + self.L(85)) / self.H, 130, (255, 170, 70), 70)
        self.img.alpha_composite(tmp, (int(self.x(cu)) - tmp.width // 2, int(self.y(cv))))

    def oil_lamp(self, cu, cv, s=1.0):
        """Lampu minyak di atas meja (duplikat demo 60 dtk teras):
        alas + badan amber + api + glow. Menapak di permukaan meja."""
        d = ImageDraw.Draw(self.img)
        cx, cy = self.x(cu), self.y(cv)
        self.radial_glow(cu, (cy - self.L(45)) / self.H, 130, (255, 170, 70), 75)
        d.rounded_rectangle([cx - self.L(17 * s), cy - self.L(72 * s),
                             cx + self.L(17 * s), cy], radius=int(self.L(10)),
                            fill=AMBER + (255,), outline=(120, 70, 30, 255),
                            width=max(2, int(self.L(3))))
        d.ellipse([cx - self.L(6 * s), cy - self.L(84 * s), cx + self.L(6 * s),
                   cy - self.L(70 * s)], fill=AMBER_DEEP + (255,))

    # ---------------------------------------------------------------- sumur
    def well(self, cu, cv, w_px=210, h_px=150):
        """Sumur tua BARU: bibir batu bundar + 2 tiang + atap kecil +
        katrol + tali + ember menggantung di atas lubang. Semua menapak."""
        d = ImageDraw.Draw(self.img)
        cx, cy, w, h = self.x(cu), self.y(cv), self.L(w_px), self.L(h_px)
        # bibir sumur (elips batu)
        d.ellipse([cx - w / 2, cy - h * 0.45, cx + w / 2, cy + h * 0.25],
                  fill=STONE + (255,))
        d.ellipse([cx - w * 0.36, cy - h * 0.32, cx + w * 0.36, cy + h * 0.12],
                  fill=(6, 6, 10, 255))
        # penutup kayu (setengah menutup lubang — sumur tua berpenutup)
        d.polygon([(cx - w * 0.36, cy - h * 0.10), (cx + w * 0.10, cy - h * 0.32),
                   (cx + w * 0.36, cy - h * 0.05), (cx - w * 0.05, cy + h * 0.10)],
                  fill=(58, 42, 26, 255))
        # 2 tiang (kayu terang supaya terbaca) + balok melintang + atap
        for sx in (cx - w * 0.42, cx + w * 0.42):
            d.rectangle([sx - self.L(8), cy - h * 1.5, sx + self.L(8), cy - h * 0.2],
                        fill=WOOD + (255,))
        d.rectangle([cx - w * 0.42, cy - h * 1.5, cx + w * 0.42, cy - h * 1.38],
                    fill=WOOD_D + (255,))
        d.polygon([(cx - w * 0.55, cy - h * 1.5), (cx, cy - h * 1.85),
                   (cx + w * 0.55, cy - h * 1.5)], fill=ROOF + (255,))
        # katrol + tali + ember
        d.ellipse([cx - self.L(12), cy - h * 1.5 - self.L(12), cx + self.L(12),
                   cy - h * 1.5 + self.L(12)], fill=(120, 95, 60, 255))
        d.line([(cx, cy - h * 1.5), (cx + self.L(30), cy - h * 0.55)],
               fill=(120, 95, 60, 255), width=max(2, int(self.L(3))))
        d.rectangle([cx + self.L(12), cy - h * 0.55, cx + self.L(48), cy - h * 0.30],
                    fill=(70, 48, 28, 255))
        self.contact_shadow(cu, cv, w_px * 0.6, 10)

    # ---------------------------------------------------------------- pemakaman
    def gravestone(self, cu, cv, h_px=110, shape="bulat", tilt_deg=0):
        """Nisan BARU: 3 bentuk — bulat / lancip / persegi; boleh miring
        sedikit (tua), pangkal MENANCAP di tanah + bayangan kontak."""
        tmp = Image.new("RGBA", (int(self.L(140)), int(self.L(h_px + 40))), (0, 0, 0, 0))
        dd = ImageDraw.Draw(tmp)
        w, h = self.L(80), self.L(h_px)
        x0, y0 = (tmp.width - w) / 2, tmp.height - h - self.L(6)
        if shape == "bulat":
            dd.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=int(w / 2),
                                 fill=NISAN + (255,))
        elif shape == "lancip":
            dd.polygon([(x0, y0 + h), (x0, y0 + self.L(30)), (x0 + w / 2, y0),
                        (x0 + w, y0 + self.L(30)), (x0 + w, y0 + h)], fill=NISAN + (255,))
        else:
            dd.rectangle([x0, y0, x0 + w, y0 + h], fill=NISAN + (255,))
        dd.line([x0 + w * 0.25, y0 + h * 0.45, x0 + w * 0.75, y0 + h * 0.45],
                fill=NISAN_SH + (255,), width=max(2, int(self.L(3))))
        dd.line([x0 + w * 0.25, y0 + h * 0.65, x0 + w * 0.75, y0 + h * 0.65],
                fill=NISAN_SH + (255,), width=max(2, int(self.L(3))))
        tmp = tmp.rotate(tilt_deg, resample=Image.BICUBIC,
                         center=(tmp.width // 2, tmp.height - self.L(6)))
        self.img.alpha_composite(tmp, (int(self.x(cu)) - tmp.width // 2,
                                       int(self.y(cv)) - tmp.height + int(self.L(6))))
        self.contact_shadow(cu, cv, 45, 7)

    def graveyard(self, cu, cv, w_px=520):
        """Pemakaman: gundukan tanah + 3 nisan + pagar kayu rendah.
        (cu, cv) = tengah alas area pemakaman."""
        d = ImageDraw.Draw(self.img)
        cx, cy, w = self.x(cu), self.y(cv), self.L(w_px)
        # pagar DULU (di belakang), lalu gundukan menutupi kaki pagar,
        # lalu nisan di depan — bilah pagar tidak boleh memotong nisan
        self.fence_wood_low([((cx - w * 0.55) / self.W, (cy + self.L(10)) / self.H),
                             ((cx - w * 0.18) / self.W, (cy + self.L(16)) / self.H),
                             ((cx + w * 0.18) / self.W, (cy + self.L(16)) / self.H),
                             ((cx + w * 0.55) / self.W, (cy + self.L(10)) / self.H)])
        d.ellipse([cx - w / 2, cy - self.L(26), cx + w / 2, cy + self.L(14)],
                  fill=(28, 24, 18, 255))
        self.gravestone((cx - self.L(150)) / self.W, (cy - self.L(6)) / self.H, 120, "bulat", -4)
        self.gravestone((cx) / self.W, (cy - self.L(14)) / self.H, 140, "lancip", 0)
        self.gravestone((cx + self.L(150)) / self.W, (cy - self.L(6)) / self.H, 105, "persegi", 6)

    # ---------------------------------------------------------------- kabut
    def fog_band(self, boost=1.0):
        """Pita kabut v1.6: RGB (184,193,211), alpha maks 23/255 (~9%),
        tepi kiri-kanan disamarkan (jendela alpha 15%). boost=3 seperti
        demo 60 dtk (alpha maks ~69) supaya kelihatan."""
        W, H = self.W, self.H
        h = int(self.L(400))
        xs = np.linspace(0, 1, W)[None, :]
        win = np.minimum(1, np.minimum(xs, 1 - xs) / 0.15)
        # HALUS sepanjang x (jumlah sinus, bukan noise per kolom — cacat
        # ronde 1: noise acak jadi garis-garis vertikal di seluruh frame)
        smooth = (np.sin(xs * 2 * np.pi * 2 + 0.5) + np.sin(xs * 2 * np.pi * 5 + 1.7)) / 2
        alpha = (14 + 9 * smooth) * boost
        alpha = np.clip(alpha * win, 0, 23 * boost)
        band = np.zeros((h, W, 4), dtype=np.uint8)
        band[..., 0], band[..., 1], band[..., 2] = FOG_RGB
        band[..., 3] = np.tile(alpha, (h, 1)).astype(np.uint8)
        # pudar vertikal di tepi atas-bawah pita
        fade = np.linspace(0, 1, h)[:, None]
        fade = np.minimum(fade, fade[::-1]) * 2
        band[..., 3] = (band[..., 3].astype(float) * np.clip(fade, 0, 1)).astype(np.uint8)
        return Image.fromarray(band, "RGBA")

    def paste_fog(self, y_v=1300 / 1920, boost=3.0, x_px=0):
        band = self.fog_band(boost=boost)
        self.img.alpha_composite(band, (int(x_px), int(self.y(y_v))))
        self.img.alpha_composite(band, (int(x_px) - self.W, int(self.y(y_v))))

    # ---------------------------------------------------------------- interior
    def interior_wall(self, plank_w_px=54):
        """Dinding papan vertikal interior rumah kayu (duplikat 60 dtk)."""
        d = ImageDraw.Draw(self.img)
        x0 = 0
        k = 0
        while x0 < self.W:
            c = (52, 36, 24) if k % 2 == 0 else (64, 44, 28)
            d.rectangle([x0, 0, x0 + self.L(plank_w_px), self.y(1260 / 1920)], fill=c)
            d.line([x0, 0, x0, self.y(1260 / 1920)], fill=(30, 20, 13, 255),
                   width=max(2, int(self.L(3))))
            x0 += self.L(plank_w_px)
            k += 1

    def interior_floor(self, y0_v=1260 / 1920):
        d = ImageDraw.Draw(self.img)
        y0 = self.y(y0_v)
        d.rectangle([0, y0, self.W, self.H], fill=(46, 32, 19, 255))
        for yy in range(int(y0), self.H, int(self.L(90))):
            d.line([0, yy, self.W, yy], fill=(26, 18, 12, 255), width=max(2, int(self.L(4))))

    def wall_clock(self, cu, cv, r_px=70, time_h=0, time_m=0):
        """Jam dinding bundar berpendar (v1.6: jam dinding sudah disebut,
        kini digambar): muka pucat + jarum jam 12:00 + glow tipis.
        v1.8: aset gambar — muka jam + jarum 10:10 (pendek ke 10, panjang
        ke 2); bila aset tak ada, gambar-kode v1.7 yang dipakai."""
        d = ImageDraw.Draw(self.img)
        cx, cy, r = self.x(cu), self.y(cv), self.L(r_px)
        self.radial_glow(cu, cv, r_px * 2, MOON, 40)
        # v1.8: aset gambar (jam 10:10) sebesar 2r; fallback kode v1.7.
        if self.paste_aset("jam_dinding.png", cx, cy, r_px * 2,
                           anchor=(0.5, 0.5)):
            return
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(220, 225, 235, 255),
                  outline=(40, 40, 55, 255), width=max(2, int(self.L(4))))
        for a in range(0, 360, 30):
            x1 = cx + r * 0.8 * math.cos(math.radians(a))
            y1 = cy + r * 0.8 * math.sin(math.radians(a))
            x2 = cx + r * 0.92 * math.cos(math.radians(a))
            y2 = cy + r * 0.92 * math.sin(math.radians(a))
            d.line([(x1, y1), (x2, y2)], fill=(40, 40, 55, 255), width=max(2, int(self.L(3))))
        # jarum: jam 12 (ke atas), menit 0
        d.line([(cx, cy), (cx, cy - r * 0.55)], fill=(20, 20, 30, 255),
               width=max(2, int(self.L(5))))
        d.line([(cx, cy), (cx, cy - r * 0.8)], fill=(20, 20, 30, 255),
               width=max(2, int(self.L(3))))

    def window_4pane(self, x0u, y0v, w_px=176, h_px=180, lit=False):
        """Jendela 4-kotak interior (duplikat 60 dtk home_bg)."""
        d = ImageDraw.Draw(self.img)
        x0, y0, w, h = self.x(x0u), self.y(y0v), self.L(w_px), self.L(h_px)
        d.rectangle([x0, y0, x0 + w, y0 + h], fill=(120, 90, 60, 255))
        if lit:
            d.rectangle([x0 + self.L(8), y0 + self.L(8), x0 + w - self.L(8), y0 + h - self.L(8)],
                        fill=WIN_LIT + (255,))
        else:
            # kaca pucat: bulan terlihat di luar (digambar tipis)
            d.rectangle([x0 + self.L(8), y0 + self.L(8), x0 + w - self.L(8), y0 + h - self.L(8)],
                        fill=(150, 165, 190, 255))
            d.ellipse([x0 + w * 0.55, y0 + h * 0.12, x0 + w * 0.9, y0 + h * 0.42],
                      fill=MOON + (255,))
        d.line([x0 + w / 2, y0, x0 + w / 2, y0 + h], fill=(90, 70, 55, 255),
               width=max(3, int(self.L(6))))
        d.line([x0, y0 + h / 2, x0 + w, y0 + h / 2], fill=(90, 70, 55, 255),
               width=max(3, int(self.L(6))))

    def tikar(self, x0u, y0v, w_px=420, h_px=150):
        """Tikar anyaman di lantai — garis anyaman + tepi; menapak lantai."""
        d = ImageDraw.Draw(self.img)
        x0, y0, w, h = self.x(x0u), self.y(y0v), self.L(w_px), self.L(h_px)
        d.rectangle([x0, y0, x0 + w, y0 + h], fill=(150, 120, 70, 255),
                    outline=(90, 65, 30, 255), width=max(2, int(self.L(4))))
        xx = x0 + self.L(20)
        while xx < x0 + w - self.L(10):
            d.line([xx, y0, xx, y0 + h], fill=(120, 92, 50, 255), width=max(1, int(self.L(2))))
            xx += self.L(20)
        yy = y0 + self.L(20)
        while yy < y0 + h - self.L(10):
            d.line([x0, yy, x0 + w, yy], fill=(120, 92, 50, 255), width=max(1, int(self.L(2))))
            yy += self.L(20)

    def bamboo_bench(self, x0u, y0v, w_px=260, h_px=110):
        """Bangku bambu: papan duduk + 2 kaki menapak lantai."""
        d = ImageDraw.Draw(self.img)
        x0, y0, w, h = self.x(x0u), self.y(y0v), self.L(w_px), self.L(h_px)
        d.rectangle([x0, y0, x0 + w, y0 + self.L(22)], fill=(120, 90, 55, 255))
        for lx in (x0 + self.L(18), x0 + w - self.L(18)):
            d.rectangle([lx - self.L(8), y0 + self.L(22), lx + self.L(8), y0 + h],
                        fill=(90, 65, 35, 255))
        self.contact_shadow((x0 + w / 2) / self.W, (y0 + h) / self.H, w_px * 0.5, 8)

    def small_table(self, x0u, y0v, w_px=240, h_px=120):
        """Meja kecil + lampu minyak di atasnya (interior)."""
        d = ImageDraw.Draw(self.img)
        x0, y0, w, h = self.x(x0u), self.y(y0v), self.L(w_px), self.L(h_px)
        d.rectangle([x0, y0, x0 + w, y0 + self.L(16)], fill=(70, 48, 28, 255))
        for lx in (x0 + self.L(16), x0 + w - self.L(16)):
            d.rectangle([lx - self.L(7), y0 + self.L(16), lx + self.L(7), y0 + h],
                        fill=(70, 48, 28, 255))
        self.oil_lamp((x0 + w / 2) / self.W, (y0 + self.L(2)) / self.H)
        self.contact_shadow((x0 + w / 2) / self.W, (y0 + h) / self.H, w_px * 0.5, 8)

    def shelf_jars(self, x0u, y0v, w_px=300):
        """Rak + guci dapur: 2 rak papan + 3 guci + peralatan gantung."""
        d = ImageDraw.Draw(self.img)
        x0, y0, w = self.x(x0u), self.y(y0v), self.L(w_px)
        for k, yy in enumerate((y0, y0 + self.L(150))):
            d.rectangle([x0, yy, x0 + w, yy + self.L(14)], fill=(70, 48, 28, 255))
            for gx in (0.18, 0.5, 0.82):
                gx_px = x0 + w * gx
                d.ellipse([gx_px - self.L(22), yy - self.L(72), gx_px + self.L(22),
                           yy - self.L(6)], fill=(140, 110, 75, 255))
                d.rectangle([gx_px - self.L(10), yy - self.L(88), gx_px + self.L(10),
                             yy - self.L(70)], fill=(110, 85, 55, 255))
        # peralatan gantung: panci kecil + sendok, masing-masing dengan
        # kait yang menyambung ke rak (tidak melayang)
        d.line([x0 + w * 0.22, y0 + self.L(164), x0 + w * 0.22, y0 + self.L(192)],
               fill=(150, 120, 80, 255), width=max(2, int(self.L(4))))
        d.ellipse([x0 + w * 0.15, y0 + self.L(190), x0 + w * 0.15 + self.L(56),
                   y0 + self.L(240)], fill=(60, 60, 70, 255))
        d.line([x0 + w * 0.85, y0 + self.L(164), x0 + w * 0.85, y0 + self.L(172)],
               fill=(150, 120, 80, 255), width=max(2, int(self.L(4))))
        d.line([x0 + w * 0.85, y0 + self.L(170), x0 + w * 0.85, y0 + self.L(250)],
               fill=(150, 120, 80, 255), width=max(2, int(self.L(5))))

    def pot_steam(self, cu, cv, w_px=130):
        """Panci + uap (dapur): panci menapak di rak/kompor + uap 3 garis."""
        d = ImageDraw.Draw(self.img)
        cx, cy, w = self.x(cu), self.y(cv), self.L(w_px)
        d.rectangle([cx - w / 2, cy - self.L(46), cx + w / 2, cy], fill=(70, 70, 80, 255))
        d.ellipse([cx - w / 2, cy - self.L(58), cx + w / 2, cy - self.L(34)],
                  fill=(100, 100, 112, 255))
        for dx in (-30, 0, 30):
            d.line([(cx + self.L(dx), cy - self.L(70)), (cx + self.L(dx + 8), cy - self.L(110)),
                    (cx + self.L(dx), cy - self.L(150))], fill=(200, 205, 215, 120),
                   width=max(2, int(self.L(4))))

    def bathroom_tiles(self, y0_v=1260 / 1920):
        """Kamar mandi: ubin biru + keran (dinding bawah)."""
        d = ImageDraw.Draw(self.img)
        y0 = self.y(y0_v)
        d.rectangle([0, y0, self.W, self.H], fill=(38, 58, 88, 255))
        yy = y0
        while yy < self.H:
            d.line([0, yy, self.W, yy], fill=(24, 38, 62, 255), width=max(1, int(self.L(2))))
            yy += self.L(90)
        xx = 0
        while xx < self.W:
            d.line([xx, y0, xx, self.H], fill=(24, 38, 62, 255), width=max(1, int(self.L(2))))
            xx += self.L(90)
        # keran
        kx, ky = self.x(0.5), y0 + self.L(120)
        d.line([(kx, ky), (kx, ky - self.L(60))], fill=(180, 185, 195, 255),
               width=max(3, int(self.L(8))))
        d.line([(kx, ky - self.L(60)), (kx + self.L(50), ky - self.L(60))],
               fill=(180, 185, 195, 255), width=max(3, int(self.L(8))))
        d.line([(kx + self.L(50), ky - self.L(60)), (kx + self.L(50), ky - self.L(20))],
               fill=(180, 185, 195, 255), width=max(3, int(self.L(6))))

# ------------------------------------------------------------------ komposit
def build_road_bg(W=1080, H=1920):
    """Eksterior jalan kampung malam — latar utama serial (patokan 60 dtk).
    Urutan lapis: langit -> bintang -> bulan -> siluet jauh -> tanah ->
    jalan -> rumah -> pagar -> pohon -> rumput -> lentera -> kunang-kunang
    -> kabut. Pohon pisang di KANAN horizon (patokan 60 dtk), bulan bebas."""
    L = Latar(W, H)
    L.sky()
    L.stars()
    L.moon()                       # bulan kanan atas, TIDAK tertutup tajuk (patokan 60 dtk)
    if W > H:
        # v1.8: aset gambar — isi langit tengah landscape (pita awan malam).
        # Patokan 60 dtk dipertahankan: bulan TETAP di u=0,769, tidak digeser.
        # Portrait tidak berubah (cabang ini tidak diambil).
        L.paste_sky_band()
    L.distant_trees()
    L.ground()
    L.road()
    # rumah: kiri = rumah Diki (dekat, besar), kanan = rumah jauh,
    # tengah = gubuk jauh. Jendela rumah jauh digeser ke KIRI (x=770)
    # supaya TIDAK tertutup rumpun pisang (perbaikan v1.7 atas demo 60 dtk).
    L.house(30 / 1080, 1050 / 1920, 310, 450, 120, (120, 100, 78, 96), door=True)
    L.house(745 / 1080, 1005 / 1920, 260, 245, 85, (25, 80, 64, 80))
    L.house(565 / 1080, 1140 / 1920, 90, 110, 50, (35, 40, 26, 32), tiny=True)
    # pagar bambu kanan jalan (tiang pertama = gantungan lentera)
    L.fence_bamboo(840 / 1080, 1260 / 1920, 1060 / 1080, 1780 / 1920)
    # pagar kayu rendah kiri di tepi jalan
    L.fence_wood_low([(360 / 1080, 1420 / 1920), (400 / 1080, 1490 / 1920),
                      (440 / 1080, 1565 / 1920), (475 / 1080, 1640 / 1920)])
    # RUMPUN PISANG — PATOKAN 60 dtk (bukan pohon raksasa 30 dtk)
    L.banana_plant(990 / 1080, 1300 / 1920, 0.95, lean=-1)
    L.banana_plant(905 / 1080, 1245 / 1920, 0.55, lean=1)
    # palem di horizon ANTARA rumah kiri dan gubuk — batang + tajuk
    # terlihat utuh (cacat ronde 1: palem di belakang rumah, hanya
    # pelepah yang nongol di atas atap seperti laba-laba)
    L.palm_tree(0.42, 0.651, 1.0)
    # semak + batu di foreground BAWAH, bebas dari rumah/pagar
    L.bush(0.10, 0.88, 130, 70)
    L.big_rock(0.10, 0.93, 120, 55)
    L.grass_tufts()
    # lentera gantung di tiang pagar pertama (hook: bergoyang sendiri)
    L.hanging_lantern(840 / 1080, 1200 / 1920, swing_deg=6.0, lit=True)
    # tiang lampu jalan di tepi kiri jalan
    L.streetlamp(0.335, 0.845, 330)
    L.fireflies()
    L.paste_fog(1300 / 1920, boost=3.0, x_px=-100)
    L.paste_fog(1520 / 1920, boost=3.0, x_px=-300)
    return L.img


def build_home_bg(W=1080, H=1920):
    """Depan rumah / teras (gaya f_012, duplikat demo 60 dtk + jam +
    tikar + bangku): dinding papan, atap, jendela 4-kotak, pintu besar,
    meja + lentera, lantai teras, daun pisang menjuntai di sudut."""
    L = Latar(W, H)
    L.img = Image.new("RGBA", (W, H), (58, 40, 26, 255))
    L.interior_wall()
    d = ImageDraw.Draw(L.img)
    d.polygon([(0, L.y(380 / 1920)), (L.x(120 / 1080), L.y(130 / 1920)),
               (L.x(960 / 1080), L.y(130 / 1920)), (W, L.y(380 / 1920))],
              fill=(38, 26, 36, 255))
    for _yv in (200, 260, 320):
        _yy = L.y(_yv / 1920)
        _x0 = W * 0.5 - (W * 0.5 - 0) * (_yy - L.y(130 / 1920)) / (L.y(380 / 1920) - L.y(130 / 1920))
        d.line([(W * (_yy - L.y(130 / 1920)) / (L.y(380 / 1920) - L.y(130 / 1920)) * 0.12, _yy),
                (W - W * (_yy - L.y(130 / 1920)) / (L.y(380 / 1920) - L.y(130 / 1920)) * 0.12, _yy)],
               fill=(60, 45, 55, 255), width=max(2, int(L.L(3))))
    # v1.8: aset gambar — tekstur genteng (overlay di atas atap kode, dipotong
    # mengikuti trapesium atap; 22 baris atas aset dilewati supaya yang
    # terlihat baris genteng biasa, bukan bubung). Bila aset tak ada,
    # garis genteng v1.7 tetap.
    _atap = _load_aset("atap_teras.png")
    if _atap is not None:
        _sc = W / _atap.width
        _ah = int(_atap.height * _sc)
        _by0 = int(L.y(130 / 1920) - 22 * _sc)
        _rmask = Image.new("L", (W, _ah), 0)
        _md = ImageDraw.Draw(_rmask)
        _md.polygon([(0, L.y(380 / 1920) - _by0),
                     (L.x(120 / 1080), L.y(130 / 1920) - _by0),
                     (L.x(960 / 1080), L.y(130 / 1920) - _by0),
                     (W, L.y(380 / 1920) - _by0)], fill=255)
        _rmask = _rmask.filter(ImageFilter.GaussianBlur(max(1, int(L.L(3)))))
        L.paste_aset_box("atap_teras.png", (0, _by0, W, _by0 + _ah), mask=_rmask)
    L.window_4pane(632 / 1080, 772 / 1920, 176, 180, lit=False)
    L.wall_clock(0.22, 0.42, 70)
    # kusen pintu + interior gelap
    d.rectangle([L.x(368 / 1080), L.y(688 / 1920), L.x(572 / 1080), L.y(1260 / 1920)],
                fill=(30, 21, 14, 255))
    d.rectangle([L.x(380 / 1080), L.y(700 / 1920), L.x(560 / 1080), L.y(1260 / 1920)],
                fill=(8, 8, 14, 255))
    # meja + lentera kiri (menapak lantai teras)
    d.line([(L.x(110 / 1080), L.y(1150 / 1920)), (L.x(240 / 1080), L.y(1150 / 1920))],
           fill=(70, 48, 28, 255), width=max(3, int(L.L(10))))
    d.line([(L.x(130 / 1080), L.y(1150 / 1920)), (L.x(130 / 1080), L.y(1260 / 1920))],
           fill=(70, 48, 28, 255), width=max(3, int(L.L(8))))
    d.line([(L.x(220 / 1080), L.y(1150 / 1920)), (L.x(220 / 1080), L.y(1260 / 1920))],
           fill=(70, 48, 28, 255), width=max(3, int(L.L(8))))
    L.oil_lamp(175 / 1080, 1150 / 1920)
    L.interior_floor()
    # tikar + bangku bambu di teras
    L.tikar(0.60, 0.72, 420, 150)
    L.bamboo_bench(0.62, 0.66, 260, 110)
    # daun pisang di sudut atas — pangkal di sudut, ujung KE DALAM frame.
    # v1.8: aset gambar (helai besar); kanan = asli (pangkal di kanan-atas),
    # kiri = cermin horizontal. Bila aset tak ada: daun kode v1.7.
    if not L.paste_aset("daun_pisang.png", W, 0, 430, anchor=(1.0, 0.0)):
        L.banana_leaf(L.x(1040 / 1080), L.y(40 / 1920), 360, 120, -170)
    if not L.paste_aset("daun_pisang.png", 0, 0, 430, anchor=(0.0, 0.0),
                        flip=True):
        L.banana_leaf(L.x(40 / 1080), L.y(40 / 1920), 380, 130, -10)
    return L.img


def build_graveyard_bg(W=1080, H=1920):
    """Kebun belakang / pemakaman: pohon rindang berakar + bambu +
    pemakaman + sumur + gerbang — semua menapak tanah."""
    L = Latar(W, H)
    L.sky()
    L.stars()
    L.moon()                       # bulan kanan atas, TIDAK tertutup tajuk (patokan 60 dtk)
    if W > H:
        # v1.8: aset gambar — isi langit tengah landscape (pita awan malam).
        # Patokan 60 dtk dipertahankan: bulan TETAP di u=0,769, tidak digeser.
        # Portrait tidak berubah (cabang ini tidak diambil).
        L.paste_sky_band()
    L.distant_trees()
    L.ground()
    L.road()
    L.big_tree(0.16, 0.70, 1.0)
    L.bamboo_clump(0.86, 0.685, 1.0)
    L.banana_plant(0.72, 0.68, 0.7, lean=1)
    L.grass_tufts()
    L.graveyard(0.48, 0.80, 520)
    L.well(0.12, 0.88, 210, 150)
    L.bamboo_gate(0.48, 0.99, 260, 260)
    L.fence_bamboo(0.62, 0.70, 0.98, 0.92)
    L.fireflies()
    L.paste_fog(1300 / 1920, boost=3.0, x_px=-100)
    L.paste_fog(1520 / 1920, boost=3.0, x_px=-300)
    return L.img


def build_interior_bg(W=1080, H=1920):
    """Interior ruang tamu rumah kayu: dinding papan, jendela + bulan,
    jam dinding, meja + lampu minyak, tikar, bangku bambu, rak + guci,
    pintu terbuka gelap."""
    L = Latar(W, H)
    L.img = Image.new("RGBA", (W, H), (20, 27, 51, 255))
    L.interior_wall()
    d = ImageDraw.Draw(L.img)
    L.window_4pane(0.60, 0.30, 176, 180, lit=False)
    # jam di atas rak (cacat ronde 1: jam menabrak guci di rak)
    L.wall_clock(0.20, 0.16, 70)
    # pintu terbuka yang gelap (kanan)
    d.rectangle([L.x(0.82), L.y(0.42), L.x(0.97), L.y(0.656)], fill=(30, 21, 14, 255))
    d.rectangle([L.x(0.84), L.y(0.44), L.x(0.95), L.y(0.656)], fill=(8, 8, 14, 255))
    L.interior_floor()
    L.small_table(0.08, 0.70, 240, 120)
    L.tikar(0.38, 0.78, 420, 150)
    L.bamboo_bench(0.68, 0.72, 260, 110)
    L.shelf_jars(0.06, 0.30, 300)
    # kompor di bawah panci (cacat ronde 1: panci melayang di depan pintu)
    _d = ImageDraw.Draw(L.img)
    _d.rectangle([L.x(0.80) - L.L(75), L.y(0.60), L.x(0.80) + L.L(75), L.y(0.656)],
                 fill=(30, 30, 36, 255))
    L.pot_steam(0.80, 0.60, 130)
    L.paste_fog(1300 / 1920, boost=0.0)  # TIDAK ada kabut di interior (v1.6)
    return L.img


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    build_road_bg().save(f"{out}/uji-jalan-portrait.png")
    build_road_bg(1920, 1080).save(f"{out}/uji-jalan-landscape.png")
    build_home_bg().save(f"{out}/uji-teras-portrait.png")
    build_home_bg(1920, 1080).save(f"{out}/uji-teras-landscape.png")
    build_graveyard_bg().save(f"{out}/uji-pemakaman-portrait.png")
    build_graveyard_bg(1920, 1080).save(f"{out}/uji-pemakaman-landscape.png")
    build_interior_bg().save(f"{out}/uji-interior-portrait.png")
    build_interior_bg(1920, 1080).save(f"{out}/uji-interior-landscape.png")
    print("OK 8 frame uji")

#!/usr/bin/env python3
"""Rumah jadul — Horror Village v1.9.

10 varian contoh rumah tradisional Indonesia (versi gratis; 25 varian lengkap di versi berbayar), digambar dengan KODE (Python +
PIL), tanpa generator gambar AI. Modul pendamping `latar_horor.py`
(v1.7): konvensi sama — SEMUA posisi dalam fraksi kanvas (u = x/W,
v = y/H), SEMUA panjang dalam satuan tinggi kanvas (px portrait,
H/1920) lewat `L.L()`, ditambah skala per-rumah `s`.

Tiap rumah = satu fungsi `nama(L, cu, cv, s=1.0)`:
- (cu, cv) = TENGAH alas bangunan di garis tanah.
- s = skala (ukuran bawaan: lebar ~300-420 px portrait, tinggi
  menyesuaikan jenis rumah; gubuk lebih kecil, betang lebih panjang).
- Fungsi hanya memakai objek L yang dilewatkan (L.x, L.y, L.L,
  L.contact_shadow, L.radial_glow) + konstanta warna LOKAL modul ini.
- Modul ini TIDAK mengimpor latar_horor di top-level (hindari circular
  import — latar_horor.py nanti mengimpor modul ini). Test harness di
  bawah `if __name__ == "__main__":` boleh mengimpor Latar.

Aturan menapak (WAJIB, prinsip menapak): tiap rumah punya dinding + atap
(bentuk khas tiap varian) + pintu + jendela (sebagian menyala amber
WIN_LIT) + L.contact_shadow() di alas. Semua menapak tanah / di atas
tiang panggung yang menapak. TIDAK ADA yang melayang. 0 piksel
merah-darah: tidak ada warna dengan R>180, G<70, B<70 di modul ini.
Tanpa watermark, tanpa orang. Deterministik (tanpa random; bercak
cat mengelupas rumah_tua memakai seed tetap).
"""
import math
import random

from PIL import ImageDraw

# ---------------------------------------------------------------- palet lokal
# (disalin dari latar_horor.py v1.7 seperlunya, + warna khas rumah jadul)
WOOD = (52, 38, 26)           # dinding rumah papan
WOOD_D = (30, 21, 14)
WOOD_L = (64, 44, 28)
WOOD_MID = (74, 54, 34)
ROOF = (14, 12, 22)
ROOF_EDGE = (110, 70, 50)
WIN_DARK = (24, 28, 48)
WIN_FRAME = (40, 54, 96)
WIN_LIT = (255, 180, 90)
AMBER = (255, 179, 71)
BAMBOO = (52, 88, 44)
BAMBOO_L = (96, 120, 62)      # bambu kering / anyaman terang
BAMBOO_D = (38, 58, 30)
IJUK = (58, 44, 26)           # ijuk / jerami gelap
IJUK_L = (96, 74, 40)
IJUK_D = (36, 28, 16)
GENTENG = (150, 74, 46)       # genteng tanah liat (R=150, aman dari aturan darah)
GENTENG_D = (110, 52, 34)
SENG = (96, 104, 116)         # atap seng malam
SENG_D = (64, 70, 80)
JATI = (40, 28, 18)           # kayu jati tua gelap
JATI_L = (58, 42, 26)
PLASTER = (128, 110, 86)      # dinding bata plester malam
PLASTER_D = (96, 82, 62)
GEDEK = (138, 116, 68)        # anyaman gedek
GEDEK_D = (104, 86, 50)
BILIK = (120, 100, 58)        # anyaman bilik bambu
BILIK_D = (88, 72, 42)
CARVE = (150, 110, 55)        # ukiran / ornamen emas kusam
LUMBUNG_W = (88, 62, 34)


# ------------------------------------------------------------------ util
def _base(L, cu, cv):
    """(cx, by) piksel: tengah alas di garis tanah."""
    return L.x(cu), L.y(cv)


def _wall(L, cx, by, w, h, color, plank="v", plank_color=None):
    """Dinding persegi berpusat di cx, alas di by (piksel absolut).
    plank: 'v' papan vertikal, 'h' papan horizontal, 'weave' anyaman,
    'gedek' anyaman diagonal, None polos. Mengembalikan (x0, y0)."""
    d = ImageDraw.Draw(L.img)
    x0, y0 = cx - w / 2, by - h
    d.rectangle([x0, y0, cx + w / 2, by], fill=color + (255,))
    pc = plank_color or WOOD_D
    if plank == "v":
        px = x0 + L.L(24)
        while px < cx + w / 2 - L.L(4):
            d.line([px, y0, px, by], fill=pc + (255,), width=max(1, int(L.L(2))))
            px += L.L(24)
    elif plank == "h":
        py = y0 + L.L(24)
        while py < by - L.L(4):
            d.line([x0, py, cx + w / 2, py], fill=pc + (255,), width=max(1, int(L.L(2))))
            py += L.L(24)
    elif plank == "weave":
        step = L.L(26)
        py = y0 + step
        while py < by - L.L(4):
            d.line([x0, py, cx + w / 2, py], fill=pc + (255,), width=max(1, int(L.L(3))))
            py += step
        px = x0 + step
        while px < cx + w / 2 - L.L(4):
            d.line([px, y0, px, by], fill=pc + (200,), width=max(1, int(L.L(2))))
            px += step
    elif plank == "gedek":
        # anyaman diagonal — digambar di layer sebesar dinding lalu
        # ditempel, supaya garis TIDAK bocor ke luar dinding (cacat
        # ronde 2 v1: garis diagonal menyilang seluruh frame).
        from PIL import Image
        layer = Image.new("RGBA", (max(1, int(w)), max(1, int(h))), (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        step = L.L(30)
        px = -h
        while px < w + h:
            dl.line([px, h, px + h, 0], fill=pc + (255,), width=max(1, int(L.L(2))))
            px += step
        px = 0
        while px < w + 2 * h:
            dl.line([px, h, px - h, 0], fill=pc + (200,), width=max(1, int(L.L(2))))
            px += step
        L.img.alpha_composite(layer, (int(x0), int(y0)))
    return x0, y0


def _door(L, cx, by, w=64, h=150, color=(12, 10, 18)):
    """Pintu gelap 2 daun, alas di by."""
    d = ImageDraw.Draw(L.img)
    x0, y0 = cx - L.L(w) / 2, by - L.L(h)
    d.rectangle([x0 - L.L(6), y0 - L.L(6), x0 + L.L(w) + L.L(6), by],
                fill=WOOD_D + (255,))
    d.rectangle([x0, y0, x0 + L.L(w), by], fill=color + (255,))
    d.line([x0 + L.L(w) / 2, y0, x0 + L.L(w) / 2, by], fill=WOOD_D + (255,),
           width=max(2, int(L.L(3))))
    d.ellipse([x0 + L.L(w) / 2 - L.L(4), by - L.L(h) * 0.45 - L.L(4),
               x0 + L.L(w) / 2 + L.L(4), by - L.L(h) * 0.45 + L.L(4)],
              fill=CARVE + (255,))
    return x0, y0


def _win(L, x, y, w, h, lit=True, jalusi=False, shutters=False):
    """Jendela di (x, y) piksel absolut (sudut kiri-atas). lit = menyala
    amber + glow; jalusi = kisi-kisi horizontal rapat; shutters = daun
    penutup gelap di kiri-kanan."""
    d = ImageDraw.Draw(L.img)
    w, h = L.L(w), L.L(h)
    d.rectangle([x - L.L(8), y - L.L(8), x + w + L.L(8), y + h + L.L(8)],
                fill=WIN_FRAME + (255,))
    if lit:
        L.radial_glow((x + w / 2) / L.W, (y + h / 2) / L.H, 130, (255, 170, 70), 60)
        d.rectangle([x, y, x + w, y + h], fill=WIN_LIT + (255,))
        bar = (120, 70, 30, 255)
    else:
        d.rectangle([x, y, x + w, y + h], fill=WIN_DARK + (255,))
        bar = WIN_FRAME + (255,)
    if jalusi:
        for k in range(1, 6):
            yy = y + h * k / 6
            d.line([x, yy, x + w, yy], fill=bar, width=max(2, int(L.L(3))))
        d.line([x + w / 2, y, x + w / 2, y + h], fill=bar, width=max(2, int(L.L(3))))
    else:
        d.line([x + w / 2, y, x + w / 2, y + h], fill=bar, width=max(2, int(L.L(4))))
        d.line([x, y + h / 2, x + w, y + h / 2], fill=bar, width=max(2, int(L.L(4))))
    if shutters:
        d.rectangle([x - L.L(34), y, x - L.L(12), y + h], fill=(20, 16, 28, 255))
        d.rectangle([x + w + L.L(12), y, x + w + L.L(34), y + h], fill=(20, 16, 28, 255))
    return x, y


def _stilts(L, cx, by, w, h_stilt, color=WOOD_D, n=4):
    """Tiang panggung dari alas dinding (by - h_stilt) ke tanah (by),
    + balok melintang di bawah dinding. by = garis tanah."""
    d = ImageDraw.Draw(L.img)
    top = by - L.L(h_stilt)
    for k in range(n):
        fx = 0.08 + (0.84 * k / (n - 1) if n > 1 else 0.42)
        px = cx - w / 2 + w * fx
        d.rectangle([px - L.L(7), top, px + L.L(7), by], fill=color + (255,))
    d.rectangle([cx - w / 2 - L.L(6), top - L.L(10), cx + w / 2 + L.L(6), top],
                fill=WOOD + (255,))
    return top


def _stairs(L, cx, by, w_steps=120, n=4, step_h=26, from_y=None):
    """Tangga kayu naik ke from_y (bawaan: alas dinding panggung),
    kaki tangga menapak tanah di by."""
    d = ImageDraw.Draw(L.img)
    top_y = by - L.L(n * step_h) if from_y is None else from_y
    sw = L.L(w_steps)
    for k in range(n):
        y1 = by - L.L(k * step_h)
        y0 = y1 - L.L(step_h)
        xw = sw * (1 - k / (n + 1.0))
        d.rectangle([cx - xw / 2, y0, cx + xw / 2, y1], fill=WOOD_L + (255,))
        d.line([cx - xw / 2, y0, cx + xw / 2, y0], fill=WOOD_D + (255,),
               width=max(1, int(L.L(2))))
    return top_y


def _roof_gable(L, x0, x1, wt, rh, color=ROOF, edge=ROOF_EDGE, apex_dx=0):
    """Atap pelana: segitiga, bubungan di tengah (apex_dx = geser bubungan)."""
    d = ImageDraw.Draw(L.img)
    cx = (x0 + x1) / 2 + L.L(apex_dx)
    e = L.L(18)
    d.polygon([(x0 - e, wt), (cx, wt - L.L(rh)), (x1 + e, wt)], fill=color + (255,))
    d.line([x0 - e, wt, x1 + e, wt], fill=edge + (255,), width=max(3, int(L.L(5))))
    return wt - L.L(rh)


def _roof_limas(L, x0, x1, wt, rh, color=ROOF, edge=ROOF_EDGE, ridge=90):
    """Atap limas 4 sisi: trapesium + bubungan datar di atas."""
    d = ImageDraw.Draw(L.img)
    cx = (x0 + x1) / 2
    e = L.L(16)
    rw = L.L(ridge) / 2
    d.polygon([(x0 - e, wt), (cx - rw, wt - L.L(rh)), (cx + rw, wt - L.L(rh)),
               (x1 + e, wt)], fill=color + (255,))
    d.line([x0 - e, wt, x1 + e, wt], fill=edge + (255,), width=max(3, int(L.L(5))))
    d.line([cx - rw, wt - L.L(rh), cx + rw, wt - L.L(rh)], fill=edge + (255,),
           width=max(3, int(L.L(5))))
    d.line([x0 - e, wt, cx - rw, wt - L.L(rh)], fill=edge + (180,),
           width=max(1, int(L.L(2))))
    d.line([x1 + e, wt, cx + rw, wt - L.L(rh)], fill=edge + (180,),
           width=max(1, int(L.L(2))))
    return wt - L.L(rh)


def _roof_saddle(L, x0, x1, wt, rh, tip_lift=1.0, color=ROOF, edge=ROOF_EDGE):
    """Atap pelana melengkung (gonjong / tongkonan): ujung menjulang ke
    atas, tengah lebih rendah (kurva sadel). tip_lift = seberapa tinggi
    ujung relatif terhadap rh."""
    d = ImageDraw.Draw(L.img)
    e = L.L(22)
    n = 24
    top = []
    for k in range(n + 1):
        t = k / n
        x = (x0 - e) + ((x1 + e) - (x0 - e)) * t
        # sadel: ujung di wt-rh, tengah di wt-rh*0.35
        y = wt - L.L(rh) * (0.35 + 0.65 * (2 * t - 1) ** 2) * tip_lift
        top.append((x, y))
    pts = top + [(x1 + e, wt), (x0 - e, wt)]
    d.polygon(pts, fill=color + (255,))
    d.line(top, fill=edge + (255,), width=max(3, int(L.L(4))))
    d.line([x0 - e, wt, x1 + e, wt], fill=edge + (255,), width=max(3, int(L.L(5))))
    return wt - L.L(rh) * 0.35


def _roof_ijuk(L, x0, x1, wt, rh, layers=3):
    """Atap ijuk tebal berlapis: trapesium bertumpuk, tiap lapis sedikit
    lebih sempit + pinggiran berumbai (garis vertikal pendek)."""
    d = ImageDraw.Draw(L.img)
    e = L.L(20)
    for k in range(layers):
        f0 = k / layers
        f1 = (k + 1) / layers
        yb = wt - L.L(rh) * f0
        yt = wt - L.L(rh) * f1
        inset = L.L(14) * k
        col = IJUK if k % 2 == 0 else IJUK_L
        d.polygon([(x0 - e + inset, yb), (x0 - e + inset + L.L(46), yt),
                   (x1 + e - inset - L.L(46), yt), (x1 + e - inset, yb)],
                  fill=col + (255,))
        # rumbai di tepi bawah tiap lapis
        xx = x0 - e + inset + L.L(8)
        while xx < x1 + e - inset - L.L(8):
            d.line([xx, yb - L.L(4), xx, yb + L.L(10)], fill=IJUK_D + (255,),
                   width=max(1, int(L.L(2))))
            xx += L.L(16)
    d.line([x0 - e, wt, x1 + e, wt], fill=IJUK_D + (255,), width=max(3, int(L.L(5))))
    return wt - L.L(rh)


def _roof_genteng(L, x0, x1, wt, rh, apex_dx=0):
    """Atap genteng tanah liat: pelana + garis susun genteng.
    Sambungan vertikal dipotong mengikuti sisi miring segitiga supaya
    tidak menusuk keluar atap (cacat ronde 2 v1)."""
    d = ImageDraw.Draw(L.img)
    top = _roof_gable(L, x0, x1, wt, rh, color=GENTENG, edge=GENTENG_D, apex_dx=apex_dx)
    cx = (x0 + x1) / 2 + L.L(apex_dx)
    for k in range(1, 4):
        f = k / 4
        y = wt - L.L(rh) * f
        hw = ((x1 - x0) / 2 + L.L(18)) * (1 - f)
        d.line([cx - hw, y, cx + hw, y], fill=GENTENG_D + (255,),
               width=max(1, int(L.L(2))))
    e = L.L(18)
    xx = x0 + L.L(20)
    while xx < x1 - L.L(10):
        if xx < cx:
            y_edge = wt - (wt - top) * (xx - (x0 - e)) / max(1.0, cx - (x0 - e))
        else:
            y_edge = wt - (wt - top) * ((x1 + e) - xx) / max(1.0, (x1 + e) - cx)
        d.line([xx, wt - L.L(8), xx + L.L(6), y_edge + L.L(8)],
               fill=GENTENG_D + (160,), width=max(1, int(L.L(2))))
        xx += L.L(28)
    return top


def _roof_seng(L, x0, x1, wt, rh):
    """Atap seng: pelana abu-abu + sambungan vertikal yang mengikuti
    sisi miring (bukan menyatu ke bubungan — itu terbaca seperti atap
    limas/piramida, cacat ronde 2 v1)."""
    d = ImageDraw.Draw(L.img)
    top = _roof_gable(L, x0, x1, wt, rh, color=SENG, edge=SENG_D)
    cx = (x0 + x1) / 2
    e = L.L(18)
    xx = x0 + L.L(30)
    while xx < x1 - L.L(10):
        if xx < cx:
            y_edge = wt - (wt - top) * (xx - (x0 - e)) / max(1.0, cx - (x0 - e))
        else:
            y_edge = wt - (wt - top) * ((x1 + e) - xx) / max(1.0, (x1 + e) - cx)
        d.line([xx, wt - L.L(4), xx, y_edge + L.L(8)],
               fill=SENG_D + (255,), width=max(1, int(L.L(2))))
        xx += L.L(44)
    return top


def _shadow(L, cu, cv, w_px, s=1.0):
    L.contact_shadow(cu, cv, w_px * 0.58 * s, 10 * s)


def rumah_panggung_kayu(L, cu, cv, s=1.0):
    """Tiang tinggi, tangga kayu depan, atap pelana."""
    cx, by = _base(L, cu, cv)
    w, wall_h, stilt_h = L.L(320 * s), L.L(200 * s), L.L(110 * s)
    _shadow(L, cu, cv, 320, s)
    wall_top = _stilts(L, cx, by, w, 110 * s)
    x0, y0 = _wall(L, cx, wall_top, w, wall_h, WOOD)
    _roof_gable(L, x0, x0 + w, y0, 110 * s)
    _door(L, cx, wall_top, 64 * s, 150 * s)
    _win(L, x0 + L.L(28 * s), y0 + L.L(40 * s), 62 * s, 78 * s, lit=True)
    _win(L, x0 + w - L.L(28 * s) - L.L(62 * s), y0 + L.L(40 * s), 62 * s, 78 * s, lit=False)
    _stairs(L, cx, by, 120 * s, 4, 26 * s, from_y=wall_top)


def rumah_panggung_bambu(L, cu, cv, s=1.0):
    """Dinding anyaman bambu, tiang bambu, atap pelana ijuk."""
    cx, by = _base(L, cu, cv)
    w, wall_h = L.L(300 * s), L.L(190 * s)
    _shadow(L, cu, cv, 300, s)
    wall_top = _stilts(L, cx, by, w, 100 * s, color=BAMBOO_D)
    x0, y0 = _wall(L, cx, wall_top, w, wall_h, BAMBOO_L, plank="weave",
                   plank_color=BAMBOO_D)
    _roof_ijuk(L, x0, x0 + w, y0, 95 * s, layers=2)
    _door(L, cx, wall_top, 60 * s, 140 * s)
    _win(L, x0 + L.L(26 * s), y0 + L.L(42 * s), 56 * s, 70 * s, lit=True)
    _win(L, x0 + w - L.L(26 * s) - L.L(56 * s), y0 + L.L(42 * s), 56 * s, 70 * s, lit=False)
    # tangga bambu: 2 bilah miring + anak tangga
    d = ImageDraw.Draw(L.img)
    for dx in (-L.L(34 * s), L.L(34 * s)):
        d.line([cx + dx, by, cx + dx * 0.4, wall_top], fill=BAMBOO_D + (255,),
               width=max(3, int(L.L(6))))
    for k in range(1, 4):
        f = k / 4
        yy = by + (wall_top - by) * f
        d.line([cx - L.L(34 * s) * (1 - f * 0.6), yy,
                cx + L.L(34 * s) * (1 - f * 0.6), yy], fill=BAMBOO + (255,),
               width=max(2, int(L.L(5))))


def rumah_joglo(L, cu, cv, s=1.0):
    """Atap limasan tinggi bertingkat (Jawa): limas bawah lebar + limas
    atas kecil di bubungan, 4 saka guru di depan."""
    cx, by = _base(L, cu, cv)
    w, wall_h = L.L(360 * s), L.L(210 * s)
    _shadow(L, cu, cv, 360, s)
    x0, y0 = _wall(L, cx, by, w, wall_h, WOOD_MID, plank="v")
    # saka guru: 4 tiang kayu depan
    d = ImageDraw.Draw(L.img)
    for fx in (0.10, 0.32, 0.68, 0.90):
        px = x0 + w * fx
        d.rectangle([px - L.L(9 * s), y0, px + L.L(9 * s), by], fill=JATI + (255,))
    # limas bawah lebar
    _roof_limas(L, x0 - L.L(14 * s), x0 + w + L.L(14 * s), y0, 85 * s, ridge=120 * s)
    # limas atas kecil menjulang
    uw = L.L(170 * s)
    _roof_limas(L, cx - uw / 2, cx + uw / 2, y0 - L.L(85 * s), 90 * s,
                color=ROOF, ridge=46 * s)
    _door(L, cx, by, 70 * s, 160 * s)
    _win(L, x0 + L.L(34 * s), y0 + L.L(46 * s), 64 * s, 80 * s, lit=True)
    _win(L, x0 + w - L.L(34 * s) - L.L(64 * s), y0 + L.L(46 * s), 64 * s, 80 * s, lit=True)


def rumah_limasan(L, cu, cv, s=1.0):
    """Atap limas 4 sisi, dinding papan vertikal."""
    cx, by = _base(L, cu, cv)
    w, wall_h = L.L(330 * s), L.L(205 * s)
    _shadow(L, cu, cv, 330, s)
    x0, y0 = _wall(L, cx, by, w, wall_h, WOOD)
    _roof_limas(L, x0, x0 + w, y0, 105 * s, ridge=100 * s)
    _door(L, cx, by, 66 * s, 155 * s)
    _win(L, x0 + L.L(30 * s), y0 + L.L(44 * s), 62 * s, 78 * s, lit=True)
    _win(L, x0 + w - L.L(30 * s) - L.L(62 * s), y0 + L.L(44 * s), 62 * s, 78 * s, lit=False)


def rumah_gadang(L, cu, cv, s=1.0):
    """Atap gonjong Minangkabau (tanduk kerbau menjulang di kedua ujung),
    dinding papan + pita ukir, tiang pendek."""
    cx, by = _base(L, cu, cv)
    w, wall_h = L.L(380 * s), L.L(185 * s)
    _shadow(L, cu, cv, 380, s)
    wall_top = _stilts(L, cx, by, w, 55 * s)
    x0, y0 = _wall(L, cx, wall_top, w, wall_h, WOOD_L, plank="v")
    # pita ukir di bawah atap
    d = ImageDraw.Draw(L.img)
    d.rectangle([x0, y0, x0 + w, y0 + L.L(22 * s)], fill=CARVE + (255,))
    for k in range(12):
        px = x0 + L.L(16 * s) + k * L.L(30 * s)
        d.polygon([(px, y0 + L.L(4 * s)), (px + L.L(12 * s), y0 + L.L(4 * s)),
                   (px + L.L(6 * s), y0 + L.L(18 * s))], fill=WOOD_D + (255,))
    _roof_saddle(L, x0 - L.L(10 * s), x0 + w + L.L(10 * s), y0, 130 * s,
                 tip_lift=1.0, color=ROOF)
    _door(L, cx, wall_top, 64 * s, 140 * s)
    _win(L, x0 + L.L(30 * s), y0 + L.L(52 * s), 58 * s, 72 * s, lit=True)
    _win(L, x0 + w - L.L(30 * s) - L.L(58 * s), y0 + L.L(52 * s), 58 * s, 72 * s, lit=True)
    _win(L, x0 + w / 2 - L.L(29 * s), y0 + L.L(52 * s), 58 * s, 72 * s, lit=False)
    _stairs(L, cx, by, 110 * s, 2, 26 * s, from_y=wall_top)


def rumah_papan(L, cu, cv, s=1.0):
    """Dinding papan horizontal, atap genteng tanah liat."""
    cx, by = _base(L, cu, cv)
    w, wall_h = L.L(320 * s), L.L(200 * s)
    _shadow(L, cu, cv, 320, s)
    x0, y0 = _wall(L, cx, by, w, wall_h, WOOD, plank="h")
    _roof_genteng(L, x0, x0 + w, y0, 105 * s)
    _door(L, cx, by, 64 * s, 150 * s)
    _win(L, x0 + L.L(28 * s), y0 + L.L(42 * s), 62 * s, 78 * s, lit=True)
    _win(L, x0 + w - L.L(28 * s) - L.L(62 * s), y0 + L.L(42 * s), 62 * s, 78 * s, lit=False)




def rumah_atap_ijuk(L, cu, cv, s=1.0):
    """Atap ijuk TEBAL berlapis (4 lapis, menjuntai lebar), dinding kayu."""
    cx, by = _base(L, cu, cv)
    w, wall_h = L.L(340 * s), L.L(195 * s)
    _shadow(L, cu, cv, 340, s)
    x0, y0 = _wall(L, cx, by, w, wall_h, WOOD_D, plank="v", plank_color=WOOD)
    _roof_ijuk(L, x0 - L.L(16 * s), x0 + w + L.L(16 * s), y0, 140 * s, layers=4)
    _door(L, cx, by, 64 * s, 148 * s)
    _win(L, x0 + L.L(30 * s), y0 + L.L(44 * s), 60 * s, 76 * s, lit=True)
    _win(L, x0 + w - L.L(30 * s) - L.L(60 * s), y0 + L.L(44 * s), 60 * s, 76 * s, lit=True)




def rumah_kampung_pelana(L, cu, cv, s=1.0):
    """Rumah kampung sederhana, atap pelana seng, dinding papan polos."""
    cx, by = _base(L, cu, cv)
    w, wall_h = L.L(290 * s), L.L(185 * s)
    _shadow(L, cu, cv, 290, s)
    x0, y0 = _wall(L, cx, by, w, wall_h, WOOD_L, plank="v", plank_color=WOOD_D)
    _roof_seng(L, x0, x0 + w, y0, 95 * s)
    _door(L, cx, by, 60 * s, 140 * s)
    _win(L, x0 + L.L(24 * s), y0 + L.L(40 * s), 56 * s, 70 * s, lit=True)
    _win(L, x0 + w - L.L(24 * s) - L.L(56 * s), y0 + L.L(40 * s), 56 * s, 70 * s, lit=False)










def gubuk(L, cu, cv, s=1.0):
    """Pondok kecil: atap jerami tebal, dinding bambu, pintu mungil,
    satu jendela menyala."""
    cx, by = _base(L, cu, cv)
    w, wall_h = L.L(210 * s), L.L(140 * s)
    _shadow(L, cu, cv, 210, s)
    x0, y0 = _wall(L, cx, by, w, wall_h, BAMBOO_L, plank="weave", plank_color=BAMBOO_D)
    _roof_ijuk(L, x0 - L.L(10 * s), x0 + w + L.L(10 * s), y0, 85 * s, layers=2)
    _door(L, cx, by, 52 * s, 105 * s)
    _win(L, x0 + w - L.L(20 * s) - L.L(48 * s), y0 + L.L(30 * s), 48 * s, 56 * s, lit=True)




def rumah_betang(L, cu, cv, s=1.0):
    """Rumah panjang Dayak: 5 jendela berderet, atap pelana panjang,
    tiang rendah, pintu di tengah."""
    cx, by = _base(L, cu, cv)
    w, wall_h = L.L(520 * s), L.L(200 * s)
    _shadow(L, cu, cv, 520, s)
    wall_top = _stilts(L, cx, by, w, 50 * s, n=6)
    x0, y0 = _wall(L, cx, wall_top, w, wall_h, WOOD_L, plank="h", plank_color=WOOD_D)
    _roof_gable(L, x0, x0 + w, y0, 100 * s)
    _door(L, cx, wall_top, 64 * s, 150 * s)
    for k, fx in enumerate((0.06, 0.22, 0.62, 0.78, 0.90)):
        wx = x0 + w * fx
        _win(L, wx, y0 + L.L(44 * s), 52 * s, 70 * s, lit=(k % 2 == 0))
    _stairs(L, cx, by, 110 * s, 2, 24 * s, from_y=wall_top)


# ------------------------------------------------------------------ registry
RUMAH_JADUL = {
    "rumah_panggung_kayu": rumah_panggung_kayu,
    "rumah_panggung_bambu": rumah_panggung_bambu,
    "rumah_joglo": rumah_joglo,
    "rumah_limasan": rumah_limasan,
    "rumah_gadang": rumah_gadang,
    "rumah_papan": rumah_papan,
    "rumah_atap_ijuk": rumah_atap_ijuk,
    "rumah_kampung_pelana": rumah_kampung_pelana,
    "gubuk": gubuk,
    "rumah_betang": rumah_betang,
}


# ------------------------------------------------------------------ test harness
if __name__ == "__main__":
    import sys
    from pathlib import Path

    HERE = Path(__file__).resolve().parent
    sys.path.insert(0, str(HERE))
    from latar_horor import Latar  # noqa: E402

    OUT = HERE / "frames-jadul"
    OUT.mkdir(parents=True, exist_ok=True)

    # skala frame individual: betang & lumbung lebih lebar dari kanvas 540
    FRAME_S = {"rumah_betang": 0.62, "rumah_lumbung": 0.78}

    def _scene(W, H, trees=True, moon=True):
        L = Latar(W, H)
        L.sky()
        L.stars()
        if moon:
            L.moon()
        if trees:
            L.distant_trees()
        L.ground()
        return L

    # --- 25 frame individual portrait 540x960, rumah di tengah, alas v=0.80
    for name, fn in RUMAH_JADUL.items():
        L = _scene(540, 960)
        fn(L, 0.5, 0.80, s=FRAME_S.get(name, 1.0))
        L.img.convert("RGB").save(OUT / f"{name}.png")

    # --- katalog portrait 1080x1920: grid 5x5 + label nama.
    # Tanpa bulan/pohon jauh: baris rumah menempel horizon, bulan dan
    # segitiga siluet menabrak atap (cacat ronde 2 v1). Betang diskala
    # 0.36 supaya tidak terpotong tepi sel.
    L = _scene(1080, 1920, trees=False, moon=False)
    d = ImageDraw.Draw(L.img)
    cell_w, cell_h = 1080 // 5, 1920 // 5
    for i, (name, fn) in enumerate(RUMAH_JADUL.items()):
        r, c = divmod(i, 5)
        cx = (c + 0.5) * cell_w / 1080
        base_v = ((r + 1) * cell_h - 34) / 1920
        fn(L, cx, base_v, s=0.36 if name == "rumah_betang" else 0.42)
        label = name.replace("rumah_", "").replace("_", " ")
        d.text(((c + 0.5) * cell_w - 60, (r + 1) * cell_h - 30),
               label, fill=(210, 210, 225, 255))
    L.img.convert("RGB").save(OUT / "katalog-portrait.png")

    # --- katalog landscape 1920x1080: rumah berderet di jalan malam
    L = _scene(1920, 1080)
    L.road()
    names = list(RUMAH_JADUL.items())
    back, front = names[:13], names[13:]
    for i, (name, fn) in enumerate(back):
        fn(L, 0.05 + 0.075 * i, 0.72, s=0.30)
    for i, (name, fn) in enumerate(front):
        fn(L, 0.06 + 0.08 * i, 0.92, s=0.44)
    L.img.convert("RGB").save(OUT / "katalog-landscape.png")
    print(f"rendered {len(RUMAH_JADUL)} individual + 2 katalog -> {OUT}")

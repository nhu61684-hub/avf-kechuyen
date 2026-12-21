#!/usr/bin/env python3
"""Chuyện Chưa Kể – máy dựng NOIR (viết lại 05/12/2026, repo avf-kechuyen).

Giữ đúng diện mạo mẫu CCK 01/12: nền xám xanh lạnh, MỘT nguồn sáng, viền tối 4 góc,
nhân vật rối nước chibi luôn có hành động, thẻ tiêu đề khung đầu, tiêu đề lớn giữ cảnh đầu
rồi thu thành nhãn "HỒ SƠ VỤ ÁN • Pn", nhãn cảnh kiểu máy đánh chữ, thẻ chữ đỏ/đen vùng trên,
phụ đề trắng ngà từ đang đọc vàng, bảng ghim manh mối, màn cuối CÒN TIẾP / HẾT.

Spec (JSON):
  series, part, total, hook ('|' xuống dòng), cover_sub, end_text, cliff, tempo (0.9),
  sents[], voice_urls[] (mỗi câu 1 file), pauses[] (giây nghỉ sau câu), keys[],
  beats[] (mỗi câu 1 beat): {bg, cast:[{who,x,act,from,to_x,face,tag}], extras:[...],
     cards:[{t, red}], label, cam ('wide'|'mid:x'|'two'|'close:x,y'), type ('stage'|'insert'|'board'),
     prop, ev, tag1, tag2, stamp, stamp_s, board:{cards:[...], pos:[[x,y]...], links:[[i,j]...], at:[...]},
     mood, shake, cont, light}
  music: {mood: url} (tuỳ chọn)
Dùng:  SPEC_JSON=<đường dẫn|chuỗi> python3 cck/editor/noir.py → out/out.mp4, out/qc.jpg
Soát khung không cần giọng: DRY=1 FRAMES_AT="0.1,3,9.5" … → out/at_*.png
"""
import json, math, os, re, subprocess, sys, urllib.request, wave, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, 'fonts')
OUT = os.environ.get('OUT_DIR', 'out')
WORK = os.environ.get('WORK_DIR', 'work')
SS = 2  # siêu lấy mẫu khi vẽ nền/nhân vật

CREAM = (238, 232, 218)
YEL = (255, 206, 64)
YEL_D = (120, 86, 10)
RED = (196, 38, 38)
INK = (16, 18, 22)
TAG = (214, 130, 46)
GROUND = 1240

_fc = {}


def F(size, w='Bold'):
    k = (size, w)
    if k not in _fc:
        if w == 'Mono':
            f = ImageFont.truetype(os.path.join(FD, 'JetBrainsMono.ttf'), size)
            try:
                f.set_variation_by_name('Bold')
            except Exception:
                pass
        else:
            f = ImageFont.truetype(os.path.join(FD, f'BeVietnamPro-{w}.ttf'), size)
        _fc[k] = f
    return _fc[k]


def ease(k):
    k = max(0.0, min(1.0, k))
    return k * k * (3 - 2 * k)


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c[:3])


# ================================================================ vẽ siêu mẫu
class SD:
    """Vẽ theo toạ độ 1x lên ảnh SSx."""

    def __init__(self, w, h, bg=(0, 0, 0, 0), mode='RGBA', s=SS):
        self.s = s
        self.im = Image.new(mode, (int(w * s), int(h * s)), bg)
        self.d = ImageDraw.Draw(self.im)
        self.w, self.h = w, h

    def _p(self, pts):
        return [(x * self.s, y * self.s) for x, y in pts]

    def rect(self, b, fill, r=0, outline=None, width=0):
        bb = [b[0] * self.s, b[1] * self.s, b[2] * self.s, b[3] * self.s]
        if r:
            self.d.rounded_rectangle(bb, radius=r * self.s, fill=fill, outline=outline, width=int(width * self.s))
        else:
            self.d.rectangle(bb, fill=fill, outline=outline, width=int(width * self.s))

    def ell(self, b, fill, outline=None, width=0):
        self.d.ellipse([v * self.s for v in b], fill=fill, outline=outline, width=int(width * self.s))

    def circ(self, x, y, r, fill, outline=None, width=0):
        self.ell([x - r, y - r, x + r, y + r], fill, outline, width)

    def poly(self, pts, fill, outline=None):
        self.d.polygon(self._p(pts), fill=fill, outline=outline)

    def line(self, pts, fill, width=2):
        self.d.line(self._p(pts), fill=fill, width=max(1, int(width * self.s)), joint='curve')

    def cap(self, a, b, w, fill):
        self.line([a, b], fill, w)
        self.circ(a[0], a[1], w / 2, fill)
        self.circ(b[0], b[1], w / 2, fill)

    def arc(self, b, a0, a1, fill, width=2):
        self.d.arc([v * self.s for v in b], a0, a1, fill=fill, width=max(1, int(width * self.s)))

    def text(self, xy, s, size, fill, w='Bold', anchor='la'):
        self.d.text((xy[0] * self.s, xy[1] * self.s), s, font=F(int(size * self.s), w), fill=fill, anchor=anchor)

    def done(self):
        return self.im.resize((int(self.w), int(self.h)), Image.LANCZOS)


# ================================================================ ánh sáng
_yy, _xx = None, None


def grids():
    global _yy, _xx
    if _yy is None:
        _yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
    return _yy, _xx


def light_cone(img, lx, ly, spread=0.42, power=0.9, amb=0.5, warm=(255, 214, 150), floor=GROUND, kind='cone'):
    """Một nguồn sáng: chùm từ (lx,ly) toả xuống; còn lại tối lạnh."""
    a = np.asarray(img).astype(np.float32)
    yy, xx = grids()
    if kind == 'window':  # cửa sổ: dải sáng xiên
        d = (xx - lx) - (yy - ly) * spread
        beam = np.exp(-((d / 230.0) ** 2)) * np.clip((yy - ly) / 400 + 0.6, 0, 1) * np.exp(-((yy - floor) / 900.0) ** 2 * 0.3)
        glow = np.exp(-(((xx - lx) / 160) ** 2 + ((yy - ly) / 160) ** 2))
    else:
        dy = np.clip(yy - ly, 0, None)
        half = 30 + dy * spread
        beam = np.exp(-((xx - lx) / half) ** 2 * 1.7) * (yy > ly) * np.clip(1.05 - dy / (floor - ly + 520), 0, 1)
        glow = np.exp(-(((xx - lx) / 90) ** 2 + ((yy - ly) / 90) ** 2))
    pool = np.exp(-(((xx - lx) / 360) ** 2 + ((yy - floor) / 70) ** 2))
    L = np.clip(amb + power * (beam * 0.75 + pool * 0.35) + glow * 0.9, 0, 1.6)
    cool = np.array([0.80, 0.90, 1.05], np.float32)
    w = np.array(warm, np.float32) / 255.0
    tint = cool[None, None, :] * (1 - np.clip(beam + glow, 0, 1)[..., None]) + w[None, None, :] * np.clip(beam + glow, 0, 1)[..., None]
    out = a * L[..., None] * tint
    out += (glow[..., None] * np.array(warm, np.float32) * 0.35)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGB')


def vignette_layer():
    yy, xx = grids()
    v = ((xx - 540) / 640) ** 2 + ((yy - 820) / 1050) ** 2
    a = np.clip((v - 0.35) * 190, 0, 235)
    bot = np.clip((yy - 1180) / 520, 0, 1) ** 1.2 * 235
    a = np.maximum(a, bot)
    top = np.clip((260 - yy) / 260, 0, 1) * 120
    a = np.maximum(a, top)
    lay = np.zeros((H, W, 4), np.uint8)
    lay[..., 0] = 6; lay[..., 1] = 8; lay[..., 2] = 12
    lay[..., 3] = a.astype(np.uint8)
    return Image.fromarray(lay, 'RGBA')


# ================================================================ bối cảnh
WALL = (78, 92, 104)
WALL_D = (58, 70, 82)
FLOORC = (66, 74, 82)
WOOD = (96, 72, 56)
WOOD_D = (70, 52, 42)
PAPER = (222, 216, 200)
NIGHT = (22, 34, 56)


def floor_tiles(s, y0, col=FLOORC, step=90):
    s.rect([0, y0, W, H], col)
    for i in range(0, 14):
        y = y0 + i * i * 9 + i * 12
        if y > H:
            break
        s.line([(0, y), (W, y)], shade(col, 0.85), 2)
    for k in range(-8, 9):
        s.line([(540 + k * 70, y0), (540 + k * 240, H)], shade(col, 0.86), 2)


def win_grid(s, b, lit=False, night=True):
    col = (240, 214, 150) if lit else ((40, 56, 84) if night else (170, 196, 214))
    s.rect(b, (40, 44, 50))
    s.rect([b[0] + 6, b[1] + 6, b[2] - 6, b[3] - 6], col)
    mx = (b[0] + b[2]) / 2
    s.line([(mx, b[1]), (mx, b[3])], (40, 44, 50), 6)
    my = (b[1] + b[3]) / 2
    s.line([(b[0], my), (b[2], my)], (40, 44, 50), 6)


def clock(s, x, y, r=42, hh=0.0, mm=0.25):
    s.circ(x, y, r + 5, (40, 42, 46))
    s.circ(x, y, r, (226, 222, 210))
    for k in range(12):
        a = k * math.pi / 6
        s.line([(x + math.sin(a) * r * 0.8, y - math.cos(a) * r * 0.8), (x + math.sin(a) * r * 0.92, y - math.cos(a) * r * 0.92)], (60, 60, 60), 3)
    a1 = hh * 2 * math.pi
    a2 = mm * 2 * math.pi
    s.line([(x, y), (x + math.sin(a1) * r * 0.5, y - math.cos(a1) * r * 0.5)], (30, 30, 30), 5)
    s.line([(x, y), (x + math.sin(a2) * r * 0.78, y - math.cos(a2) * r * 0.78)], (30, 30, 30), 3)


def hang_lamp(s, x, y_end):
    s.line([(x, 0), (x, y_end)], (40, 40, 44), 3)
    s.poly([(x - 46, y_end + 34), (x + 46, y_end + 34), (x + 18, y_end), (x - 18, y_end)], (44, 46, 50))
    s.ell([x - 16, y_end + 24, x + 16, y_end + 44], (255, 236, 190))


def file_stack(s, x, y, n=4, w=180):
    for i in range(n):
        c = [(196, 170, 120), (180, 160, 118), (206, 186, 140), (170, 150, 110)][i % 4]
        s.rect([x + (i % 2) * 6, y - (i + 1) * 22, x + w + (i % 2) * 6, y - i * 22 - 2], c, r=2)
        s.line([(x + 14, y - i * 22 - 12), (x + w - 20, y - i * 22 - 12)], shade(c, 0.8), 2)


def desk(s, x0, x1, y, h=170, col=WOOD):
    s.rect([x0, y, x1, y + 22], shade(col, 1.15))
    s.rect([x0 + 10, y + 22, x1 - 10, y + h], col)
    s.rect([x0 + 30, y + 40, (x0 + x1) / 2 - 10, y + h - 20], shade(col, 0.9))
    s.circ((x0 + x1) / 4 + x0 / 2 + 20, y + 90, 6, (200, 180, 120))


def table(s, x0, x1, y, col=(84, 88, 92)):
    s.rect([x0, y, x1, y + 18], shade(col, 1.2))
    s.rect([x0 + 20, y + 18, x0 + 34, y + 190], col)
    s.rect([x1 - 34, y + 18, x1 - 20, y + 190], col)


def plant(s, x, y):
    s.rect([x - 26, y - 60, x + 26, y], (90, 70, 56), r=6)
    for k in range(7):
        a = -1.2 + k * 0.4
        s.ell([x + math.sin(a) * 50 - 22, y - 120 - math.cos(a) * 40, x + math.sin(a) * 50 + 22, y - 70 - math.cos(a) * 30], (58, 92, 70))


def bg_pho_dem(s, wet=True):
    s.rect([0, 0, W, H], NIGHT)
    rnd = random.Random(3)
    # dãy nhà phố xa
    x = -40
    while x < W:
        w = rnd.randint(150, 230)
        h = rnd.randint(520, 860)
        c = mix((30, 40, 58), (44, 54, 70), rnd.random())
        s.rect([x, 1080 - h, x + w, 1090], c)
        for yy in range(1080 - h + 50, 1040, 110):
            for xx in range(x + 24, x + w - 40, 64):
                s.rect([xx, yy, xx + 34, yy + 50], (236, 206, 140) if rnd.random() < 0.22 else (26, 34, 48))
        s.rect([x - 6, 1080 - h - 14, x + w + 6, 1080 - h], shade(c, 0.8))
        x += w + rnd.randint(4, 16)
    # dây điện
    for k in range(3):
        s.line([(0, 300 + k * 26), (W, 360 + k * 30)], (18, 22, 30), 3)
    # vỉa hè + đường
    s.rect([0, 1090, W, 1160], (62, 68, 76))
    s.rect([0, 1160, W, H], (40, 46, 56))
    for k in range(6):
        s.rect([90 + k * 200, 1430, 190 + k * 200, 1444], (120, 120, 110))
    if wet:
        for k in range(40):
            xx = rnd.randint(0, W); yy = rnd.randint(1190, 1700)
            s.line([(xx, yy), (xx + rnd.randint(30, 90), yy)], (70, 82, 96), 3)
    # cột đèn
    s.rect([828, 520, 846, 1120], (40, 44, 50))
    s.line([(838, 530), (760, 500)], (40, 44, 50), 10)
    s.ell([726, 494, 790, 516], (255, 238, 196))
    s.rect([0, 1060, 260, 1095], (60, 64, 70))


def bg_nha_ngoai(s):
    """Mặt tiền ngôi nhà ống: cổng sắt thấp, cửa chính khoá, lối cửa hông."""
    s.rect([0, 0, W, H], NIGHT)
    s.rect([-20, 200, 140, 1120], (34, 42, 56))
    s.rect([940, 260, 1100, 1120], (34, 42, 56))
    s.rect([140, 140, 940, 1120], (92, 100, 104))
    s.rect([120, 120, 960, 150], (70, 76, 80))
    for yy in (230, 520):
        win_grid(s, [230, yy, 470, yy + 210], lit=False)
        win_grid(s, [610, yy, 850, yy + 210], lit=(yy == 520))
        s.rect([200, yy + 214, 500, yy + 232], (70, 76, 80))
    # tầng 1: cửa chính + cửa hông
    s.rect([220, 800, 640, 1120], (70, 56, 46))
    for k in range(4):
        s.rect([236 + k * 100, 816, 320 + k * 100, 1110], (86, 68, 54))
    s.rect([700, 830, 860, 1120], (60, 66, 70))
    s.rect([712, 842, 848, 1112], (44, 50, 56))
    s.circ(830, 980, 7, (150, 150, 140))
    s.text((780, 790), 'CỬA HÔNG', 22, (210, 200, 170), 'Bold', 'mm')
    # cổng thấp + tường rào
    s.rect([0, 1040, W, 1150], (96, 98, 96))
    for k in range(0, W, 36):
        s.rect([k + 4, 960, k + 14, 1046], (46, 48, 52))
    s.rect([0, 952, W, 966], (46, 48, 52))
    s.rect([0, 1150, W, H], (44, 50, 58))
    s.text((540, 180), 'SỐ 6', 30, (230, 220, 190), 'Bold', 'mm')


def bg_phong_ngu(s):
    s.rect([0, 0, W, H], (52, 60, 74))
    s.rect([0, 1080, W, H], (60, 56, 56))
    for k in range(8):
        s.line([(0, 1080 + k * k * 12 + 30), (W, 1080 + k * k * 12 + 30)], (52, 48, 50), 2)
    win_grid(s, [640, 330, 920, 700], lit=False)
    s.rect([620, 310, 940, 330], (44, 48, 56))
    for k in range(6):  # rèm
        s.rect([606 + k * 12, 316, 616 + k * 12, 760], (70, 60, 78))
    # giường trống, chăn gấp
    s.rect([120, 900, 620, 1120], (70, 64, 70))
    s.rect([110, 760, 140, 1140], WOOD_D)
    s.rect([130, 880, 620, 960], (150, 140, 150), r=12)
    s.rect([150, 860, 300, 912], (196, 190, 196), r=16)
    # tủ đầu giường + điện thoại đang sạc
    s.rect([650, 950, 820, 1140], WOOD)
    s.rect([660, 970, 810, 1040], WOOD_D)
    s.rect([712, 924, 760, 950], (30, 34, 40), r=4)
    s.rect([718, 928, 754, 946], (120, 200, 255), r=2)
    s.line([(760, 940), (800, 960), (812, 1000)], (230, 230, 230), 3)
    # tranh + đồng hồ
    s.rect([200, 360, 460, 560], (40, 46, 56))
    s.rect([214, 374, 446, 546], (84, 98, 110))
    clock(s, 330, 640, 40, hh=0.0, mm=0.04)


def bg_phong_khach(s):
    s.rect([0, 0, W, H], (60, 70, 82))
    s.rect([0, 1060, W, H], (70, 66, 62))
    floor_tiles(s, 1060, (72, 70, 66))
    # cửa hông (cửa gỗ, không then)
    s.rect([780, 560, 1000, 1070], (72, 56, 46))
    s.rect([796, 576, 984, 1062], (90, 70, 56))
    s.circ(808, 820, 8, (170, 160, 120))
    # sofa
    s.rect([80, 880, 560, 1060], (90, 70, 74), r=20)
    s.rect([80, 820, 560, 900], (104, 82, 86), r=20)
    # màn hình phát sáng (máy chơi điện tử)
    s.rect([160, 520, 520, 740], (24, 28, 34), r=8)
    s.rect([176, 536, 504, 724], (90, 140, 200), r=4)
    s.rect([300, 740, 380, 770], (24, 28, 34))
    s.rect([120, 770, 560, 800], WOOD_D)
    s.text((890, 540), 'CỬA HÔNG', 22, (220, 210, 180), 'Bold', 'mm')


def bg_office(s):
    s.rect([0, 0, W, H], WALL)
    s.rect([0, 1060, W, H], FLOORC)
    floor_tiles(s, 1060)
    # bảng bản đồ
    s.rect([90, 290, 470, 640], (40, 44, 48))
    s.rect([104, 304, 456, 626], (196, 190, 168))
    for k in range(6):
        s.line([(120, 330 + k * 50), (440, 340 + k * 48)], (150, 160, 150), 3)
    s.line([(160, 600), (420, 320)], (170, 150, 120), 5)
    for (px, py) in ((180, 420), (330, 380), (390, 540)):
        s.circ(px, py, 9, RED)
    s.text((280, 616), 'TP HƯNG YÊN', 20, (60, 60, 60), 'Bold', 'mm')
    # tủ hồ sơ
    s.rect([770, 380, 1000, 1060], (74, 82, 90))
    for k in range(4):
        s.rect([786, 400 + k * 160, 984, 540 + k * 160], (86, 94, 102))
        s.rect([860, 460 + k * 160, 910, 474 + k * 160], (150, 150, 150))
    clock(s, 600, 330, 44, 0.12, 0.6)
    desk(s, 240, 840, 1000)
    file_stack(s, 300, 1000, 5, 200)
    s.rect([640, 940, 720, 1000], (50, 54, 60))  # đèn bàn đế
    s.line([(680, 940), (650, 870)], (50, 54, 60), 8)
    s.poly([(600, 880), (660, 850), (700, 884)], (50, 54, 60))
    hang_lamp(s, 540, 170)


def bg_hoi_cung(s):
    s.rect([0, 0, W, H], (70, 78, 86))
    s.rect([0, 1040, W, H], (60, 64, 70))
    floor_tiles(s, 1040, (60, 64, 70))
    s.rect([820, 300, 1040, 560], (30, 34, 40))   # kính một chiều
    s.rect([836, 316, 1024, 544], (44, 54, 66))
    clock(s, 200, 330, 46, 0.25, 0.75)
    table(s, 230, 850, 960)
    s.rect([300, 930, 470, 960], PAPER)
    s.rect([500, 936, 620, 960], (200, 180, 130))
    hang_lamp(s, 540, 260)


def bg_lab(s):
    s.rect([0, 0, W, H], (76, 90, 98))
    s.rect([0, 1060, W, H], (70, 78, 84))
    floor_tiles(s, 1060, (70, 78, 84))
    for k in range(3):  # tủ kính
        s.rect([70 + k * 150, 300, 200 + k * 150, 700], (60, 72, 80))
        for j in range(3):
            s.rect([80 + k * 150, 320 + j * 124, 190 + k * 150, 420 + j * 124], (110, 140, 150))
            for t in range(4):
                s.rect([92 + k * 150 + t * 24, 360 + j * 124, 104 + k * 150 + t * 24, 414 + j * 124], (180, 200, 120) if (t + j) % 2 else (200, 150, 150), r=4)
    s.rect([560, 320, 960, 600], (30, 36, 42), r=8)
    s.rect([576, 336, 944, 584], (40, 80, 90))
    for k in range(14):  # chuỗi xoắn trên màn hình
        y = 360 + k * 16
        s.circ(760 + math.sin(k * 0.8) * 120, y, 5, (120, 230, 220))
        s.circ(760 - math.sin(k * 0.8) * 120, y, 5, (240, 200, 120))
    s.text((760, 568), 'GIÁM ĐỊNH ADN', 22, (200, 240, 230), 'Bold', 'mm')
    s.rect([100, 960, 1000, 990], (200, 204, 206))
    s.rect([120, 990, 980, 1060], (150, 156, 160))
    s.rect([300, 860, 360, 960], (60, 64, 70))  # kính hiển vi
    s.rect([280, 940, 400, 960], (60, 64, 70))
    s.line([(330, 870), (370, 820)], (60, 64, 70), 14)
    for k in range(5):
        s.rect([620 + k * 40, 900, 640 + k * 40, 960], (200, 220, 230), r=6)
    hang_lamp(s, 540, 150)


def bg_benh_vien(s):
    s.rect([0, 0, W, H], (88, 104, 108))
    s.rect([0, 1040, W, H], (96, 104, 104))
    floor_tiles(s, 1040, (96, 104, 104))
    s.rect([0, 820, W, 840], (70, 120, 120))
    for k, x in enumerate((60, 420, 780)):
        s.rect([x, 520, x + 240, 1040], (150, 164, 164))
        s.rect([x + 14, 534, x + 226, 1040], (196, 206, 204))
        s.rect([x + 70, 590, x + 170, 660], (120, 150, 160))
        s.text((x + 120, 498), ['PHÒNG 01', 'PHÒNG 02', 'PHÒNG 03'][k], 22, (40, 60, 60), 'Bold', 'mm')
    s.rect([330, 300, 750, 380], (40, 110, 100), r=8)
    s.text((540, 340), 'KHOA SẢN', 40, (240, 250, 240), 'ExtraBold', 'mm')
    s.rect([380, 980, 700, 1010], (70, 90, 100))  # ghế chờ
    for k in range(4):
        s.rect([390 + k * 78, 930, 452 + k * 78, 982], (60, 110, 140), r=6)


def bg_phong_tro(s):
    s.rect([0, 0, W, H], (84, 86, 80))
    s.rect([0, 1060, W, H], (90, 84, 76))
    floor_tiles(s, 1060, (90, 84, 76))
    s.rect([90, 860, 520, 1060], (70, 80, 110))  # đệm
    s.rect([100, 820, 260, 880], (180, 180, 190), r=14)
    win_grid(s, [640, 360, 900, 620], lit=False)
    s.rect([620, 880, 1000, 1060], WOOD)
    s.rect([700, 846, 760, 880], (30, 34, 40), r=4)
    for k in range(5):
        s.rect([120 + k * 70, 380, 170 + k * 70, 600], [(160, 80, 60), (80, 100, 140), (140, 140, 100), (90, 90, 90), (150, 120, 160)][k], r=6)
    s.line([(100, 380), (480, 380)], (60, 60, 60), 5)


def bg_court(s):
    s.rect([0, 0, W, H], (92, 86, 82))
    s.rect([0, 1080, W, H], (84, 80, 78))
    floor_tiles(s, 1080, (84, 80, 78))
    s.rect([0, 520, W, 690], (130, 40, 36))
    s.rect([250, 210, 830, 300], (140, 36, 32))
    s.text((540, 255), 'PHIÊN TÒA HÌNH SỰ', 42, (236, 200, 120), 'ExtraBold', 'mm')
    for k, x in enumerate((230, 470, 710)):  # ghế cao
        s.rect([x, 330, x + 140, 520], (52, 40, 36), r=18)
    s.rect([120, 640, 960, 700], (110, 76, 56))
    s.rect([140, 700, 940, 900], (96, 66, 50))
    # vành móng ngựa
    s.rect([340, 1080, 740, 1100], (90, 64, 50))
    for k in range(9):
        s.rect([350 + k * 46, 980, 362 + k * 46, 1086], (90, 64, 50))
    s.rect([340, 970, 740, 990], (100, 72, 56))


def bg_trai_giam(s):
    s.rect([0, 0, W, H], (64, 70, 76))
    s.rect([0, 1060, W, H], (56, 60, 64))
    floor_tiles(s, 1060, (56, 60, 64))
    for k in range(0, W, 70):
        s.rect([k + 20, 260, k + 36, 1060], (40, 42, 46))
    s.rect([0, 250, W, 270], (40, 42, 46))
    s.rect([0, 640, W, 656], (40, 42, 46))
    win_grid(s, [420, 120, 660, 230])


def bg_hem(s):
    s.rect([0, 0, W, H], NIGHT)
    s.rect([0, 120, 360, 1140], (52, 58, 66))
    s.rect([720, 80, W, 1140], (48, 54, 62))
    for y in range(240, 1040, 180):
        s.rect([80, y, 200, y + 110], (30, 36, 44))
        s.rect([820, y + 40, 960, y + 150], (236, 206, 140) if y == 600 else (30, 36, 44))
    s.rect([360, 1080, 720, H], (44, 48, 56))
    s.rect([0, 1140, W, H], (40, 44, 52))
    s.line([(360, 400), (720, 380)], (20, 24, 30), 3)
    s.rect([380, 860, 470, 1100], (70, 74, 80))  # bức tường thấp
    s.rect([520, 300, 532, 1100], (40, 44, 50))
    s.ell([480, 290, 570, 312], (255, 238, 196))


def bg_board(s):
    s.rect([0, 0, W, H], (58, 62, 70))
    s.rect([0, 1200, W, H], (52, 54, 60))
    s.rect([70, 330, 1010, 1180], (36, 30, 26))
    s.rect([88, 348, 992, 1162], (196, 176, 140))
    rnd = random.Random(7)
    for k in range(220):
        x = rnd.randint(92, 988); y = rnd.randint(352, 1158)
        s.circ(x, y, 2, (176, 156, 122))
    hang_lamp(s, 540, 150)


def fg_court(s):
    s.rect([120, 640, 960, 700], (110, 76, 56, 255))
    s.rect([140, 700, 940, 900], (96, 66, 50, 255))
    s.rect([160, 720, 920, 740], (120, 84, 60, 255))


def fg_office(s):
    desk(s, 240, 840, 1000)
    file_stack(s, 300, 1000, 5, 200)


def bg_den(s):
    s.rect([0, 0, W, H], (14, 16, 20))


SCENES = {
    'pho_dem': (bg_pho_dem, dict(lx=775, ly=510, spread=0.38, power=1.0, amb=0.55, floor=1250)),
    'nha_ngoai': (bg_nha_ngoai, dict(lx=780, ly=640, spread=0.5, power=0.8, amb=0.6, floor=1150, kind='window')),
    'phong_ngu': (bg_phong_ngu, dict(lx=780, ly=330, spread=0.55, power=0.8, amb=0.45, floor=1150, kind='window', warm=(170, 200, 255))),
    'phong_khach': (bg_phong_khach, dict(lx=340, ly=630, spread=0.6, power=0.7, amb=0.5, floor=1120, warm=(150, 190, 240))),
    'office': (bg_office, dict(lx=540, ly=215, spread=0.42, power=0.95, amb=0.56, floor=1200)),
    'hoi_cung': (bg_hoi_cung, dict(lx=540, ly=300, spread=0.36, power=1.05, amb=0.42, floor=1180)),
    'lab': (bg_lab, dict(lx=540, ly=195, spread=0.5, power=0.8, amb=0.62, floor=1200, warm=(230, 240, 255))),
    'benh_vien': (bg_benh_vien, dict(lx=540, ly=60, spread=0.5, power=0.7, amb=0.52, floor=1180, warm=(220, 240, 230))),
    'phong_tro': (bg_phong_tro, dict(lx=770, ly=480, spread=0.45, power=0.7, amb=0.5, floor=1150, kind='window', warm=(170, 200, 255))),
    'court': (bg_court, dict(lx=540, ly=40, spread=0.55, power=0.8, amb=0.6, floor=1200)),
    'trai_giam': (bg_trai_giam, dict(lx=540, ly=180, spread=0.4, power=0.8, amb=0.45, floor=1180, kind='window', warm=(200, 215, 240))),
    'hem': (bg_hem, dict(lx=525, ly=305, spread=0.33, power=1.0, amb=0.48, floor=1250)),
    'board': (bg_board, dict(lx=540, ly=195, spread=0.62, power=0.85, amb=0.5, floor=1200)),
    'den': (bg_den, dict(lx=540, ly=-200, spread=0.3, power=0.0, amb=1.0, floor=1200)),
}

FGS = {'court': (fg_court, 760)}
_bg_cache = {}
_fg_cache = {}


def scene_fg(name):
    if name not in FGS:
        return None, 0
    if name not in _fg_cache:
        fn, yl = FGS[name]
        s = SD(W, H, (0, 0, 0, 0), 'RGBA')
        fn(s)
        lay = s.done()
        lt = SCENES[name][1]
        rgb = light_cone(lay.convert('RGB'), **lt)
        rgb.putalpha(lay.getchannel('A'))
        _fg_cache[name] = (rgb, yl)
    return _fg_cache[name]


def scene_bg(name):
    if name not in _bg_cache:
        fn, lt = SCENES.get(name, SCENES['office'])
        s = SD(W, H, (0, 0, 0), 'RGB')
        fn(s)
        img = s.done()
        if name != 'den':
            img = light_cone(img, **lt)
        _bg_cache[name] = img
    return _bg_cache[name]


# ================================================================ vật chứng cận (insert)
def prop_draw(s, prop, u):
    cx, cy = 540, 800
    if prop == 'giay':
        for k, dx in enumerate((-120, 110)):
            x = cx + dx; y = cy + 120 + k * 14
            s.poly([(x - 150, y), (x - 140, y - 70), (x - 40, y - 96), (x + 20, y - 60), (x + 150, y - 40), (x + 160, y), (x - 150, y)], (40, 44, 52))
            s.rect([x - 156, y - 4, x + 166, y + 20], (210, 210, 205), r=8)
            for j in range(3):
                s.line([(x - 70 + j * 26, y - 84 + j * 6), (x - 30 + j * 26, y - 70 + j * 6)], (220, 220, 220), 4)
            s.line([(x - 20, y - 56), (x + 90, y - 40)], (220, 220, 220), 5)
        s.rect([cx - 30, cy - 160, cx + 30, cy - 90], (240, 200, 40), r=4)
        s.text((cx, cy - 125), '1', 40, INK, 'Black', 'mm')
    elif prop == 'dien_thoai':
        s.rect([cx - 130, cy - 240, cx + 130, cy + 240], (24, 26, 30), r=34)
        s.rect([cx - 112, cy - 210, cx + 112, cy + 210], (40, 90, 130), r=16)
        s.rect([cx - 40, cy - 100, cx + 40, cy - 40], (230, 240, 250), r=8)
        s.arc([cx - 28, cy - 150, cx + 28, cy - 70], 180, 360, (230, 240, 250), 10)
        s.rect([cx - 70, cy + 20, cx + 70, cy + 40], (80, 200, 120), r=6)
        s.line([(cx, cy + 240), (cx + 20, cy + 330), (cx + 160, cy + 380)], (230, 230, 230), 8)
    elif prop == 'tui_xach':
        s.arc([cx - 120, cy - 260, cx + 120, cy - 40], 180, 360, (70, 44, 36), 22)
        s.rect([cx - 210, cy - 140, cx + 210, cy + 170], (120, 70, 56), r=30)
        s.rect([cx - 210, cy - 140, cx + 210, cy - 70], (100, 58, 46), r=30)
        s.rect([cx - 30, cy - 90, cx + 30, cy - 56], (210, 180, 90), r=6)
    elif prop == 'ho_so':
        s.rect([cx - 260, cy - 320, cx + 260, cy + 300], (200, 170, 110), r=10)
        s.rect([cx - 260, cy - 350, cx - 60, cy - 310], (200, 170, 110), r=8)
        s.rect([cx - 200, cy - 240, cx + 200, cy - 170], (240, 232, 210))
        s.text((cx, cy - 205), 'HỒ SƠ VỤ ÁN', 40, INK, 'ExtraBold', 'mm')
        for k in range(6):
            s.line([(cx - 190, cy - 110 + k * 50), (cx + 190 - (k % 3) * 60, cy - 110 + k * 50)], (150, 120, 80), 5)
    elif prop == 'adn':
        for k in range(26):
            y = cy - 330 + k * 26
            a = k * 0.55 + u * 1.5
            x1 = cx + math.sin(a) * 150; x2 = cx - math.sin(a) * 150
            s.line([(x1, y), (x2, y)], (110, 130, 140), 4)
            s.circ(x1, y, 12, (110, 220, 210))
            s.circ(x2, y, 12, (240, 196, 110))
        s.rect([cx + 190, cy + 40, cx + 250, cy + 300], (220, 236, 240), r=20)
        s.rect([cx + 194, cy + 180, cx + 246, cy + 296], (200, 120, 120), r=18)
    elif prop == 'ban_do':
        s.rect([cx - 380, cy - 330, cx + 380, cy + 330], (214, 206, 180))
        for k in range(9):
            s.line([(cx - 380, cy - 300 + k * 80), (cx + 380, cy - 280 + k * 76)], (170, 176, 160), 4)
        for k in range(7):
            s.line([(cx - 330 + k * 110, cy - 330), (cx - 300 + k * 104, cy + 330)], (170, 176, 160), 4)
        s.line([(cx - 260, cy + 200), (cx + 220, cy - 180)], RED, 8)
        s.circ(cx - 260, cy + 200, 22, RED); s.circ(cx + 220, cy - 180, 22, (40, 40, 40))
        s.rect([cx - 120, cy - 30, cx + 120, cy + 34], (30, 30, 30), r=8)
        s.text((cx, cy + 2), 'VÀI KM', 40, (255, 220, 120), 'ExtraBold', 'mm')
    elif prop == 'cua':
        s.rect([cx - 260, cy - 420, cx + 260, cy + 360], (96, 74, 58))
        s.rect([cx - 230, cy - 390, cx + 230, cy + 330], (112, 86, 66))
        s.rect([cx + 120, cy - 60, cx + 220, cy + 10], (150, 150, 140), r=6)  # chỗ lẽ ra có then
        s.rect([cx + 150, cy - 40, cx + 190, cy - 10], (70, 60, 50))
        s.circ(cx + 160, cy + 80, 16, (170, 160, 120))
    elif prop == 'mu':
        s.d.chord([(cx - 200) * s.s, (cy - 160) * s.s, (cx + 160) * s.s, (cy + 200) * s.s], 180, 360, fill=(70, 74, 86))
        s.rect([cx - 200, cy + 10, cx + 160, cy + 30], (56, 60, 70))
        s.ell([cx + 60, cy + 4, cx + 340, cy + 70], (60, 64, 76))
        s.line([(cx - 20, cy - 160), (cx - 20, cy + 14)], (90, 94, 104), 5)
        s.circ(cx - 20, cy - 160, 12, (90, 94, 104))
    elif prop == 'dao_lab':  # gói niêm phong vật chứng (không vẽ hung khí)
        s.rect([cx - 220, cy - 320, cx + 220, cy + 300], (226, 230, 232), r=14)
        s.rect([cx - 220, cy - 320, cx + 220, cy - 240], (200, 60, 50), r=14)
        s.text((cx, cy - 280), 'NIÊM PHONG', 40, (250, 240, 230), 'ExtraBold', 'mm')
        s.rect([cx - 170, cy - 200, cx + 170, cy + 240], (200, 204, 206), r=10)
        s.text((cx, cy + 10), 'VẬT CHỨNG\nSỐ 03', 46, (60, 60, 60), 'ExtraBold', 'mm')
    elif prop == 'lich':
        s.rect([cx - 260, cy - 300, cx + 260, cy + 300], (236, 232, 222), r=10)
        s.rect([cx - 260, cy - 300, cx + 260, cy - 200], RED, r=10)
        s.text((cx, cy - 250), 'THÁNG 8 – 9 / 2018', 34, (250, 240, 230), 'ExtraBold', 'mm')
        n = min(17, int(u * 9) + 1)
        for k in range(21):
            x = cx - 220 + (k % 7) * 74; y = cy - 160 + (k // 7) * 120
            s.rect([x, y, x + 62, y + 100], (220, 214, 200), r=6)
            if k < n:
                s.line([(x + 6, y + 8), (x + 56, y + 92)], RED, 6)
                s.line([(x + 56, y + 8), (x + 6, y + 92)], RED, 6)
    elif prop == 'bua':
        s.rect([cx - 260, cy + 120, cx + 260, cy + 180], (100, 70, 50), r=10)
        a = -0.5 + 0.5 * ease(min(1, u / 0.6))
        hx, hy = cx + 60, cy + 40
        s.line([(hx, hy), (hx + math.cos(a + 2.4) * 300, hy + math.sin(a + 2.4) * 300)], (120, 84, 56), 26)
        s.rect([hx - 90, hy - 50, hx + 90, hy + 50], (110, 76, 52), r=14)
    elif prop == 'tien':
        for k in range(6):
            s.rect([cx - 220 + k * 12, cy - 120 + k * 22, cx + 200 + k * 12, cy + 80 + k * 22], (110, 160, 120), r=8)
            s.circ(cx + k * 12, cy - 20 + k * 22, 50, (90, 140, 100))
    else:  # mặc định: phong bì
        s.rect([cx - 260, cy - 170, cx + 260, cy + 170], (220, 206, 170), r=8)
        s.poly([(cx - 260, cy - 170), (cx, cy + 20), (cx + 260, cy - 170)], (204, 188, 150))


def draw_insert(beat, u):
    """Cận vật chứng: nền bàn/khay tối + vật + nhãn vật chứng + dấu."""
    s = SD(W, H, (0, 0, 0), 'RGB', s=1.5)
    s.rect([0, 0, W, H], (34, 40, 48))
    for k in range(0, H, 60):
        s.line([(0, k), (W, k + 40)], (38, 44, 52), 6)
    s.rect([90, 380, 990, 1220], (52, 58, 66), r=24)
    prop_draw(s, beat.get('prop', 'phong_bi'), u)
    img = s.done()
    img = light_cone(img, 540, 220, spread=0.55, power=0.9, amb=0.55, floor=1250)
    d = ImageDraw.Draw(img)
    ev = beat.get('ev')
    if ev:
        tw = d.textlength(ev, font=F(30, 'ExtraBold'))
        d.rounded_rectangle([110, 1130, 150 + tw, 1190], radius=6, fill=(240, 200, 40))
        d.text((130, 1160), ev, font=F(30, 'ExtraBold'), fill=INK, anchor='lm')
    for k, key in enumerate(('tag1', 'tag2')):
        t = beat.get(key)
        if t:
            y = 1060 - k * 70
            tw = d.textlength(t, font=F(28, 'Bold'))
            d.rounded_rectangle([960 - tw - 30, y, 975, y + 52], radius=4, fill=(236, 230, 214))
            d.text((960 - tw - 14, y + 26), t, font=F(28, 'Bold'), fill=INK, anchor='lm')
    return img


def stamp_layer(text, k):
    """Dấu đỏ đóng xuống (k: 0→1)."""
    sc = 1.6 - 0.6 * ease(min(1, k / 0.25))
    a = int(230 * min(1, k / 0.12))
    f = F(64, 'Black')
    tmp = ImageDraw.Draw(Image.new('RGB', (4, 4)))
    tw = int(tmp.textlength(text, font=f)) + 60
    lay = Image.new('RGBA', (tw, 120), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([4, 4, tw - 4, 116], radius=10, outline=(200, 36, 36, a), width=8)
    d.text((tw // 2, 60), text, font=f, fill=(200, 36, 36, a), anchor='mm')
    lay = lay.rotate(-9, expand=True, resample=Image.BICUBIC)
    lay = lay.resize((max(1, int(lay.width * sc)), max(1, int(lay.height * sc))), Image.BICUBIC)
    return lay


# ================================================================ nhân vật rối nước chibi
SKIN = (238, 212, 186)
CHAR_HOOKS = {}  # plugin (vd hsba) gắn thêm chi tiết: 'body' / 'hands' / 'head'
LOOKS = {
    'canhsat': dict(body=(70, 96, 78), hat='police', hair=(30, 28, 30), glasses=False),
    'dieutra': dict(body=(70, 96, 78), hat='police', hair=(30, 28, 30), glasses=True),
    'trinhsat': dict(body=(56, 62, 72), hat=None, hair=(26, 24, 26), glasses=False, jacket=True),
    'ky_thuat': dict(body=(214, 218, 220), hat=None, hair=(30, 28, 30), glasses=True),
    'bacsi': dict(body=(220, 224, 226), hat=None, hair=(40, 34, 30), glasses=False),
    'nghipham': dict(body=(40, 42, 50), hat='cap', hair=(20, 20, 22), glasses=False, shadow=True),
    'trang': dict(body=(74, 80, 92), hat=None, hair=(24, 22, 24), glasses=False),
    'nguoidan': dict(body=(120, 96, 80), hat=None, hair=(30, 26, 24), glasses=False),
    'phunu': dict(body=(150, 90, 100), hat=None, hair=(26, 22, 24), glasses=False, long=True),
    'ongcu': dict(body=(110, 110, 100), hat=None, hair=(214, 214, 210), glasses=True),
    'thamphan': dict(body=(110, 40, 40), hat=None, hair=(40, 40, 40), glasses=True),
    'kiemsat': dict(body=(60, 70, 110), hat=None, hair=(30, 30, 34), glasses=False),
    'canbo': dict(body=(90, 100, 110), hat=None, hair=(30, 28, 30), glasses=False),
}


def pose_for(act, u, dur, ph=0.0):
    """Trả về dict tư thế. u: giây trong hành động."""
    P = dict(aL=8, aR=-8, hx=0, hy=0, tilt=0, bx=0, by=0, mouth=0, prop=None, eyes='n', brow=0)
    b = math.sin(u * 2.2 + ph) * 3
    P['by'] = b
    if act in ('walk', 'run', 'sneak', 'flee', 'exit', 'enter'):
        sp = {'walk': 5.0, 'run': 9.0, 'flee': 10.0, 'sneak': 3.0, 'exit': 5.0, 'enter': 5.0}[act]
        s = math.sin(u * sp + ph)
        P['by'] = -abs(s) * (10 if act in ('run', 'flee') else 6)
        P['tilt'] = s * 4 + (8 if act in ('run', 'flee') else 0)
        P['aL'] = 25 * s; P['aR'] = -25 * s
        if act == 'sneak':
            P['by'] += 10; P['tilt'] = 10; P['aL'] = 40; P['aR'] = 30
    elif act == 'talk':
        P['mouth'] = abs(math.sin(u * 11 + ph)) * (1 if (u * 1.3) % 3 < 2.2 else 0)
        P['aR'] = 20 + 25 * (0.5 + 0.5 * math.sin(u * 2.8 + ph)); P['tilt'] = math.sin(u * 1.7) * 3
    elif act == 'argue':
        P['mouth'] = abs(math.sin(u * 14 + ph)); P['aR'] = 60 + 30 * math.sin(u * 5); P['aL'] = 40 + 20 * math.sin(u * 4 + 1)
        P['brow'] = 1; P['tilt'] = math.sin(u * 3) * 5
    elif act == 'point':
        k = ease(min(1, u / 0.4))
        P['aR'] = 95 * k; P['mouth'] = abs(math.sin(u * 10)) * 0.7 if u > 0.4 else 0
    elif act == 'nod':
        P['hy'] = max(0, math.sin(u * 6)) * 7; P['mouth'] = 0
    elif act == 'shake_head':
        P['hx'] = math.sin(u * 9) * 8; P['tilt'] = math.sin(u * 9) * 4
    elif act == 'look':
        P['hx'] = 10 * math.sin(u * 0.9 + ph); P['tilt'] = 6 * math.sin(u * 0.9 + ph); P['aL'] = 10; P['aR'] = -5
    elif act == 'search':
        P['prop'] = 'glass'; P['aR'] = 70 + 15 * math.sin(u * 2); P['tilt'] = 8; P['by'] = 8 + b
        P['bx'] = 14 * math.sin(u * 0.8)
    elif act == 'read':
        P['prop'] = 'paper'; P['aR'] = 62; P['aL'] = 55; P['hy'] = 4; P['eyes'] = 'down'
    elif act == 'write':
        P['prop'] = 'pen'; P['aR'] = 55 + 8 * math.sin(u * 12); P['aL'] = 40; P['hy'] = 6; P['eyes'] = 'down'
    elif act == 'phone':
        P['prop'] = 'phone'; P['aR'] = 150; P['mouth'] = abs(math.sin(u * 9)) * 0.8; P['tilt'] = -5
    elif act == 'knock':
        P['aR'] = 85 + 18 * max(0, math.sin(u * 12)); P['tilt'] = 3
    elif act == 'give':
        k = ease(min(1, u / 0.6)); P['aR'] = 85 * k; P['prop'] = 'paper'
    elif act == 'crouch':
        P['by'] = 34; P['tilt'] = 12; P['aR'] = 60; P['aL'] = 45
    elif act == 'shock':
        k = min(1, u / 0.18)
        P['by'] = -16 * math.sin(k * math.pi) ; P['aL'] = 120 * ease(k); P['aR'] = -120 * ease(k) * -1
        P['aR'] = 120 * ease(k); P['eyes'] = 'wide'; P['mouth'] = 0.8
    elif act == 'tremble':
        P['bx'] = math.sin(u * 40) * 2.5; P['eyes'] = 'down'; P['aL'] = 20; P['aR'] = 20
    elif act == 'sad':
        P['hy'] = 8; P['eyes'] = 'down'; P['tilt'] = -4; P['aL'] = 4; P['aR'] = -4
    elif act == 'turn':
        k = ease(min(1, u / 0.5)); P['hx'] = -12 + 24 * k; P['tilt'] = -6 + 12 * k
    elif act == 'wait':
        P['aL'] = 30; P['aR'] = 30; P['hx'] = 4 * math.sin(u * 0.7)
    elif act == 'cuff':  # bị đưa đi: hai tay phía trước
        P['aL'] = 35; P['aR'] = 35; P['hy'] = 6; P['eyes'] = 'down'
    elif act == 'stamp':
        P['aR'] = 70 - 40 * max(0, math.sin(u * 4)); P['prop'] = 'stamp'
    elif act == 'stand':
        pass
    return P


def draw_char(who, P, scale=1.0, flip=False, tag=None):
    """Vẽ 1 nhân vật vào RGBA; trả (ảnh, ox, oy) với (ox,oy) = điểm chân giữa."""
    L = LOOKS.get(who, LOOKS['nguoidan'])
    cw, ch = 360, 560
    s = SD(cw, ch, (0, 0, 0, 0), 'RGBA')
    fx = cw / 2 + P['bx']
    base = ch - 30 + P['by'] * 0.3
    # bóng đổ
    s.ell([fx - 110, ch - 44, fx + 110, ch - 16], (0, 0, 0, 90))
    # thân rối (váy gỗ)
    sk_top = base - 120
    s.poly([(fx - 72, sk_top), (fx + 72, sk_top), (fx + 92, base), (fx - 92, base)], (118, 40, 40, 255))
    s.rect([fx - 94, base - 22, fx + 94, base], (70, 26, 26, 255), r=6)
    for k in range(3):
        x = fx - 46 + k * 46
        s.arc([x - 16, sk_top + 50, x + 16, sk_top + 78], 200, 340, (236, 226, 210, 255), 4)
    s.rect([fx - 76, sk_top - 8, fx + 76, sk_top + 10], (150, 120, 60, 255), r=4)
    # thân trên
    tilt = math.radians(P['tilt'])
    neck = (fx + math.sin(tilt) * 100, sk_top - 100 + P['by'] * 0.6)
    tx0 = fx
    body = L['body']
    s.poly([(tx0 - 56, sk_top), (tx0 + 56, sk_top), (neck[0] + 44, neck[1] + 8), (neck[0] - 44, neck[1] + 8)], body + (255,))
    if L.get('jacket'):
        s.line([(neck[0], neck[1] + 10), (tx0, sk_top)], shade(body, 0.7) + (255,), 4)
    else:
        for k in range(3):
            s.circ(neck[0] * (1 - k / 3) + tx0 * (k / 3), neck[1] + 28 + k * 26, 4, (230, 200, 120, 255))
    if who in ('canhsat', 'dieutra'):
        s.rect([neck[0] - 34, neck[1] + 8, neck[0] - 14, neck[1] + 16], (200, 50, 50, 255))
        s.rect([neck[0] + 14, neck[1] + 8, neck[0] + 34, neck[1] + 16], (200, 50, 50, 255))
    _hook = CHAR_HOOKS.get('body')
    if _hook:
        _hook(s, who, L, P, neck=neck, tx0=tx0, sk_top=sk_top)
    # tay
    sh_y = neck[1] + 24
    hands = {}
    for side, ang in (('L', P['aL']), ('R', P['aR'])):
        sg = -1 if side == 'L' else 1
        sx = neck[0] + sg * 42
        a = math.radians(ang)
        ex = sx + sg * math.sin(a) * 46 + sg * 6
        ey = sh_y + math.cos(a) * 46
        hx = ex + sg * math.sin(a * 1.15) * 44
        hy = ey + math.cos(a * 1.15) * 44
        s.cap((sx, sh_y), (ex, ey), 26, shade(body, 0.92) + (255,))
        s.cap((ex, ey), (hx, hy), 24, shade(body, 0.92) + (255,))
        s.circ(hx, hy, 14, SKIN + (255,))
        hands[side] = (hx, hy)
    # đạo cụ trên tay
    hxr, hyr = hands['R']
    pr = P.get('prop')
    if pr == 'paper':
        s.rect([hxr - 6, hyr - 50, hxr + 44, hyr + 10], (236, 232, 220, 255), r=3)
        for k in range(4):
            s.line([(hxr + 2, hyr - 38 + k * 11), (hxr + 36, hyr - 38 + k * 11)], (120, 120, 120, 255), 2)
    elif pr == 'glass':
        s.line([(hxr, hyr), (hxr + 22, hyr - 26)], (60, 50, 40, 255), 7)
        s.circ(hxr + 38, hyr - 44, 24, (200, 230, 240, 150), (60, 60, 60, 255), 5)
    elif pr == 'pen':
        s.rect([hxr - 30, hyr + 2, hxr + 40, hyr + 12], (236, 232, 220, 255))
        s.line([(hxr, hyr), (hxr + 10, hyr - 22)], (30, 30, 30, 255), 4)
    elif pr == 'phone':
        s.rect([hxr - 10, hyr - 30, hxr + 10, hyr + 6], (30, 32, 36, 255), r=4)
    elif pr == 'stamp':
        s.rect([hxr - 16, hyr, hxr + 16, hyr + 26], (160, 40, 40, 255), r=4)
    _hook = CHAR_HOOKS.get('hands')
    if _hook:
        _hook(s, who, L, P, hands=hands, neck=neck)
    # đầu
    hx_, hy_ = neck[0] + P['hx'], neck[1] - 50 + P['hy']
    R = 54
    if L.get('long'):
        s.rect([hx_ - R - 4, hy_ - 10, hx_ + R + 4, hy_ + 62], L['hair'] + (255,), r=24)
    s.circ(hx_, hy_, R, SKIN + (255,))
    hair = L['hair']
    if L.get('hat') != 'police':
        s.d.chord([(hx_ - R - 2) * SS, (hy_ - R - 4) * SS, (hx_ + R + 2) * SS, (hy_ + R * 0.6) * SS], 180, 360, fill=hair + (255,))
        s.poly([(hx_ - R, hy_ - 6), (hx_ - R + 30, hy_ - 30), (hx_ - 8, hy_ - 16), (hx_ + 18, hy_ - 34), (hx_ + R, hy_ - 4), (hx_ + R, hy_ - 20), (hx_ - R, hy_ - 20)], hair + (255,))
    if L.get('hat') == 'police':
        s.poly([(hx_ - R - 10, hy_ - 28), (hx_ + R + 10, hy_ - 28), (hx_ + R + 22, hy_ - 74), (hx_ - R - 22, hy_ - 74)], (64, 92, 70, 255))
        s.rect([hx_ - R - 8, hy_ - 34, hx_ + R + 8, hy_ - 20], (34, 40, 34, 255), r=4)
        s.circ(hx_, hy_ - 52, 10, (220, 60, 50, 255))
        s.circ(hx_, hy_ - 52, 5, (250, 210, 90, 255))
    elif L.get('hat') == 'cap':
        s.d.chord([(hx_ - R - 2) * SS, (hy_ - R - 8) * SS, (hx_ + R + 2) * SS, (hy_ + R * 0.3) * SS], 180, 360, fill=(30, 32, 38, 255))
        s.rect([hx_ - 4, hy_ - 24, hx_ + R + 40, hy_ - 12], (24, 26, 30, 255), r=6)
    _hook = CHAR_HOOKS.get('head')
    if _hook:
        _hook(s, who, L, P, hx=hx_, hy=hy_, R=R)
    # mặt
    ex_ = 20
    ey_ = hy_ + 8
    if L.get('shadow'):
        s.circ(hx_, hy_ + 6, R - 6, (52, 50, 58, 255))
        s.circ(hx_ - ex_, ey_, 5, (230, 230, 230, 255)); s.circ(hx_ + ex_, ey_, 5, (230, 230, 230, 255))
    else:
        if P['eyes'] == 'down':
            s.arc([hx_ - ex_ - 8, ey_ - 4, hx_ - ex_ + 8, ey_ + 8], 0, 180, (30, 26, 26, 255), 3)
            s.arc([hx_ + ex_ - 8, ey_ - 4, hx_ + ex_ + 8, ey_ + 8], 0, 180, (30, 26, 26, 255), 3)
        else:
            r = 9 if P['eyes'] == 'wide' else 7
            for sg in (-1, 1):
                s.circ(hx_ + sg * ex_, ey_, r, (24, 22, 24, 255))
                s.circ(hx_ + sg * ex_ + 2, ey_ - 3, 2.5, (255, 255, 255, 255))
        if L.get('glasses'):
            for sg in (-1, 1):
                s.circ(hx_ + sg * ex_, ey_, 15, None, (40, 40, 44, 255), 3)
            s.line([(hx_ - 5, ey_), (hx_ + 5, ey_)], (40, 40, 44, 255), 3)
        if P.get('brow'):
            s.line([(hx_ - ex_ - 10, ey_ - 20), (hx_ - ex_ + 8, ey_ - 14)], (30, 26, 26, 255), 4)
            s.line([(hx_ + ex_ + 10, ey_ - 20), (hx_ + ex_ - 8, ey_ - 14)], (30, 26, 26, 255), 4)
        for sg in (-1, 1):
            s.circ(hx_ + sg * 34, ey_ + 20, 9, (236, 150, 150, 160))
        m = P['mouth']
        if m > 0.15:
            s.ell([hx_ - 8, ey_ + 24, hx_ + 8, ey_ + 26 + 12 * m], (120, 40, 40, 255))
        else:
            s.line([(hx_ - 8, ey_ + 30), (hx_ + 8, ey_ + 30)], (110, 60, 60, 255), 3)
    img = s.done()
    if flip:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    if tag:
        d = ImageDraw.Draw(img)
        f = F(22, 'ExtraBold')
        tw = d.textlength(tag, font=f)
        ty = max(4, int(hy_ - R - (80 if L.get('hat') == 'police' else 40)) - 34)
        cx = cw / 2 + (P['bx'] if not flip else -P['bx'])
        d.rounded_rectangle([cx - tw / 2 - 12, ty, cx + tw / 2 + 12, ty + 34], radius=5, fill=TAG, outline=(80, 44, 10), width=2)
        d.text((cx, ty + 17), tag, font=f, fill=INK, anchor='mm')
    if scale != 1.0:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.BILINEAR)
    return img, img.width // 2, img.height - int(30 * scale)


# ================================================================ cảnh = nền + người
def act_at(c, t_in, dur):
    """Xử lý chuỗi 'walk>knock' và di chuyển. Trả (act, u, x, flip)."""
    acts = str(c.get('act', 'stand')).split('>')
    x1 = float(c.get('x', 540))
    x0 = float(c['from']) if 'from' in c else x1
    if acts[0] == 'exit':
        x0, x1 = x1, float(c.get('to_x', 1300))
    if acts[0] in ('flee', 'run') and 'to_x' in c:
        x0, x1 = x1, float(c['to_x'])
    move = acts[0] in ('walk', 'run', 'sneak', 'flee', 'exit', 'enter') and abs(x1 - x0) > 1
    speed = {'run': 480, 'flee': 420, 'sneak': 150}.get(acts[0], 260)
    tmove = abs(x1 - x0) / speed if move else 0
    if move and t_in < tmove:
        k = t_in / tmove
        x = x0 + (x1 - x0) * k
        return acts[0], t_in, x, x1 < x0
    if move:
        rest = acts[1] if len(acts) > 1 else ('wait' if acts[0] != 'exit' else 'stand')
        flip = x1 < x0 if acts[0] != 'exit' else False
        if acts[0] == 'exit':
            return 'stand', t_in, x1, False
        return rest, t_in - tmove, x1, c.get('face', 'r' if not flip else 'l') == 'l'
    if len(acts) > 1:
        cut = min(dur * 0.45, 1.6)
        if t_in < cut:
            return acts[0], t_in, x1, c.get('face') == 'l'
        return acts[1], t_in - cut, x1, c.get('face') == 'l'
    return acts[0], t_in, x1, c.get('face') == 'l'


def compose_stage(beat, t_in, dur, part_n):
    bgname = beat.get('bg', 'office')
    img = scene_bg(bgname).copy()
    people = []
    for i, c in enumerate((beat.get('extras') or [])):
        people.append((c, 0.95 * float(c.get('scale', 1)), True, i))
    for i, c in enumerate((beat.get('cast') or [])):
        people.append((c, 1.25 * float(c.get('scale', 1.0)), False, i + 10))
    # vẽ từ xa đến gần (y nhỏ trước)
    people.sort(key=lambda p: (float(p[0].get('y', GROUND)), p[1]))
    fg, fy = scene_fg(bgname)
    fg_done = fg is None
    for c, sc, ex, idx in people:
        if not fg_done and float(c.get('y', GROUND)) > fy:
            img.paste(fg, (0, 0), fg); fg_done = True
        act, u, x, flip = act_at(c, t_in, dur)
        P = pose_for(act, u, dur, ph=idx * 1.7)
        y = float(c.get('y', GROUND - (40 if ex else 0)))
        tag = None if ex else c.get('tag')
        im, ox, oy = draw_char(c.get('who', 'canhsat'), P, sc, flip=flip, tag=tag)
        if ex:
            dark = Image.new('RGBA', im.size, (20, 26, 36, 0))
            a = im.getchannel('A').point(lambda v: int(v * 0.35))
            dark.putalpha(a)
            im = Image.alpha_composite(im, dark)
        if -400 < x < W + 400:
            img.paste(im, (int(x - ox), int(y - oy)), im)
    if not fg_done:
        img.paste(fg, (0, 0), fg)
    return img


def compose_board(beat, t_in, dur):
    img = scene_bg('board').copy()
    bd = beat.get('board') or {}
    cards = bd.get('cards') or []
    pos = bd.get('pos') or []
    at = bd.get('at') or [i * 0.6 for i in range(len(cards))]
    links = bd.get('links') or []
    d = ImageDraw.Draw(img)
    centers = []
    for i, txt in enumerate(cards):
        x, y = pos[i] if i < len(pos) else (300 + (i % 2) * 480, 480 + (i // 2) * 200)
        centers.append((x, y))
    for (a, b) in links:
        if a < len(centers) and b < len(centers):
            ta = max(at[a] if a < len(at) else 0, at[b] if b < len(at) else 0) + 0.3
            k = ease((t_in - ta) / 0.5)
            if k > 0:
                (x0, y0), (x1, y1) = centers[a], centers[b]
                d.line([(x0, y0), (x0 + (x1 - x0) * k, y0 + (y1 - y0) * k)], fill=(170, 30, 30), width=5)
    for i, txt in enumerate(cards):
        ta = at[i] if i < len(at) else 0
        k = ease((t_in - ta) / 0.35)
        if k <= 0:
            continue
        x, y = centers[i]
        f = F(30, 'ExtraBold')
        lines = str(txt).split('|')
        tw = max(d.textlength(l, font=f) for l in lines)
        hh = 46 * len(lines) + 20
        card = Image.new('RGBA', (int(tw + 60), int(hh + 20)), (0, 0, 0, 0))
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([6, 8, card.width - 4, card.height - 2], radius=8, fill=(0, 0, 0, 90))
        red = str(txt).startswith('!')
        cd.rounded_rectangle([0, 0, card.width - 8, card.height - 10], radius=8, fill=(244, 238, 222, 255) if not red else (200, 44, 40, 255))
        for j, l in enumerate(lines):
            l2 = l.lstrip('!')
            cd.text(((card.width - 8) / 2, 10 + 23 + j * 46), l2, font=f, fill=INK if not red else (255, 246, 236), anchor='mm')
        cd.ellipse([(card.width - 8) / 2 - 10, -2, (card.width - 8) / 2 + 10, 18], fill=(200, 40, 40, 255))
        rot = (-3 + (i * 7) % 7) * 1.0
        card = card.rotate(rot, expand=True, resample=Image.BICUBIC)
        sc = 0.7 + 0.3 * k
        card = card.resize((max(1, int(card.width * sc)), max(1, int(card.height * sc))), Image.BICUBIC)
        img.paste(card, (int(x - card.width / 2), int(y - card.height / 2)), card)
    return img


def cam_params(beat, t_in, dur):
    cam = str(beat.get('cam') or 'wide')
    z, cx, cy = 1.0, 540.0, 960.0
    if cam.startswith('mid'):
        z = 1.22; cy = 1000
        if ':' in cam:
            cx = float(cam.split(':')[1])
    elif cam.startswith('close'):
        z = 1.55
        if ':' in cam:
            a = cam.split(':')[1].split(',')
            cx = float(a[0]); cy = float(a[1]) if len(a) > 1 else 1080
    elif cam == 'two':
        z = 1.12; cy = 1000
    # đẩy máy chậm
    z *= 1.0 + 0.035 * min(1.0, t_in / max(dur, 1.0))
    return z, cx, cy


def apply_cam(img, z, cx, cy, shake=(0, 0)):
    if z <= 1.001 and shake == (0, 0):
        return img
    hw, hh = W / (2 * z), H / (2 * z)
    cx = min(max(cx, hw), W - hw) + shake[0]
    cy = min(max(cy, hh), H - hh) + shake[1]
    a = 1 / z
    return img.transform((W, H), Image.AFFINE, (a, 0, cx - hw, 0, a, cy - hh), resample=Image.BILINEAR)


# ================================================================ chữ màn hình
def wrap(words, f, maxw, d):
    lines, cur = [], []
    for w in words:
        t = ' '.join(cur + [w])
        if cur and d.textlength(t, font=f) > maxw:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(cur)
    return lines


_tmpd = ImageDraw.Draw(Image.new('RGB', (4, 4)))


def text_outline(d, xy, s, f, fill, stroke=(10, 10, 12), sw=5, anchor='mm'):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=stroke)


def cover_card(spec, base):
    """Khung đầu: thẻ tiêu đề noir (nhãn đỏ PHẦN x, tên vụ chữ vàng, địa điểm–năm)."""
    im = base.copy()
    dark = Image.new('RGBA', (W, H), (6, 8, 12, 170))
    im = Image.alpha_composite(im.convert('RGBA'), dark)
    d = ImageDraw.Draw(im)
    lines = str(spec.get('hook') or spec.get('series') or '').split('|')
    f = F(92, 'Black')
    lh = 108
    y0 = 860 - len(lines) * lh / 2
    badge = spec.get('badge') or f"PHẦN {spec.get('part', 1)}"
    fb = F(40, 'ExtraBold')
    bw = d.textlength(badge, font=fb)
    d.rounded_rectangle([540 - bw / 2 - 28, y0 - 110, 540 + bw / 2 + 28, y0 - 46], radius=32, fill=RED)
    d.text((540, y0 - 78), badge, font=fb, fill=(255, 244, 232), anchor='mm')
    for i, l in enumerate(lines):
        ff = f
        while d.textlength(l, font=ff) > 900 and ff.size > 50:
            ff = F(ff.size - 6, 'Black')
        text_outline(d, (540, y0 + i * lh + lh / 2), l, ff, YEL, sw=7)
    sub = spec.get('cover_sub') or ''
    if sub:
        text_outline(d, (540, y0 + len(lines) * lh + 46), sub, F(40, 'Bold'), (246, 242, 232), sw=4)
    return im.convert('RGB')


class Overlay:
    def __init__(self, spec):
        self.spec = spec
        self.series = str(spec.get('series') or '').upper()
        self.pn = f"HỒ SƠ VỤ ÁN • P{spec.get('part', 1)}"
        self.keys = [k.lower() for k in (spec.get('keys') or [])]

    def title_big(self, d, a):
        if a <= 0:
            return
        band = Image.new('RGBA', (W, 260), (8, 10, 14, int(130 * a)))
        self._im.paste(band, (0, 250), band)
        f = F(50, 'ExtraBold')
        s = self.series
        while d.textlength(s, font=f) > 960 and f.size > 34:
            f = F(f.size - 2, 'ExtraBold')
        col = (236, 230, 216, int(255 * a))
        d.text((540, 345), s, font=f, fill=col, anchor='mm')
        fs = F(28, 'Bold')
        sp = ' '.join(list(self.pn)).replace('   ', '  ')
        d.text((540, 434), self.pn, font=fs, fill=(240, 196, 70, int(255 * a)), anchor='mm', spacing=4)
        d.line([(0, 470), (W, 470)], fill=(200, 40, 40, int(220 * a)), width=3)

    def label_small(self, d, a):
        if a <= 0:
            return
        d.rectangle([84, 290, 89, 322], fill=(200, 40, 40, int(255 * a)))
        d.text((104, 306), self.pn, font=F(28, 'Bold'), fill=(214, 210, 200, int(230 * a)), anchor='lm')

    def typed_label(self, d, txt, k):
        if not txt:
            return
        n = int(len(txt) * min(1, k))
        d.text((104, 346), txt[:n].upper(), font=F(26, 'Mono'), fill=(220, 186, 90, 235), anchor='lm')

    def cards(self, d, cards, k):
        y = 430
        for i, c in enumerate(cards[:2]):
            if isinstance(c, str):
                c = {'t': c}
            t = str(c.get('t', '')).upper()
            red = bool(c.get('red'))
            f = F(38, 'ExtraBold')
            while d.textlength(t, font=f) > 880 and f.size > 26:
                f = F(f.size - 2, 'ExtraBold')
            tw = d.textlength(t, font=f)
            kk = ease((k - i * 0.25) / 0.3)
            if kk <= 0:
                continue
            a = int(255 * kk)
            x0 = 540 - tw / 2 - 24; x1 = 540 + tw / 2 + 24
            yy = y + (1 - kk) * 16
            d.rounded_rectangle([x0, yy, x1, yy + 62], radius=6, fill=(RED + (a,)) if red else (12, 14, 18, int(225 * kk)))
            d.text((540, yy + 31), t, font=f, fill=(255, 246, 236, a) if red else (YEL + (a,)), anchor='mm')
            y += 74

    def subtitle(self, d, sent, t_in, dur, wt):
        words = sent.split()
        if not words:
            return
        f = F(54, 'Bold')
        lines = wrap(words, f, 860, d)
        # chia cụm ≤ 2 dòng
        chunks, i = [], 0
        while i < len(lines):
            chunks.append(lines[i:i + 2]); i += 2
        cur = sum(1 for x in wt if t_in >= x) - 1
        norm = [w.lower().strip('.,!?…:;"“”()') for w in words]
        hl = set()
        for k in self.keys:
            kw = k.split()
            for i0 in range(len(norm) - len(kw) + 1):
                if norm[i0:i0 + len(kw)] == kw:
                    hl.update(range(i0, i0 + len(kw)))
        # cụm đang đọc
        idx, acc = 0, 0
        for ci, ch in enumerate(chunks):
            n = sum(len(l) for l in ch)
            if cur < acc + n:
                idx = ci; break
            acc += n
            idx = ci
        acc = sum(sum(len(l) for l in ch) for ch in chunks[:idx])
        ch = chunks[idx]
        lh = 70
        ybot = 1438
        y = ybot - len(ch) * lh
        wi = acc
        for ln in ch:
            tw = d.textlength(' '.join(ln), font=f)
            x = 540 - tw / 2
            for w in ln:
                key = wi in hl
                col = YEL if (wi == cur or key) else CREAM
                d.text((x + 3, y + 4), w, font=f, fill=(0, 0, 0, 200))
                d.text((x, y), w, font=f, fill=col + (255,), stroke_width=2, stroke_fill=(10, 10, 12, 255))
                x += d.textlength(w + ' ', font=f)
                wi += 1
            y += lh

    def end_card(self, im, k):
        d = ImageDraw.Draw(im)
        txt = str(self.spec.get('end_text') or 'CÒN TIẾP')
        a = int(255 * ease(k / 0.4))
        f = F(84, 'Black')
        d.text((540, 930), txt, font=f, fill=(246, 242, 236, a), anchor='mm')
        tw = d.textlength(txt, font=f)
        d.line([(540 - tw / 2 * ease(k / 0.6), 1000), (540 + tw / 2 * ease(k / 0.6), 1000)], fill=(200, 40, 40, a), width=6)

    def draw(self, im, ctx):
        self._im = im
        d = ImageDraw.Draw(im, 'RGBA')
        t = ctx['t']
        tb = ctx['title_until']
        if t < tb:
            self.title_big(d, 1.0 if t < tb - 0.4 else (tb - t) / 0.4)
        else:
            self.label_small(d, min(1, (t - tb) / 0.4))
            self.typed_label(d, ctx.get('label'), (ctx['t_in']) / 0.8)
        if ctx.get('cards'):
            self.cards(d, ctx['cards'], ctx['t_in'] / 1.0 if not ctx.get('cont_cards') else 9)
        if ctx.get('sent') is not None:
            self.subtitle(d, ctx['sent'], t, ctx['dur'], ctx['wt'])


# ================================================================ audio
def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=180) as r, open(path, 'wb') as f:
        f.write(r.read())
    return path


def decode(path, sr=44100, tempo=1.0):
    af = ['-af', f'atempo={tempo}'] if abs(tempo - 1.0) > 1e-3 else []
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path] + af + ['-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def trim_sil(a, sr=44100, th=0.012):
    idx = np.where(np.abs(a) > th)[0]
    if not len(idx):
        return a
    s0 = max(0, idx[0] - int(0.03 * sr)); s1 = min(len(a), idx[-1] + int(0.08 * sr))
    return a[s0:s1]


def timeline(spec, dry):
    n = len(spec['sents'])
    urls = spec.get('voice_urls') or []
    tempo = float(spec.get('tempo') or 0.9)
    voices, durs = [], []
    for i in range(n):
        if dry or i >= len(urls) or not urls[i]:
            words = len(spec['sents'][i].split())
            durs.append(max(1.4, words * 0.255 / tempo)); voices.append(None)
            continue
        p = fetch(urls[i], os.path.join(WORK, f'v{i:02d}.mp3'))
        a = trim_sil(decode(p, tempo=tempo))
        voices.append(a); durs.append(len(a) / 44100)
    pauses = list(spec.get('pauses') or [])
    starts, t = [], 0.7
    for i in range(n):
        starts.append(t)
        p = float(pauses[i]) if i < len(pauses) else 0.45
        p = min(max(p, 0.55), 1.1)
        if spec['sents'][i].rstrip().endswith('?'):
            p += 0.35
        bt = spec.get('beats') or []
        if i + 1 < len(bt) and (bt[i + 1].get('bg') != bt[i].get('bg') or bt[i + 1].get('type') != bt[i].get('type')) and not bt[i + 1].get('cont'):
            p += 0.15
        t += durs[i] + p
    end_at = t + 0.2
    total = end_at + 2.6
    return starts, durs, voices, end_at, total


def synth_sfx(N, sr):
    return np.zeros(N, np.float32)


def build_audio(spec, starts, durs, voices, end_at, total, path, beats, sr=44100):
    N = int(total * sr) + sr
    voice = np.zeros(N, np.float32)
    act = np.zeros(N, np.float32)
    for st, d, a in zip(starts, durs, voices):
        i0 = int(st * sr)
        if a is not None:
            seg = a[: N - i0]
            voice[i0:i0 + len(seg)] += seg
        act[i0:i0 + int(d * sr)] = 1.0
    t = np.arange(N) / sr
    music = np.zeros(N, np.float32)
    mus = spec.get('music') or {}
    # đoạn theo mood
    segs = []
    for i, b in enumerate(beats):
        m = b.get('mood') or (segs[-1][0] if segs else 'dieu_tra')
        st = 0.0 if i == 0 else starts[i] - 0.3
        if not segs or segs[-1][0] != m:
            segs.append([m, st])
    tracks = {}
    for m, _ in segs:
        if m in tracks or m not in mus:
            continue
        try:
            p = fetch(mus[m], os.path.join(WORK, f'm_{m}.mp3'))
            tracks[m] = decode(p)
        except Exception as e:
            print('nhac loi', m, str(e)[:80])
    if tracks:
        for k, (m, st) in enumerate(segs):
            en = segs[k + 1][1] if k + 1 < len(segs) else total
            a = tracks.get(m)
            if a is None or not len(a):
                continue
            i0, i1 = int(st * sr), min(N, int((en + 1.2) * sr))
            L = i1 - i0
            reps = int(np.ceil(L / len(a))) + 1
            seg = np.tile(a, reps)[:L].copy()
            fi = min(len(seg), int(1.2 * sr))
            seg[:fi] *= np.linspace(0, 1, fi)
            seg[-fi:] *= np.linspace(1, 0, fi)
            music[i0:i1] += seg
        pk = float(np.percentile(np.abs(music[music != 0]), 99)) if np.any(music) else 1
        music = music / max(pk, 1e-3) * 0.22
    else:
        # nền trầm tự tổng hợp
        for f, g in ((55.0, 0.5), (82.4, 0.3), (110.0, 0.25), (130.8, 0.12)):
            music += g * np.sin(2 * np.pi * f * t + f) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.06 * t + f))
        music *= 0.08
    # hiệu ứng: tiếng "dum" mở đầu
    L = int(1.6 * sr)
    tt = np.arange(L) / sr
    dum = (np.sin(2 * np.pi * (46 + 34 * np.exp(-tt * 9)) * tt) * np.exp(-tt * 3)).astype(np.float32)
    sfx = np.zeros(N, np.float32)
    sfx[:L] += 0.7 * dum
    # máy đánh chữ ở nhãn cảnh
    rng = np.random.default_rng(5)
    for i, b in enumerate(beats):
        if b.get('label') and i < len(starts):
            for k in range(min(14, len(b['label']))):
                i0 = int((starts[i] - 0.1 + k * 0.05) * sr)
                if 0 <= i0 < N - 900:
                    clk = rng.standard_normal(900).astype(np.float32) * np.exp(-np.arange(900) / 120)
                    sfx[i0:i0 + 900] += 0.05 * clk
        if b.get('stamp') and i < len(starts):
            k0 = int(b.get('stamp_s', 0))
            ts = starts[min(len(starts) - 1, i + k0)] + 0.5 if k0 else starts[i] + 0.6
            i0 = int(ts * sr)
            Ls = int(0.5 * sr)
            if i0 + Ls < N:
                tt = np.arange(Ls) / sr
                sfx[i0:i0 + Ls] += 0.5 * np.sin(2 * np.pi * 70 * tt) * np.exp(-tt * 14)
        if b.get('shake') and i < len(starts):
            i0 = int(starts[i] * sr); Ls = int(0.6 * sr)
            if i0 + Ls < N:
                sfx[i0:i0 + Ls] += 0.25 * rng.standard_normal(Ls).astype(np.float32) * np.exp(-np.arange(Ls) / (0.15 * sr))
    # 15 giây cuối: tim đập dồn + riser + impact
    if spec.get('cliff', True):
        t0 = max(1.0, end_at - 15)
        tb = t0
        gap = 1.0
        while tb < end_at - 0.2:
            for off, g in ((0, 1.0), (0.18, 0.6)):
                i0 = int((tb + off) * sr); Lh = int(0.25 * sr)
                if i0 + Lh < N:
                    tt = np.arange(Lh) / sr
                    amp = 0.25 + 0.4 * (tb - t0) / 15
                    sfx[i0:i0 + Lh] += amp * g * np.sin(2 * np.pi * 52 * tt) * np.exp(-tt * 22)
            tb += gap
            gap = max(0.45, gap * 0.93)
        i0, i1 = int((end_at - 6) * sr), int(end_at * sr)
        if i0 > 0:
            tt = np.arange(i1 - i0) / sr
            sfx[i0:i1] += 0.06 * np.sin(2 * np.pi * (200 + 600 * (tt / 6) ** 2) * tt) * (tt / 6) ** 2
    i0 = int(end_at * sr); Li = int(1.8 * sr)
    if i0 + Li < N:
        tt = np.arange(Li) / sr
        sfx[i0:i0 + Li] += 0.8 * np.sin(2 * np.pi * (40 + 40 * np.exp(-tt * 8)) * tt) * np.exp(-tt * 2.5)
    k_len = int(0.3 * sr)
    sm = np.convolve(act, np.ones(k_len, np.float32) / k_len, mode='same')
    duck = 1.0 - 0.55 * np.clip(sm, 0, 1)
    after = np.clip(1 - (t - end_at) / 2.0, 0.2, 1)
    mixed = voice * 1.0 + music * duck * after + sfx
    fade = np.clip((total - t) / 1.2, 0, 1)
    mixed *= fade
    peak = float(np.max(np.abs(mixed))) or 1.0
    mixed = (mixed / peak * 0.9).astype(np.float32)[: int(total * sr)]
    pcm = (np.clip(np.stack([mixed, mixed], 1), -1, 1) * 32767).astype('<i2').tobytes()
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm)


# ================================================================ spec
def load_spec():
    s = os.environ.get('SPEC_JSON', '')
    if not s:
        sys.exit('thieu SPEC_JSON')
    if os.path.exists(s):
        s = open(s, encoding='utf-8').read()
    spec = json.loads(s)
    if isinstance(spec, str):
        spec = json.loads(spec)
    sents = [re.sub(r'\[ngh[iỉ][^\]]*\]', '', str(x)).strip() for x in (spec.get('sents') or [])]
    sents = [re.sub(r'\s+', ' ', x) for x in sents]
    spec['sents'] = sents
    beats = list(spec.get('beats') or [])
    if len(beats) != len(sents):
        sys.exit(f'so beat {len(beats)} khac so cau {len(sents)}')
    # beat 'cont': kế thừa beat trước
    full = []
    for i, b in enumerate(beats):
        if b.get('cont') and full:
            nb = dict(full[-1]); nb.update({k: v for k, v in b.items() if k != 'cont'}); nb['_cont'] = True
            full.append(nb)
        else:
            full.append(dict(b))
    spec['beats'] = full
    return spec


def word_times(sent, start, dur):
    words = sent.split()
    wts = [len(w) + 2 for w in words]
    tot = float(sum(wts)) or 1.0
    acc, times = 0.0, []
    for w in wts:
        times.append(start + dur * 0.95 * acc / tot)
        acc += w
    return times


# ================================================================ dựng
def main():
    dry = os.environ.get('DRY') == '1'
    os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    spec = load_spec()
    sents, beats = spec['sents'], spec['beats']
    n = len(sents)
    starts, durs, voices, end_at, total = timeline(spec, dry)
    print(json.dumps({'sentences': n, 'duration': round(total, 2)}, ensure_ascii=False), flush=True)
    wts = [word_times(s, starts[i], durs[i]) for i, s in enumerate(sents)]
    # cảnh đầu: giữ tiêu đề lớn tới khi đổi bối cảnh (≤ 9 s)
    first_bg = beats[0].get('bg')
    title_until = 9.0
    for i in range(1, n):
        if beats[i].get('bg') != first_bg or beats[i].get('type', 'stage') != 'stage':
            title_until = min(9.0, starts[i]); break
    title_until = max(title_until, 3.0)
    vig = vignette_layer()
    ov = Overlay(spec)
    rng = np.random.default_rng(1)
    grain = [Image.fromarray(np.clip(rng.normal(0, 7, (H // 2, W // 2)) + 128, 0, 255).astype(np.uint8), 'L').resize((W, H)) for _ in range(4)]
    beat_start = [0.0] + [starts[i] - 0.12 for i in range(1, n)]
    # chuỗi 'cont': thời gian tính từ đầu chuỗi
    chain0 = []
    for i in range(n):
        chain0.append(chain0[-1] if (i and beats[i].get('_cont')) else i)
    cover_img = {}

    def raw_scene(i, t):
        b = beats[i]
        j = chain0[i]
        t_in = t - beat_start[j]
        dur = (beat_start[i + 1] if i + 1 < n else end_at) - beat_start[j]
        typ = b.get('type', 'stage')
        if typ == 'insert':
            img = draw_insert(b, t_in)
        elif typ == 'board':
            img = compose_board(b, t_in, dur)
        else:
            img = compose_stage(b, t_in, dur, spec.get('part', 1))
        z, cx, cy = cam_params(b, t_in, dur)
        if typ != 'stage':
            z = 1.0 + 0.05 * min(1.0, t_in / max(dur, 1.0)); cx, cy = 540, 900
        sh = (0, 0)
        if b.get('shake') and t - beat_start[i] < 0.6:
            k = 1 - (t - beat_start[i]) / 0.6
            sh = (math.sin(t * 90) * 14 * k, math.cos(t * 77) * 10 * k)
            z = max(z, 1.04)
        img = apply_cam(img, z, cx, cy, sh)
        if typ == 'insert' and b.get('stamp'):
            k0 = int(b.get('stamp_s', 0))
            ts = (starts[min(n - 1, i + k0)] + 0.5) if k0 else (beat_start[i] + 0.6)
            if b.get('_cont') and not k0:
                ts = beat_start[j] + 0.6
            if t >= ts:
                st = stamp_layer(str(b['stamp']), t - ts)
                img.paste(st, (int(640 - st.width / 2), int(960 - st.height / 2)), st)
        return img

    def frame(t):
        if t >= end_at:
            im = Image.new('RGB', (W, H), (8, 9, 12))
            ov.end_card(im, t - end_at)
            return im
        i = 0
        for k in range(n):
            if t >= beat_start[k]:
                i = k
        img = raw_scene(i, t)
        # hoà cảnh 0.2 s khi đổi bối cảnh
        if i > 0 and t - beat_start[i] < 0.2 and not beats[i].get('_cont') and beats[i].get('bg') != beats[i - 1].get('bg'):
            prev = raw_scene(i - 1, t)
            img = Image.blend(prev, img, (t - beat_start[i]) / 0.2)
        img = img.convert('RGBA')
        img = Image.alpha_composite(img, vig)
        g = grain[int(t * FPS) % 4]
        img = Image.composite(img, Image.new('RGBA', (W, H), (255, 255, 255, 255)), g.point(lambda v: 255 if v < 150 else 248))
        b = beats[i]
        j = chain0[i]
        ctx = dict(t=t, t_in=t - beat_start[i], title_until=title_until, label=b.get('label') if not b.get('_cont') or beats[i - 1].get('label') != b.get('label') else None,
                   cards=b.get('cards'), cont_cards=b.get('_cont') and beats[i - 1].get('cards') == b.get('cards'),
                   sent=sents[i] if t >= starts[i] - 0.1 else (sents[i - 1] if i else None), dur=durs[i], wt=wts[i] if t >= starts[i] - 0.1 else (wts[i - 1] if i else []))
        if b.get('_cont') and beats[i - 1].get('label') == b.get('label'):
            ctx['label'] = b.get('label'); ctx['t_in'] = t - beat_start[j]
        ov.draw(img, ctx)
        im = img.convert('RGB')
        if t < 0.2:  # khung đầu: thẻ tiêu đề noir
            if 'c' not in cover_img:
                cover_img['c'] = cover_card(spec, raw_scene(0, 0.0).convert('RGBA'))
            im = cover_img['c'] if t < 0.14 else Image.blend(cover_img['c'], im, (t - 0.14) / 0.06)
        return im

    at = os.environ.get('FRAMES_AT')
    if dry or at:
        pts = [float(x) for x in (at or '0.05,3,10').split(',') if x.strip()]
        for p in pts:
            frame(min(p, total - 0.05)).save(os.path.join(OUT, f'at_{p:g}.png'))
        tl = [{'i': i, 'start': round(starts[i], 2), 'dur': round(durs[i], 2), 'sent': sents[i][:40]} for i in range(n)]
        json.dump({'total': total, 'starts': starts, 'durs': durs}, open(os.path.join(OUT, 'timeline.json'), 'w'))
        if dry:
            return
    wav = os.path.join(WORK, 'mix.wav')
    build_audio(spec, starts, durs, voices, end_at, total, wav, beats)
    nfr = int(total * FPS)
    dst = os.path.join(OUT, 'out.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', os.environ.get('X264_PRESET', 'veryfast'),
           '-crf', '20', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100',
           '-shortest', '-movflags', '+faststart', dst]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    qc_at = sorted(set([0] + [int(nfr * k / 11) for k in range(1, 12)]))
    qc = []
    for f in range(nfr):
        im = frame(f / FPS)
        p.stdin.write(im.tobytes())
        if f in qc_at:
            qc.append(im.resize((270, 480)))
        if f % 300 == 0:
            print(f'frame {f}/{nfr}', flush=True)
    p.stdin.close()
    if p.wait() != 0:
        sys.exit('ffmpeg loi')
    sheet = Image.new('RGB', (270 * 6, 480 * 2))
    for k, q in enumerate(qc[:12]):
        sheet.paste(q, ((k % 6) * 270, (k // 6) * 480))
    sheet.save(os.path.join(OUT, 'qc.jpg'), quality=85)
    print(f'ok {total:.1f} {nfr} frames', flush=True)


def _load_plugin():
    """spec có "plugin": "<đường dẫn .py>" → nạp file đó (vd hsba/editor/hsba.py) để thêm bối cảnh,
    nhân vật, vật chứng, động tác. Không có plugin thì máy chạy y như cũ."""
    s = os.environ.get('SPEC_JSON', '')
    try:
        raw = open(s, encoding='utf-8').read() if s and os.path.exists(s) else s
        sp = json.loads(raw) if raw else {}
        if isinstance(sp, str):
            sp = json.loads(sp)
    except Exception:
        return
    pl = sp.get('plugin') if isinstance(sp, dict) else None
    if pl:
        import importlib.util
        spec_ = importlib.util.spec_from_file_location('noir_plugin', pl)
        mod = importlib.util.module_from_spec(spec_)
        spec_.loader.exec_module(mod)


if __name__ == '__main__':
    _load_plugin()
    main()

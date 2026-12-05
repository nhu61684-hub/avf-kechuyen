#!/usr/bin/env python3
"""Liên Thiên – Xuyên không (máy dựng viết lại 05/12/2026, Pillow + numpy, toàn màn hình 9:16).

Giữ đúng giao diện các tập đã đăng: làng quê vẽ phẳng sáng (trời, mây, chim, nhà tranh, hàng rào, cỏ),
nhân vật chibi có bảng tên, nhãn "LIÊN THIÊN · <tác phẩm> (Tập n)" trên trái, cảnh vũ trụ tím khi nói
chuyện thời hiện đại, cảnh giấy chữ đánh máy, mưa / mây đen, phụ đề trắng viền, màn CÒN TIẾP.

Dùng:
  KB=lt/kb/t07.json VOICE_JSON=<đường dẫn | chuỗi JSON từ W87> python3 lt/lt.py  → out/out.mp4, out/qc.jpg
  Soát khung không cần giọng: DRY=1 FRAMES_AT="0.5,10,30" KB=… python3 lt/lt.py → out/at_*.png
Kịch bản (KB): {work, ep, hook_text, shots:[{say, bg, o:{…}, cast:[…], cam:[…], paper:{…}}]}
  – mỗi shot = 1 câu đọc (W87 trả sents: chỉ số câu của từng cụm). Phụ đề = từng cụm W87.
VOICE_JSON: {voice_urls, pauses, texts, sents} (W87). Không ghi địa chỉ máy chủ vào repo.
"""
import json, math, os, random, re, subprocess, sys, urllib.request, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, 'fonts')
OUT = os.environ.get('OUT_DIR', 'out')
WORK = os.environ.get('WORK_DIR', 'work')
SS = 2  # vẽ gấp đôi rồi thu nhỏ cho mịn

OL = (44, 32, 26)          # nét viền
SKIN = (248, 218, 192)
BLUSH = (240, 160, 160)
SKY = (207, 228, 238)
CLOUD_OL = (150, 176, 196)
GROUND = (226, 201, 154)
GRASS = (96, 168, 74)
GRASS_D = (62, 132, 58)
HILL = (168, 207, 142)
WALL = (239, 225, 190)
ROOF = (208, 162, 92)
ROOF_D = (176, 128, 70)
WOOD = (110, 74, 44)
BEAM = (90, 58, 36)
WIN = (152, 196, 222)
FENCE = (224, 192, 132)
TAGBG = (248, 235, 202)
TAGOL = (96, 66, 40)
TAGTX = (64, 42, 30)
PAPER = (243, 229, 197)
INK = (52, 34, 24)
RED = (196, 62, 48)
GREEN = (58, 128, 60)


def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


def mono(size):
    for p in (os.path.join(FD, 'LiberationMono-Bold.ttf'),
              '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf',
              '/usr/share/fonts/truetype/liberation2/LiberationMono-Bold.ttf'):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return F('FiraSans-Bold.ttf', size)


def ease(k):
    k = max(0.0, min(1.0, k))
    return k * k * (3 - 2 * k)


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def dim(c, k):
    return tuple(int(v * k) for v in c[:3])


# ------------------------------------------------------------------ bộ đệm hình nhỏ
_cache = {}


def sprite(key, w, h, fn):
    """Vẽ fn(d, s) trên nền trong suốt gấp SS lần rồi thu nhỏ; s(x) đổi toạ độ."""
    if key in _cache:
        return _cache[key]
    im = Image.new('RGBA', (int(w * SS), int(h * SS)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fn(d, lambda v: v * SS)
    im = im.resize((int(w), int(h)), Image.LANCZOS)
    if len(_cache) > 4000:
        _cache.clear()
    _cache[key] = im
    return im


def pt(s, *xy):
    return [s(v) for v in xy]


def ell(d, s, cx, cy, rx, ry, fill, ol=OL, w=4):
    d.ellipse(pt(s, cx - rx, cy - ry, cx + rx, cy + ry), fill=fill, outline=ol, width=int(s(w)) if ol else 0)


def thick(d, s, a, b, w, col, ol=OL, ow=3.5):
    if ol:
        d.line(pt(s, *a, *b), fill=ol, width=int(s(w + 2 * ow)))
        for p in (a, b):
            r = (w + 2 * ow) / 2
            d.ellipse(pt(s, p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=ol)
    d.line(pt(s, *a, *b), fill=col, width=int(s(w)))
    for p in (a, b):
        r = w / 2
        d.ellipse(pt(s, p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col)


# ------------------------------------------------------------------ nhân vật chibi
LOOK = {
    'lao': dict(hair=(214, 214, 212), hairol=(120, 120, 118), shirt=(128, 113, 94), pants=(214, 204, 184), beard=True, style='bald'),
    'giao': dict(hair=(36, 30, 30), shirt=(236, 231, 220), pants=(78, 80, 92), glasses=True, style='bowl'),
    'binh': dict(hair=(32, 32, 36), shirt=(44, 44, 50), pants=(36, 36, 40), style='beanie', stubble=True),
    'con': dict(hair=(36, 30, 30), shirt=(86, 66, 52), pants=(50, 42, 36), style='short'),
    'dan': dict(hair=(36, 30, 30), shirt=(108, 136, 92), pants=(212, 200, 176), style='non'),
    'dan2': dict(hair=(36, 30, 30), shirt=(150, 96, 70), pants=(70, 60, 52), style='short'),
}
TAGS = {'lao': 'LÃO HẠC (TÔI)', 'giao': 'ÔNG GIÁO', 'binh': 'BINH TƯ', 'con': 'CON TRAI LÃO'}


def pose(act, u, seed=0):
    """Trả về các khớp (toạ độ cục bộ, chân ở (0,0), đơn vị ~ 1 = 1 px ở tỉ lệ 1)."""
    ph = u + seed * 0.37
    bob = 2.5 * math.sin(ph * 2.4)
    J = dict(dy=bob, hl=(-62, -150), hr=(62, -150), el=(-58, -190), er=(58, -190),
             fl=(-22, 0), fr=(22, 0), kl=(-20, -36), kr=(20, -36), lean=0.0, dx=0.0, mouth=0)
    sw = 4 * math.sin(ph * 1.7)
    J['hl'] = (-62 - sw * 0.3, -150 + sw); J['hr'] = (62 + sw * 0.3, -150 - sw)
    if act in ('walk', 'run'):
        f = 2.2 if act == 'walk' else 3.6
        s = math.sin(ph * f * math.pi)
        J['dy'] = -abs(s) * (5 if act == 'walk' else 10)
        J['fl'] = (-20 + 16 * s, -max(0, 10 * s)); J['fr'] = (20 - 16 * s, -max(0, -10 * s))
        J['hl'] = (-60 - 12 * s, -150 - 10 * s); J['hr'] = (60 + 12 * s, -150 + 10 * s)
    elif act == 'talk':
        g = math.sin(ph * 3.1)
        J['er'] = (78, -200); J['hr'] = (104 + 8 * g, -200 - 22 * (0.5 + 0.5 * g))
        J['mouth'] = 1 if int(ph * 7) % 2 == 0 else 0
    elif act == 'point':
        J['er'] = (100, -218); J['hr'] = (150, -230 + 3 * math.sin(ph * 2))
    elif act == 'wave':
        g = math.sin(ph * 6)
        J['er'] = (80, -235); J['hr'] = (98 + 14 * g, -290)
    elif act == 'cheer':
        g = math.sin(ph * 5)
        J['el'] = (-78, -240); J['hl'] = (-96, -296 - 6 * g); J['er'] = (78, -240); J['hr'] = (96, -296 + 6 * g)
        J['dy'] = -abs(math.sin(ph * 4)) * 10
    elif act == 'dig':
        c = (ph % 1.3) / 1.3
        k = math.sin(c * math.pi * 2)
        J['hl'] = (40, -230 + 70 * k); J['hr'] = (70, -215 + 70 * k)
        J['el'] = (-20, -205 + 30 * k); J['er'] = (78, -195 + 30 * k)
        J['lean'] = 0.06 * (1 - k)
        J['tool'] = k
    elif act == 'pull':
        c = (ph % 1.6) / 1.6
        k = 0.5 - 0.5 * math.cos(c * 2 * math.pi)
        J['dy'] = 34 * (1 - k)
        J['hl'] = (-50, -80 - 110 * k); J['hr'] = (50, -80 - 110 * k)
        J['el'] = (-74, -170 + 20 * (1 - k)); J['er'] = (74, -170 + 20 * (1 - k))
        J['fl'] = (-34, 0); J['fr'] = (34, 0)
        J['pullk'] = k
    elif act == 'carry':
        J['el'] = (-60, -175); J['hl'] = (-38, -150); J['er'] = (60, -175); J['hr'] = (38, -150)
    elif act == 'tie':
        c = (ph % 1.4) / 1.4
        k = math.sin(c * 2 * math.pi)
        J['el'] = (-50, -250); J['hl'] = (-20, -300 + 30 * k); J['er'] = (50, -245); J['hr'] = (30, -250 - 30 * k)
    elif act == 'sit':
        J['dy'] = 70; J['fl'] = (-50, -70); J['fr'] = (50, -70); J['kl'] = (-60, -80); J['kr'] = (60, -80)
        J['hl'] = (-40, -170); J['hr'] = (40, -170)
    elif act == 'jump':
        k = max(0.0, 1 - u / 0.6)
        J['dy'] = -40 * math.sin(min(1, u / 0.6) * math.pi) * (u < 0.6)
        J['el'] = (-80, -230); J['hl'] = (-96, -270 + 20 * (1 - k)); J['er'] = (80, -230); J['hr'] = (96, -270 + 20 * (1 - k))
    elif act == 'ganh':
        s = math.sin(ph * 2.2 * math.pi)
        J['dy'] = -abs(s) * 5
        J['fl'] = (-20 + 14 * s, -max(0, 9 * s)); J['fr'] = (20 - 14 * s, -max(0, -9 * s))
        J['el'] = (64, -255); J['hr'] = (40, -262); J['er'] = (50, -260)
    return J


def draw_char(d, s, who, expr, J, item=None, blink=False, ox=150, oy=470):
    L = LOOK.get(who, LOOK['dan'])
    dy = J['dy']
    sitting = J.get('dy', 0) >= 60

    def P(x, y):
        return (ox + x + J.get('lean', 0) * (-y) * 0.5, oy + y + (dy if y < -40 else 0))
    # chân
    if not sitting:
        for side in ('l', 'r'):
            fx, fy = J['f' + side]
            hip = P(-18 if side == 'l' else 18, -66)
            foot = (ox + fx, oy + fy)
            d.line(pt(s, *hip, *foot), fill=OL, width=int(s(7)))
            sx = -1 if side == 'l' else 1
            d.pieslice(pt(s, foot[0] - 16 + sx * 4, foot[1] - 10, foot[0] + 16 + sx * 4, foot[1] + 8), 180, 360, fill=(110, 70, 44), outline=OL, width=int(s(3)))
    else:
        d.rounded_rectangle(pt(s, ox - 70, oy - 2, ox + 70, oy + 24), radius=int(s(12)), fill=L['pants'], outline=OL, width=int(s(4)))
    # quần
    hy = -66
    d.rounded_rectangle(pt(s, *P(-44, -128), *P(44, hy + 4)), radius=int(s(6)), fill=L['pants'], outline=OL, width=int(s(4)))
    if not sitting:
        d.line(pt(s, *P(0, -100), *P(0, hy + 2)), fill=OL, width=int(s(3)))
    # tay sau (trái)
    sh_l, sh_r = P(-52, -222), P(52, -222)
    el = P(*J['el']); hl = P(*J['hl']); er = P(*J['er']); hr = P(*J['hr'])
    # vật cầm sau lưng (gánh)
    if item == 'ganh':
        bar_y = sh_r[1] - 12
        d.line(pt(s, sh_r[0] - 130, bar_y + 10, sh_r[0] + 150, bar_y - 6), fill=(190, 150, 90), width=int(s(10)))
        for bx, by in ((sh_r[0] - 120, bar_y + 9), (sh_r[0] + 138, bar_y - 5)):
            d.line(pt(s, bx, by, bx - 22, by + 110), fill=(110, 80, 50), width=int(s(3)))
            d.line(pt(s, bx, by, bx + 22, by + 110), fill=(110, 80, 50), width=int(s(3)))
            for k in range(4):
                ell(d, s, bx - 22 + k * 15, by + 104, 13, 12, (100, 168, 76), w=3)
            d.polygon(pt(s, bx - 34, by + 110, bx + 34, by + 110, bx + 24, by + 152, bx - 24, by + 152), fill=(200, 158, 96), outline=OL, width=int(s(4)))
    thick(d, s, sh_l, el, 20, L['shirt']); thick(d, s, el, hl, 18, L['shirt'])
    # thân áo
    body = [P(-62, -205), P(-56, -118), P(56, -118), P(62, -205)]
    d.rounded_rectangle(pt(s, *P(-62, -238), *P(62, -118)), radius=int(s(26)), fill=L['shirt'], outline=OL, width=int(s(4)))
    thick(d, s, sh_r, er, 20, L['shirt']); thick(d, s, er, hr, 18, L['shirt'])
    for h in (hl, hr):
        ell(d, s, h[0], h[1], 12, 12, SKIN, w=3.5)
    if J.get('pullk') is not None:
        for h in (hl, hr):
            for a in (-1, 0, 1):
                ell(d, s, h[0] + a * 9, h[1] - 22 - 6 * (a == 0), 9, 14, (100, 170, 76), w=2.5)
    # đồ cầm tay
    if item:
        draw_item(d, s, item, hl, hr, J)
    # đầu
    hcx, hcy = P(0, -318)
    R = 76
    st = L['style']
    if st == 'non':
        pass
    ell(d, s, hcx, hcy, R, R * 0.96, SKIN, w=4.5)
    if st == 'bald':
        d.chord(pt(s, hcx - R + 2, hcy - R * 0.94, hcx + R - 2, hcy + R * 0.5), 178, 362, fill=L['hair'], outline=L['hairol'], width=int(s(3)))
        d.arc(pt(s, hcx - R, hcy - R * 0.96, hcx + R, hcy + R * 0.96), 180, 360, fill=OL, width=int(s(4.5)))
    elif st in ('bowl', 'short'):
        d.chord(pt(s, hcx - R - 2, hcy - R - 2, hcx + R + 2, hcy + R * 0.55), 172, 368, fill=L['hair'], outline=OL, width=int(s(4)))
        if st == 'short':
            d.polygon(pt(s, hcx - 30, hcy - 52, hcx - 8, hcy - 30, hcx + 14, hcy - 54), fill=L['hair'])
    elif st == 'beanie':
        d.chord(pt(s, hcx - R - 4, hcy - R - 6, hcx + R + 4, hcy + R * 0.45), 170, 370, fill=L['hair'], outline=OL, width=int(s(4)))
        d.rectangle(pt(s, hcx - R + 2, hcy - 22, hcx + R - 2, hcy - 8), fill=dim(L['hair'], 1.6))
    # mặt
    ex = 26
    ey = hcy + 4
    if blink and expr not in ('vui',):
        for sx in (-1, 1):
            d.line(pt(s, hcx + sx * ex - 10, ey, hcx + sx * ex + 10, ey), fill=OL, width=int(s(4)))
    elif expr == 'vui':
        for sx in (-1, 1):
            d.arc(pt(s, hcx + sx * ex - 12, ey - 8, hcx + sx * ex + 12, ey + 12), 200, 340, fill=OL, width=int(s(5)))
    else:
        big = 15 if expr in ('ngac', 'so') else 13
        for sx in (-1, 1):
            ell(d, s, hcx + sx * ex, ey, big, big, (255, 255, 255), w=3.5)
            ell(d, s, hcx + sx * ex + 1, ey + 1, 7, 7, (24, 20, 20), ol=None)
            ell(d, s, hcx + sx * ex + 3, ey - 3, 2.5, 2.5, (255, 255, 255), ol=None)
    if expr in ('gian', 'quyet'):
        for sx in (-1, 1):
            d.line(pt(s, hcx + sx * (ex + 14), ey - 26, hcx + sx * (ex - 10), ey - 16), fill=OL, width=int(s(6)))
    if expr in ('lo', 'buon', 'so'):
        for sx in (-1, 1):
            d.line(pt(s, hcx + sx * (ex - 12), ey - 26, hcx + sx * (ex + 12), ey - 20), fill=OL, width=int(s(4)))
    if L.get('glasses'):
        for sx in (-1, 1):
            d.ellipse(pt(s, hcx + sx * ex - 20, ey - 19, hcx + sx * ex + 20, ey + 19), outline=OL, width=int(s(4)))
        d.line(pt(s, hcx - 6, ey - 2, hcx + 6, ey - 2), fill=OL, width=int(s(3)))
    for sx in (-1, 1):
        ell(d, s, hcx + sx * 46, ey + 26, 13, 8, BLUSH, ol=None)
    my = hcy + 46
    if L.get('beard'):
        d.chord(pt(s, hcx - 22, my - 14, hcx + 22, my + 22), 0, 180, fill=(250, 250, 248), outline=(150, 150, 150), width=int(s(2)))
    if L.get('stubble'):
        for k in range(-3, 4):
            ell(d, s, hcx + k * 8, my + 14 + (k % 2) * 4, 1.6, 1.6, (90, 80, 76), ol=None)
    if expr in ('ngac', 'so') or J.get('mouth'):
        ell(d, s, hcx, my, 8, 10 if expr in ('ngac', 'so') else 7, (190, 70, 70), w=3)
    elif expr in ('buon', 'lo', 'gian'):
        d.arc(pt(s, hcx - 12, my, hcx + 12, my + 14), 200, 340, fill=OL, width=int(s(4)))
    elif expr == 'vui':
        d.chord(pt(s, hcx - 14, my - 10, hcx + 14, my + 12), 0, 180, fill=(190, 70, 70), outline=OL, width=int(s(3)))
    else:
        d.arc(pt(s, hcx - 12, my - 10, hcx + 12, my + 6), 20, 160, fill=OL, width=int(s(4)))
    if expr == 'lo':
        d.polygon(pt(s, hcx + 60, ey - 30, hcx + 54, ey - 12, hcx + 66, ey - 12), fill=(120, 180, 230))
        ell(d, s, hcx + 60, ey - 10, 6, 6, (120, 180, 230), ol=None)
    if expr == 'buon':
        ell(d, s, hcx - ex - 4, ey + 22, 4, 7, (120, 180, 230), ol=None)
    if st == 'non':
        d.polygon(pt(s, hcx - 108, hcy - 34, hcx, hcy - 118, hcx + 108, hcy - 34), fill=(234, 214, 156), outline=OL)
        d.line(pt(s, hcx - 108, hcy - 34, hcx + 108, hcy - 34), fill=OL, width=int(s(4)))
        d.line(pt(s, hcx - 108, hcy - 34, hcx, hcy - 118, hcx + 108, hcy - 34), fill=OL, width=int(s(4)))


def draw_item(d, s, item, hl, hr, J):
    if item == 'ro':
        cx, cy = (hl[0] + hr[0]) / 2, hl[1] + 30
        for k in range(5):
            ell(d, s, cx - 36 + k * 18, cy - 14 - (k % 2) * 6, 14, 13, (100, 170, 76), w=3)
        d.polygon(pt(s, cx - 50, cy - 8, cx + 50, cy - 8, cx + 38, cy + 34, cx - 38, cy + 34), fill=(202, 160, 98), outline=OL, width=int(s(4)))
        d.line(pt(s, cx - 44, cy + 10, cx + 44, cy + 10), fill=(150, 110, 60), width=int(s(3)))
    elif item == 'thu':
        x, y = hr[0] + 6, hr[1] + 2
        d.polygon(pt(s, x - 22, y - 14, x + 26, y - 18, x + 28, y + 16, x - 20, y + 20), fill=(250, 246, 236), outline=OL, width=int(s(3)))
        d.line(pt(s, x - 22, y - 14, x + 2, y + 4, x + 26, y - 18), fill=OL, width=int(s(3)))
    elif item == 'tien':
        x, y = hr[0] + 10, hr[1] - 6
        for k in range(3):
            ell(d, s, x + k * 4, y - k * 8, 14, 6, (226, 180, 60), w=3)
    elif item == 'ong':
        x, y = hl[0] - 2, hl[1]
        d.rounded_rectangle(pt(s, x - 16, y - 50, x + 16, y + 24), radius=int(s(6)), fill=(150, 190, 90), outline=OL, width=int(s(3.5)))
        d.line(pt(s, x - 16, y - 14, x + 16, y - 14), fill=OL, width=int(s(3)))
    elif item == 'coc':
        x, y = hr[0], hr[1]
        d.rounded_rectangle(pt(s, x - 7, y - 120, x + 7, y + 40), radius=int(s(4)), fill=(190, 170, 100), outline=OL, width=int(s(3)))
    elif item == 'day':
        x, y = (hl[0] + hr[0]) / 2, min(hl[1], hr[1]) - 6
        d.line(pt(s, hl[0], hl[1], x, y - 40, hr[0], hr[1]), fill=(170, 130, 80), width=int(s(6)))
        d.line(pt(s, hr[0], hr[1], hr[0] + 60, hr[1] + 220), fill=(170, 130, 80), width=int(s(6)))
    elif item == 'cuoc':
        k = J.get('tool', 0)
        a = (hl[0] + hr[0]) / 2, (hl[1] + hr[1]) / 2
        tip = (a[0] + 70, a[1] + 40 + 50 * k)
        d.line(pt(s, a[0] - 40, a[1] - 30 * (1 - k), tip[0], tip[1]), fill=(160, 120, 70), width=int(s(9)))
        d.polygon(pt(s, tip[0] - 4, tip[1] - 6, tip[0] + 30, tip[1] + 2, tip[0] + 4, tip[1] + 22), fill=(130, 130, 136), outline=OL, width=int(s(3)))
    elif item == 'am':
        x, y = hr[0] + 18, hr[1] + 20
        ell(d, s, x, y, 30, 24, (90, 96, 104), w=3.5)
        d.line(pt(s, x + 28, y - 6, x + 50, y - 22), fill=OL, width=int(s(6)))


def char_sprite(who, expr, act, u, item=None, seed=0):
    J = pose(act, u, seed)
    q = (round(J['dy']), tuple(round(v / 3) for k in ('hl', 'hr', 'el', 'er', 'fl', 'fr') for v in J[k]),
         round(J.get('lean', 0) * 50), J.get('mouth', 0), round(J.get('tool', 0) * 6), round(J.get('pullk', -1) * 8))
    blink = (int((u + seed * 1.3) * 10) % 37) == 0
    key = ('c', who, expr, act, item, q, blink)
    return sprite(key, 300, 540, lambda d, s: draw_char(d, s, who, expr, J, item, blink))


def dog_sprite(act, u, seed=0):
    ph = u * (2.4 if act == 'walk' else 1.0)
    wag = math.sin(u * (14 if act != 'nam' else 5))
    step = math.sin(ph * math.pi * 2) if act == 'walk' else 0
    q = (act, round(wag * 4), round(step * 4))

    def fn(d, s):
        bx, by = 90, 92
        if act == 'nam':
            ell(d, s, bx, by + 6, 52, 22, (226, 160, 70), w=3.5)
            ell(d, s, bx + 50, by - 8, 26, 22, (226, 160, 70), w=3.5)
            d.polygon(pt(s, bx + 40, by - 24, bx + 48, by - 44, bx + 58, by - 26), fill=(196, 126, 54), outline=OL)
            ell(d, s, bx + 58, by - 10, 4, 4, OL, ol=None)
            d.line(pt(s, bx - 50, by + 4, bx - 74, by - 4 + 6 * wag), fill=(226, 160, 70), width=int(s(8)))
            return
        for k, lx in enumerate((bx - 30, bx - 18, bx + 22, bx + 34)):
            sg = step if k % 2 == 0 else -step
            d.line(pt(s, lx, by + 10, lx + 8 * sg, by + 40), fill=OL, width=int(s(9)))
            d.line(pt(s, lx, by + 10, lx + 8 * sg, by + 40), fill=(226, 160, 70), width=int(s(5)))
        d.line(pt(s, bx - 44, by - 6, bx - 70, by - 30 + 10 * wag), fill=OL, width=int(s(10)))
        d.line(pt(s, bx - 44, by - 6, bx - 70, by - 30 + 10 * wag), fill=(226, 160, 70), width=int(s(6)))
        ell(d, s, bx, by, 50, 24, (226, 160, 70), w=3.5)
        ell(d, s, bx + 44, by - 26, 24, 22, (226, 160, 70), w=3.5)
        d.polygon(pt(s, bx + 32, by - 42, bx + 38, by - 64, bx + 50, by - 44), fill=(196, 126, 54), outline=OL)
        ell(d, s, bx + 66, by - 22, 9, 7, (226, 160, 70), w=3)
        ell(d, s, bx + 74, by - 24, 3.5, 3.5, OL, ol=None)
        ell(d, s, bx + 50, by - 30, 4, 4, OL, ol=None)
    return sprite(('dog', q), 200, 150, fn)


def tag_sprite(text, scale):
    f = F('FiraSans-Bold.ttf', int(34 * scale * SS))
    tw = f.getlength(text) / SS
    w = max(390 * scale, tw + 60 * scale)
    h = 56 * scale

    def fn(d, s):
        d.line(pt(s, w / 2 - 14 * scale, 2, w / 2, 26 * scale, w / 2 + 14 * scale, 2), fill=OL, width=int(s(3 * scale + 0.5)))
        d.rounded_rectangle(pt(s, 2, 28 * scale, w - 2, 28 * scale + h), radius=int(s(9 * scale)), fill=TAGBG, outline=TAGOL, width=int(s(4 * scale)))
        d.text((s(w / 2), s(28 * scale + h / 2)), text, font=f, fill=TAGTX, anchor='mm')
    return sprite(('tag', text, round(scale, 2)), int(w + 4), int(h + 32 * scale), fn)


# ------------------------------------------------------------------ phông nền
def cloud(d, s, x, y, w, col=(255, 255, 255), ol=CLOUD_OL):
    ell(d, s, x, y, w / 2, w * 0.15, col, ol=ol, w=3)


def tuft(d, s, x, y, k, col=GRASS, sway=0.0):
    for j, a in enumerate((-0.35, 0.0, 0.3)):
        top = (x + j * 10 - 10 + 34 * math.sin(a) + sway, y - 40 - 10 * (j == 1))
        d.line(pt(s, x + j * 10 - 10, y, *top), fill=col, width=int(s(5 * k)))


def bg_key(sh, dark):
    o = sh.get('o', {})
    return (sh['bg'], json.dumps(o, sort_keys=True), round(dark, 2))


def make_bg(sh):
    """Phông tĩnh của 1 shot (đã thu nhỏ), kèm danh sách vật sống (life)."""
    bg = sh['bg']
    o = sh.get('o', {})
    night = o.get('dem', False)
    storm = o.get('u', False) or o.get('mua', 0) >= 2
    rnd = random.Random(hash(bg) % 9973 + len(json.dumps(o)))
    im = Image.new('RGB', (W * SS, H * SS), SKY)
    d = ImageDraw.Draw(im)
    s = lambda v: v * SS
    life = {'clouds': [], 'birds': 0, 'leaves': 0, 'tufts': [], 'smoke': None, 'lamp': None, 'puddles': [], 'bamboo': [], 'stars': []}
    if bg == 'vutru':
        d.rectangle([0, 0, s(W), s(H)], fill=(38, 26, 80))
        for _ in range(260):
            x, y = rnd.uniform(0, W), rnd.uniform(0, H)
            r = rnd.choice((1.2, 1.6, 2.2))
            ell(d, s, x, y, r, r, (230, 226, 255), ol=None)
        life['stars'] = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(0, 6)) for _ in range(40)]
        glow = Image.new('L', (W * SS, H * SS), 0)
        ImageDraw.Draw(glow).ellipse(pt(s, 60, 760, 1020, 1240), fill=255)
        glow = glow.filter(ImageFilter.GaussianBlur(s(6)))
        im = Image.composite(Image.new('RGB', im.size, (92, 58, 150)), im, glow)
        im = im.resize((W, H), Image.LANCZOS)
        return im, life, 1240
    if bg == 'giay':
        d.rectangle([0, 0, s(W), s(H)], fill=PAPER)
        for _ in range(900):
            x, y = rnd.uniform(0, W), rnd.uniform(0, H)
            d.line(pt(s, x, y, x, y + rnd.uniform(6, 30)), fill=(236, 220, 186), width=int(s(1)))
        im = im.resize((W, H), Image.LANCZOS)
        return im, life, 1500
    if bg == 'nha':
        wall = (152, 140, 128) if night else (232, 212, 166)
        floor = (124, 108, 94) if night else (182, 154, 110)
        d.rectangle([0, 0, s(W), s(H)], fill=wall)
        for x in (130, 533, 936):
            d.rectangle(pt(s, x - 10, 0, x + 10, 500), fill=BEAM)
        d.rectangle(pt(s, 0, 120, W, 146), fill=BEAM)
        d.rectangle(pt(s, 0, 0, W, 10), fill=BEAM)
        wx = 690 if not o.get('flip') else 220
        d.rectangle(pt(s, wx, 622, wx + 170, 770), fill=(36, 52, 110) if night else WIN, outline=OL, width=int(s(5)))
        d.line(pt(s, wx + 85, 622, wx + 85, 770), fill=OL, width=int(s(5)))
        d.line(pt(s, wx, 696, wx + 170, 696), fill=OL, width=int(s(5)))
        d.rectangle(pt(s, 0, 1024, W, H), fill=floor)
        d.line(pt(s, 0, 1024, W, 1024), fill=OL, width=int(s(3)))
        bx = 40 if not o.get('flip') else 640
        d.rectangle(pt(s, bx, 945, bx + 405, 1002), fill=(214, 184, 116) if not night else (150, 132, 104), outline=OL, width=int(s(4)))
        for yy in (964, 982):
            d.line(pt(s, bx + 6, yy, bx + 399, yy), fill=(170, 138, 80), width=int(s(2)))
        for lx in (bx + 22, bx + 380):
            d.rectangle(pt(s, lx, 1002, lx + 8, 1080), fill=OL)
        d.rectangle(pt(s, 0, 1104, 20, H), fill=BEAM, outline=OL)
        d.rectangle(pt(s, W - 20, 1104, W, H), fill=BEAM, outline=OL)
        d.line(pt(s, 20, 1356, W - 20, 1356), fill=OL, width=int(s(3)))
        for x in range(30, W, 134):
            d.line(pt(s, x, 1400, x + 90, 1400), fill=dim(floor, 0.86), width=int(s(5)))
        lx = 980 if not o.get('flip') else 100
        d.polygon(pt(s, lx - 26, 930, lx + 26, 930, lx + 34, 1034, lx - 34, 1034), fill=(150, 96, 56), outline=OL, width=int(s(4)))
        ell(d, s, lx, 926, 28, 12, (176, 120, 70), w=4)
        life['lamp'] = (lx, 900)
        life['smoke'] = (lx, 880, 'lamp')
        if o.get('bep'):
            kx = 300 if not o.get('flip') else 760
            for k in range(3):
                d.polygon(pt(s, kx - 70 + k * 50, 1180, kx - 50 + k * 50, 1120, kx - 30 + k * 50, 1180), fill=(130, 110, 96), outline=OL)
            d.ellipse(pt(s, kx - 60, 1160, kx + 60, 1196), fill=(60, 50, 46), outline=OL, width=int(s(3)))
            ell(d, s, kx, 1092, 52, 40, (88, 94, 104), w=4)
            d.line(pt(s, kx + 50, 1084, kx + 84, 1060), fill=OL, width=int(s(8)))
            d.arc(pt(s, kx - 40, 1030, kx + 40, 1100), 200, 340, fill=OL, width=int(s(5)))
            life['kettle'] = (kx, 1050)
        if o.get('giuong'):
            gx = 120
            d.rectangle(pt(s, gx, 1150, gx + 420, 1190), fill=(176, 130, 80), outline=OL, width=int(s(4)))
            for lx2 in (gx + 10, gx + 395):
                d.rectangle(pt(s, lx2, 1190, lx2 + 16, 1260), fill=(150, 104, 60), outline=OL, width=int(s(3)))
        im = im.resize((W, H), Image.LANCZOS)
        return im, life, 1260
    # ---- ngoài trời
    if night:
        sky_top, sky_bot = (30, 40, 84), (56, 66, 112)
    elif storm:
        sky_top, sky_bot = (120, 132, 150), (168, 180, 192)
    elif o.get('chieu'):
        sky_top, sky_bot = (236, 196, 150), (246, 222, 182)
    else:
        sky_top, sky_bot = SKY, (222, 238, 244)
    for y in range(0, H * SS, 8):
        k = y / (H * SS)
        d.rectangle([0, y, W * SS, y + 8], fill=mix(sky_top, sky_bot, k))
    if night and not o.get('mua'):
        ell(d, s, 930, 620, 48, 48, (240, 236, 214), w=3)
    if night and o.get('mua'):
        ell(d, s, 930, 620, 48, 48, (196, 194, 186), w=3)
    horizon = 1010 if bg != 'duong' else 978
    hill = HILL if not (night or storm) else ((60, 92, 82) if night else (120, 160, 120))
    d.ellipse(pt(s, -300, horizon - 170, 600, horizon + 300), fill=hill)
    d.ellipse(pt(s, 380, horizon - 200, 1500, horizon + 300), fill=dim(hill, 0.96))
    gcol = GROUND if bg == 'lang' else (154, 196, 112)
    if night:
        gcol = dim(gcol, 0.55) if bg != 'duong' else (96, 120, 92)
    elif storm:
        gcol = dim(gcol, 0.78)
    if bg == 'duong':
        gcol = (98, 140, 92) if not night else (82, 110, 80)
    d.rectangle(pt(s, 0, horizon, W, H), fill=gcol)
    d.line(pt(s, 0, horizon, W, horizon), fill=OL, width=int(s(3)))
    flip = o.get('flip', False)
    if bg == 'lang':
        hx = 0 if not flip else 660
        if o.get('nha', True):
            wallc = WALL if not night else (150, 140, 120)
            d.rectangle(pt(s, hx - 40, 812, hx + 360, horizon), fill=wallc, outline=OL, width=int(s(4)))
            d.polygon(pt(s, hx - 60, 818, hx + 154, 656, hx + 410, 818), fill=ROOF if not night else (130, 100, 60), outline=OL)
            d.line(pt(s, hx - 60, 818, hx + 154, 656, hx + 410, 818), fill=OL, width=int(s(5)))
            d.line(pt(s, hx + 154, 678, hx + 370, 806), fill=ROOF_D, width=int(s(4)))
            d.rectangle(pt(s, hx + 110, 886, hx + 198, horizon), fill=WOOD, outline=OL, width=int(s(4)))
            d.rectangle(pt(s, hx - 40, 850, hx + 54, 906), fill=WIN if not night else (230, 190, 100), outline=OL, width=int(s(4)))
            life['smoke'] = (hx + 260, 690, 'roof')
        fx0 = 380 if not flip else 0
        fx1 = W if not flip else 660
        if o.get('rao', True):
            for x in range(fx0, fx1, 56):
                d.polygon(pt(s, x, 1010, x, 940, x + 18, 920, x + 36, 940, x + 36, 1010), fill=FENCE if not night else (140, 120, 90), outline=OL)
                d.line(pt(s, x, 1010, x, 940, x + 18, 920, x + 36, 940, x + 36, 1010), fill=OL, width=int(s(4)))
            d.rectangle(pt(s, fx0 - 6, 962, fx1, 974), fill=FENCE if not night else (140, 120, 90), outline=OL, width=int(s(3)))
        life['bamboo'] = [(990 if not flip else 90, 1000, 1.0)]
        if o.get('ao'):
            ax = 640 if not flip else 60
            d.ellipse(pt(s, ax, 1520, ax + 420, 1690), fill=(120, 170, 196), outline=OL, width=int(s(4)))
            life['pond'] = (ax + 210, 1605)
    if bg == 'vuon':
        if o.get('rao', True):
            for x in range(-20, W, 56):
                d.polygon(pt(s, x, 1010, x, 948, x + 18, 930, x + 36, 948, x + 36, 1010), fill=FENCE if not night else (130, 112, 86), outline=OL)
            d.rectangle(pt(s, 0, 968, W, 978), fill=FENCE if not night else (130, 112, 86), outline=OL, width=int(s(3)))
        soil = (156, 116, 76) if not night else (96, 72, 50)
        rows = [1080, 1210, 1360, 1530, 1720]
        for i, ry in enumerate(rows):
            if bg == 'vuon' and o.get('trong') and i in o.get('trong'):
                pass
            persp = 1 + (ry - 1000) / 900
            x0, x1 = 60 - 40 * persp, W - 60 + 40 * persp
            hh = 30 * persp
            d.rounded_rectangle(pt(s, x0, ry - hh, x1, ry + hh), radius=int(s(hh)), fill=soil, outline=OL, width=int(s(3)))
            if o.get('rom'):
                for k in range(int((x1 - x0) / 14)):
                    xx = x0 + 10 + k * 14
                    d.line(pt(s, xx, ry - hh * 0.6, xx + 10, ry - hh * 0.2), fill=(226, 196, 110), width=int(s(3)))
            if o.get('ranh'):
                d.rectangle(pt(s, x0 + 10, ry + hh + 6 * persp, x1 - 10, ry + hh + 18 * persp), fill=(120, 168, 200) if not night else (70, 96, 130))
            empty = set(o.get('trong', []))
            if i not in empty:
                n = int(6 + 2 * persp)
                for k in range(n):
                    xx = x0 + (x1 - x0) * (k + 0.5) / n
                    r = 15 * persp
                    leaf = (104, 172, 78) if not (night or storm) else (74, 130, 64)
                    if o.get('dap') and (k + i) % 3 == 0:
                        d.ellipse(pt(s, xx - r * 1.4, ry - r * 0.4, xx + r * 1.4, ry + r * 0.3), fill=dim(leaf, 0.8), outline=OL, width=int(s(2.5)))
                        continue
                    for a in (-1, 0, 1):
                        ell(d, s, xx + a * r * 0.7, ry - hh * 0.6 - r * (0.6 + 0.25 * (a == 0)), r * 0.62, r * 0.8, leaf, w=2.5)
            if o.get('coc'):
                for k in range(0, 7):
                    xx = x0 + 40 + k * (x1 - x0 - 80) / 6
                    d.rectangle(pt(s, xx - 4 * persp, ry - hh - 60 * persp, xx + 4 * persp, ry), fill=(196, 174, 104), outline=OL, width=int(s(2)))
        if o.get('chuoi'):
            cx = 900 if not flip else 160
            if o['chuoi'] == 'gay':
                d.polygon(pt(s, cx - 20, 1010, cx + 18, 1010, cx + 10, 930, cx - 14, 930), fill=(140, 170, 90), outline=OL)
                d.polygon(pt(s, cx - 10, 940, cx - 380, 1140, cx - 370, 1170, cx + 6, 960), fill=(140, 170, 90), outline=OL)
                for k in range(3):
                    ell(d, s, cx - 400 - k * 30, 1170 + k * 14, 70, 22, (90, 160, 70), w=3)
            else:
                d.polygon(pt(s, cx - 20, 1010, cx + 18, 1010, cx + 10, 760, cx - 14, 760), fill=(140, 170, 90), outline=OL)
                life['banana'] = (cx, 760)
        life['bamboo'] = [(70 if not flip else 1000, 1000, 0.9)]
    if bg == 'duong':
        top_l, top_r = 470, 610
        d.polygon(pt(s, top_l, horizon, top_r, horizon, W + 160, 1640, -160, 1640), fill=(150, 138, 120) if night else (196, 176, 136), outline=OL)
        d.line(pt(s, top_l, horizon, -160, 1640), fill=OL, width=int(s(4)))
        d.line(pt(s, top_r, horizon, W + 160, 1640), fill=OL, width=int(s(4)))
        d.rectangle(pt(s, 0, 1640, W, H), fill=(150, 138, 120) if night else (196, 176, 136))
        life['bamboo'] = [(x, 1000 + (x % 3) * 20, 0.85 + (x % 5) * 0.06) for x in (20, 110, 200, 300, 760, 850, 940, 1040)]
    # đá, vết cỏ, tiền cảnh
    for _ in range(14):
        x, y = rnd.uniform(20, W - 20), rnd.uniform(horizon + 260, H - 40)
        if bg == 'vuon':
            break
        d.ellipse(pt(s, x - 24, y - 12, x + 24, y + 12), fill=(176, 166, 150) if not night else (110, 104, 96), outline=OL, width=int(s(3)))
    if bg in ('lang', 'duong'):
        d.line(pt(s, 0, 1360, W, 1360), fill=dim(gcol, 0.3), width=int(s(3)))
    im = im.resize((W, H), Image.LANCZOS)
    for _ in range(18 if bg != 'vuon' else 6):
        life['tufts'].append((rnd.uniform(10, W - 10), rnd.uniform(horizon + 30, H - 60), rnd.uniform(0.9, 1.4), rnd.uniform(0, 6)))
    life['tufts'].sort(key=lambda t: t[1])
    if not night:
        for k in range(5):
            life['clouds'].append((rnd.uniform(0, W), rnd.uniform(60, 640), rnd.uniform(160, 260), rnd.uniform(6, 14)))
        life['birds'] = 0 if (storm or o.get('mua')) else 4
    else:
        for k in range(5 if o.get('mua') or storm else 2):
            life['clouds'].append((rnd.uniform(0, W), rnd.uniform(40, 700), rnd.uniform(300, 520), rnd.uniform(4, 10)))
    if storm and not night:
        life['clouds'] += [(rnd.uniform(0, W), rnd.uniform(40, 520), rnd.uniform(360, 560), rnd.uniform(8, 16)) for _ in range(4)]
    life['leaves'] = 10 if o.get('gio') else (4 if bg in ('lang', 'vuon') else 2)
    life['fg'] = True
    life['night'] = night
    life['storm'] = storm
    if o.get('nuoc'):
        life['puddles'] = [(rnd.uniform(80, W - 80), rnd.uniform(horizon + 220, H - 200), rnd.uniform(90, 160)) for _ in range(5)]
    return im, life, 1270


def cloud_sprite(w, dark):
    col = (255, 255, 255) if dark == 0 else ((72, 82, 118) if dark == 2 else (138, 148, 164))
    ol = CLOUD_OL if dark == 0 else None
    h = w * 0.34

    def fn(d, s):
        ell(d, s, w / 2, h / 2, w / 2 - 3, h / 2 - 3, col, ol=ol, w=3)
    return sprite(('cl', int(w), dark), int(w), int(h), fn)


def bird_sprite(k):
    def fn(d, s):
        a = 8 if k else -6
        d.line(pt(s, 4, 14 + a * 0.3, 20, 14 - a, 36, 14 + a * 0.3), fill=(40, 40, 46), width=int(s(3.5)))
    return sprite(('bird', k), 40, 30, fn)


def bamboo_sprite(scale, bend, night):
    q = round(bend * 10)
    col = (76, 150, 66) if not night else (58, 110, 70)
    h = 420 * scale

    def fn(d, s):
        bx = 60
        for k, off in enumerate((0, 26, -22)):
            top = (bx + off + bend * 30 * (1 + k * 0.3), 20 + k * 30)
            d.line(pt(s, bx + off, h, *top), fill=col, width=int(s(9 * scale + 2)))
            for j in range(3):
                yy = h - (j + 1) * h / 4
                xx = bx + off + (top[0] - bx - off) * (h - yy) / h
                d.arc(pt(s, xx - 70 * scale + bend * 10, yy - 30 * scale, xx + 10, yy + 40 * scale), 190, 300, fill=col, width=int(s(9 * scale)))
                d.arc(pt(s, xx - 10, yy - 20 * scale, xx + 80 * scale + bend * 10, yy + 50 * scale), 240, 350, fill=col, width=int(s(9 * scale)))
    return sprite(('bb', round(scale, 2), q, night), int(200), int(h + 20), fn)


def tuft_sprite(k, sway, night, storm):
    col = GRASS if not night else (70, 120, 70)
    if storm:
        col = (80, 146, 70)
    q = round(sway)

    def fn(d, s):
        tuft(d, s, 30, 60, k, col, sway=q)
    return sprite(('tf', round(k, 1), q, night, storm), 70, 66, fn)


def fg_leaf(side, sway):
    q = round(sway * 2)

    def fn(d, s):
        if side == 0:
            d.polygon(pt(s, 0, 260, 40 + q, 40, 90, 260), fill=(76, 140, 66), outline=OL)
            d.polygon(pt(s, 30, 260, 150 + q, 90, 120, 260), fill=(62, 124, 58), outline=OL)
        else:
            d.polygon(pt(s, 160, 260, 110 + q, 30, 60, 260), fill=(76, 140, 66), outline=OL)
    return sprite(('fg', side, q), 170, 262, fn)


# ------------------------------------------------------------------ giấy (dòng chữ đánh máy + hình)
INKC = {'den': INK, 'do': RED, 'xanh': GREEN}


def icon(d, s, name, x, y, sc=1.0):
    if name == 'xu':
        ell(d, s, x, y, 46 * sc, 46 * sc, (226, 182, 56), w=5)
        d.rectangle(pt(s, x - 14 * sc, y - 14 * sc, x + 14 * sc, y + 14 * sc), outline=OL, width=int(s(5)))
    elif name == 'chongxu':
        for k in range(5):
            ell(d, s, x, y - k * 28 * sc, 38 * sc, 16 * sc, (226, 182, 56), w=4)
    elif name == 'ong':
        d.rounded_rectangle(pt(s, x - 40 * sc, y - 100 * sc, x + 40 * sc, y + 100 * sc), radius=int(s(16 * sc)), fill=(150, 190, 90), outline=OL, width=int(s(5)))
        d.line(pt(s, x - 40 * sc, y - 30 * sc, x + 40 * sc, y - 30 * sc), fill=OL, width=int(s(4)))
    elif name == 'thu':
        d.polygon(pt(s, x - 90 * sc, y - 50 * sc, x + 80 * sc, y - 70 * sc, x + 90 * sc, y + 50 * sc, x - 80 * sc, y + 70 * sc), fill=(250, 246, 236), outline=OL, width=int(s(6)))
        d.line(pt(s, x - 90 * sc, y - 50 * sc, x - 4 * sc, y + 10 * sc, x + 80 * sc, y - 70 * sc), fill=OL, width=int(s(5)))
    elif name == 'ganh':
        d.line(pt(s, x - 260 * sc, y - 110 * sc, x + 260 * sc, y - 110 * sc), fill=OL, width=int(s(22 * sc)))
        d.line(pt(s, x - 256 * sc, y - 110 * sc, x + 256 * sc, y - 110 * sc), fill=(200, 164, 96), width=int(s(14 * sc)))
        for bx in (x - 160 * sc, x + 160 * sc):
            d.line(pt(s, bx, y - 104 * sc, bx - 40 * sc, y + 40 * sc), fill=(110, 80, 50), width=int(s(4)))
            d.line(pt(s, bx, y - 104 * sc, bx + 40 * sc, y + 40 * sc), fill=(110, 80, 50), width=int(s(4)))
            for k in range(4):
                ell(d, s, bx - 45 * sc + k * 30 * sc, y + 30 * sc, 24 * sc, 30 * sc, (100, 168, 76), w=4)
            d.polygon(pt(s, bx - 66 * sc, y + 40 * sc, bx + 66 * sc, y + 40 * sc, bx + 52 * sc, y + 130 * sc, bx - 52 * sc, y + 130 * sc), fill=(200, 158, 96), outline=OL, width=int(s(5)))
    elif name == 'cho':
        ell(d, s, x, y, 90 * sc, 46 * sc, (226, 160, 70), w=5)
        ell(d, s, x + 80 * sc, y - 50 * sc, 46 * sc, 42 * sc, (226, 160, 70), w=5)
        ell(d, s, x + 96 * sc, y - 56 * sc, 6, 6, OL, ol=None)
        d.line(pt(s, x - 80 * sc, y - 10 * sc, x - 130 * sc, y - 60 * sc), fill=OL, width=int(s(12)))
    elif name == 'mua':
        ell(d, s, x, y - 40 * sc, 150 * sc, 60 * sc, (110, 120, 140), w=5)
        for k in range(7):
            xx = x - 120 * sc + k * 40 * sc
            d.line(pt(s, xx, y + 40 * sc, xx - 16 * sc, y + 120 * sc), fill=(90, 140, 200), width=int(s(6)))
    elif name == 'rau':
        for k in range(5):
            ell(d, s, x - 100 * sc + k * 50 * sc, y, 34 * sc, 44 * sc, (100, 170, 76), w=5)
        d.rounded_rectangle(pt(s, x - 150 * sc, y + 30 * sc, x + 150 * sc, y + 70 * sc), radius=int(s(18)), fill=(156, 116, 76), outline=OL, width=int(s(5)))
    elif name == 'gao':
        d.polygon(pt(s, x - 90 * sc, y + 90 * sc, x - 70 * sc, y - 60 * sc, x + 70 * sc, y - 60 * sc, x + 90 * sc, y + 90 * sc), fill=(232, 222, 196), outline=OL, width=int(s(6)))
        d.text((s(x), s(y + 20 * sc)), 'GẠO', font=F('FiraSans-Bold.ttf', int(s(44 * sc))), fill=INK, anchor='mm')
    elif name == 'mui_ten':
        d.line(pt(s, x - 40 * sc, y + 70 * sc, x + 40 * sc, y - 60 * sc), fill=RED, width=int(s(14)))
        d.polygon(pt(s, x + 60 * sc, y - 90 * sc, x + 10 * sc, y - 70 * sc, x + 52 * sc, y - 30 * sc), fill=RED)


def paper_overlay(paper, t_in):
    """Lớp chữ đánh máy (gõ dần) + hình minh hoạ, toạ độ màn hình."""
    lines = paper.get('lines', [])
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    total = sum(len(l[0]) for l in lines) or 1
    cps = max(18.0, total / 1.8)
    shown = int(t_in * cps)
    y = 700
    big = len(lines) <= 3 and max(len(l[0]) for l in lines) <= 16
    f = mono(66 if big else 52)
    step = 136 if big else 104
    if len(lines) > 3:
        y = 640
    for i, ln in enumerate(lines):
        txt, col = ln[0], INKC.get(ln[1] if len(ln) > 1 else 'den', INK)
        k = max(0, min(len(txt), shown))
        shown -= len(txt)
        d.text((100, y), txt[:k], font=f, fill=col, anchor='lm')
        mk = paper.get('marks', {}).get(str(i))
        if mk and k == len(txt):
            x = 100 + f.getlength(txt) + 40
            if mk == 'tick':
                d.line([(x, y), (x + 18, y + 22), (x + 52, y - 24)], fill=GREEN, width=9)
            else:
                d.line([(x, y - 22), (x + 42, y + 22)], fill=RED, width=9)
                d.line([(x, y + 22), (x + 42, y - 22)], fill=RED, width=9)
        y += step
    ics = paper.get('icons', [])
    if ics:
        def fn(dd, s):
            n = len(ics)
            for j, nm in enumerate(ics):
                cx = 540 if n == 1 else 300 + j * (480 / (n - 1))
                icon(dd, s, nm, cx, 150, 1.0 if n < 3 else 0.7)
        sp = sprite(('ic', tuple(ics)), W, 300, fn)
        bob = 6 * math.sin(t_in * 2.2)
        pop = ease(t_in / 0.4)
        sp2 = sp if pop >= 1 else sp.resize((W, max(1, int(300 * (0.6 + 0.4 * pop)))))
        lay.alpha_composite(sp2, (0, int(1470 + bob + (300 - sp2.height) / 2)))
    return lay


# ------------------------------------------------------------------ chữ màn hình
SUB_F = None


def wrap_lines(text, f, maxw):
    words, lines, cur = text.split(), [], []
    for w in words:
        t = ' '.join(cur + [w])
        if cur and f.getlength(t) > maxw:
            lines.append(' '.join(cur)); cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(' '.join(cur))
    if len(lines) == 2 and len(lines[1].split()) == 1 and len(words) > 3:
        a = lines[0].split()
        lines = [' '.join(a[:-1]), a[-1] + ' ' + lines[1]]
    return lines


_subc = {}


def subtitle(text):
    if text in _subc:
        return _subc[text]
    f = F('FiraSans-ExtraBold.ttf', 47)
    lines = wrap_lines(text, f, 760)
    lay = Image.new('RGBA', (W, 220), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    y0 = 110 - (len(lines) - 1) * 27
    for i, ln in enumerate(lines):
        d.text((540, y0 + i * 54), ln, font=f, fill=(255, 255, 255), anchor='mm', stroke_width=6, stroke_fill=(20, 36, 30))
    _subc[text] = lay
    return lay


def label_pill(text):
    key = ('pill', text)
    if key in _subc:
        return _subc[key]
    lay = Image.new('RGBA', (W, 120), (0, 0, 0, 0))
    big = Image.new('RGBA', (W * 2, 240), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    d.rounded_rectangle([160, 64, 1304, 172], radius=54, fill=(34, 52, 44, 168))
    d.text((200, 118), text, font=F('FiraSans-SemiBold.ttf', 62), fill=(255, 255, 255), anchor='lm')
    lay = big.resize((W, 120), Image.LANCZOS)
    _subc[key] = lay
    return lay


def hook_band(text):
    key = ('hook', text)
    if key in _subc:
        return _subc[key]
    lay = Image.new('RGBA', (W, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rectangle([0, 0, W, 300], fill=(64, 78, 62, 236))
    f = F('FiraSans-Black.ttf', 96)
    lines = wrap_lines(text.upper(), f, 900)
    y0 = 150 - (len(lines) - 1) * 54
    for i, ln in enumerate(lines):
        d.text((540, y0 + i * 108), ln, font=f, fill=(252, 208, 30), anchor='mm', stroke_width=7, stroke_fill=(30, 36, 26))
    _subc[key] = lay
    return lay


def end_card(label, t):
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    k = ease(t / 0.35)
    f = F('FiraSans-Black.ttf', int(120 * (0.8 + 0.2 * k)))
    d.text((540, 945), 'CÒN TIẾP', font=f, fill=(214, 150, 118), anchor='mm')
    im.paste(label_pill(label), (0, 240), label_pill(label))
    return im


# ------------------------------------------------------------------ dựng 1 khung của shot
class Shot:
    def __init__(self, sh, idx):
        self.sh = sh
        self.idx = idx
        self.bg, self.life, self.floor = make_bg(sh)
        self.o = sh.get('o', {})

    def world(self, u, dur):
        sh, life, o = self.sh, self.life, self.o
        im = self.bg.copy()
        night = life.get('night')
        dark = 2 if night else (1 if life.get('storm') or o.get('mua') else 0)
        T = u + self.idx * 3.7
        for (x, y, w, sp) in life.get('clouds', []):
            cs = cloud_sprite(w, dark)
            xx = (x + T * sp * (2.4 if o.get('gio') else 1)) % (W + w) - w
            im.paste(cs, (int(xx), int(y)), cs)
        for (x, y, ph) in life.get('stars', []):
            a = 0.5 + 0.5 * math.sin(T * 3 + ph)
            if a > 0.8:
                ImageDraw.Draw(im).ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 255, 255))
        for k in range(life.get('birds', 0)):
            bx = (k * 260 + T * (38 + k * 6)) % (W + 80) - 40
            by = 180 + k * 110 + 14 * math.sin(T * 1.3 + k)
            b = bird_sprite(int(T * 5 + k) % 2)
            im.paste(b, (int(bx), int(by)), b)
        sm = life.get('smoke')
        if sm:
            d = ImageDraw.Draw(im, 'RGBA')
            for k in range(5):
                q = ((T * 0.35 + k / 5) % 1.0)
                r = 10 + 26 * q
                a = int(110 * (1 - q))
                yy = sm[1] - q * (260 if sm[2] == 'roof' else 160)
                xx = sm[0] + 18 * math.sin(q * 5 + k) + (q * 40 if o.get('gio') else 0)
                d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(236, 236, 236, a))
        if life.get('lamp'):
            lx, ly = life['lamp']
            d = ImageDraw.Draw(im, 'RGBA')
            fl = 1 + 0.12 * math.sin(T * 17) + 0.08 * math.sin(T * 7)
            if night:
                for r, a in ((170, 40), (120, 40), (70, 50)):
                    d.ellipse([lx - r * fl, ly + 10 - r * fl, lx + r * fl, ly + 10 + r * fl], fill=(255, 210, 120, a))
            d.polygon([(lx - 7, ly + 26), (lx, ly - 12 * fl), (lx + 7, ly + 26)], fill=(250, 196, 70, 255))
            d.polygon([(lx - 3, ly + 24), (lx, ly + 4), (lx + 3, ly + 24)], fill=(255, 246, 200, 255))
        if life.get('kettle'):
            kx, ky = life['kettle']
            d = ImageDraw.Draw(im, 'RGBA')
            for k in range(4):
                q = ((T * 0.6 + k / 4) % 1.0)
                r = 8 + 18 * q
                d.ellipse([kx + 70 + 20 * math.sin(q * 6) - r, ky - q * 140 - r, kx + 70 + 20 * math.sin(q * 6) + r, ky - q * 140 + r], fill=(245, 245, 245, int(120 * (1 - q))))
        wind = 2.2 if o.get('gio') else (1.6 if life.get('storm') else 0.6)
        for (x, y, sc) in life.get('bamboo', []):
            bend = (math.sin(T * (1.1 + 0.7 * wind) + x) * 0.5 + 0.2 * wind) * wind
            b = bamboo_sprite(sc, bend, night)
            im.paste(b, (int(x - 60), int(y - b.height + 10)), b)
        if life.get('banana'):
            cx, cy = life['banana']
            d = ImageDraw.Draw(im)
            sway = math.sin(T * (1.5 + wind)) * 10 * wind
            for a, ln in ((-0.9, 150), (-0.3, 170), (0.4, 160), (1.0, 140)):
                ex, ey = cx + math.sin(a) * ln + sway, cy - math.cos(a) * ln * 0.6
                d.line([(cx, cy), (ex, ey)], fill=(76, 150, 66), width=26)
        pond = life.get('pond')
        if pond:
            d = ImageDraw.Draw(im)
            for k in range(3):
                q = ((T * 0.4 + k / 3) % 1.0)
                d.ellipse([pond[0] - 40 - 120 * q, pond[1] - 10 - 30 * q, pond[0] + 40 + 120 * q, pond[1] + 10 + 30 * q], outline=(200, 230, 244), width=3)
        for (x, y, r) in life.get('puddles', []):
            d = ImageDraw.Draw(im)
            d.ellipse([x - r, y - r * 0.22, x + r, y + r * 0.22], fill=(140, 160, 176) if not night else (90, 104, 128), outline=(70, 80, 96), width=3)
            q = (T * 1.3 + x) % 1.0
            d.ellipse([x - r * 0.5 * q - 8, y - r * 0.1 * q - 3, x + r * 0.5 * q + 8, y + r * 0.1 * q + 3], outline=(210, 226, 236), width=2)
        # cỏ
        for (x, y, k, ph) in life.get('tufts', []):
            sway = 6 * math.sin(T * (1.4 + wind) + ph) * (0.6 + wind * 0.5)
            tf = tuft_sprite(k, sway, night, life.get('storm'))
            im.paste(tf, (int(x - 30), int(y - 60)), tf)
        # nhân vật
        cast = sh.get('cast', [])
        sc0 = sh.get('sc', 1.0)
        for ci, c in sorted(enumerate(cast), key=lambda e: e[1].get('y', self.floor)):
            who = c.get('who', 'lao')
            x0 = c.get('x', 540)
            y = c.get('y', self.floor)
            act = c.get('act', 'stand')
            sc = c.get('s', 1.0) * sc0
            if 'to' in c:
                k = ease((u - c.get('t0', 0.0)) / max(0.5, c.get('tw', dur * 0.75)))
                x = x0 + (c['to'] - x0) * k
                if k >= 1 and act in ('walk', 'run'):
                    act = c.get('then', 'stand')
            else:
                x = x0
            if c.get('a2') and u >= c.get('t2', 99):
                act = c['a2']
            if who == 'vang':
                spr = dog_sprite(act if act in ('walk', 'nam') else 'stand', u, ci)
                if sc != 1.0:
                    spr = spr.resize((int(spr.width * sc), int(spr.height * sc)))
                if c.get('flip'):
                    spr = spr.transpose(Image.FLIP_LEFT_RIGHT)
                im.paste(spr, (int(x - spr.width / 2), int(y - spr.height * 0.88)), spr)
                continue
            uu = u - c.get('t0', 0) if act == 'jump' else u
            spr = char_sprite(who, c.get('e', 'thuong'), act, uu, c.get('do'), ci)
            if c.get('flip'):
                spr = spr.transpose(Image.FLIP_LEFT_RIGHT)
            if sc != 1.0:
                spr = spr.resize((max(1, int(spr.width * sc)), max(1, int(spr.height * sc))), Image.LANCZOS)
            px, py = int(x - 150 * sc), int(y - 470 * sc)
            im.paste(spr, (px, py), spr)
            tag = c.get('tag', TAGS.get(who) if c.get('s', 1.0) >= 0.8 else None)
            if tag and c.get('tag', True) is not False:
                ts = tag_sprite(tag, sc)
                im.paste(ts, (int(x - ts.width / 2), int(py + 470 * sc - 395 * sc - 30 * sc - ts.height)), ts)
        # lá rơi
        d = ImageDraw.Draw(im)
        for k in range(life.get('leaves', 0)):
            q = ((T * (0.12 + 0.03 * (k % 3)) + k * 0.137) % 1.0)
            lx = (k * 197 + q * (420 if o.get('gio') else 120) + 30 * math.sin(T * 2 + k)) % W
            ly = q * H
            col = (196, 166, 70) if k % 2 else (110, 160, 70)
            a = T * 3 + k
            d.ellipse([lx - 9, ly - 5, lx + 9, ly + 5], fill=col, outline=OL, width=2)
        # mưa
        rain = o.get('mua', 0)
        if rain:
            d = ImageDraw.Draw(im, 'RGBA')
            rr = random.Random(int(T * 30))
            n = 70 * rain
            for k in range(n):
                x = rr.uniform(-100, W + 50)
                y = rr.uniform(-60, H)
                ln = rr.uniform(40, 90)
                d.line([(x, y), (x - ln * 0.22, y + ln)], fill=(236, 240, 250, 170), width=3)
        if life.get('fg') and self.sh['bg'] in ('lang', 'vuon', 'duong'):
            sw = math.sin(T * (1.2 + wind)) * 6 * (0.5 + wind)
            a = fg_leaf(0, sw); b = fg_leaf(1, -sw)
            im.paste(a, (-20, H - 250), a)
            im.paste(b, (W - 150, H - 250), b)
        if night and self.sh['bg'] != 'nha':
            im = Image.blend(im, Image.new('RGB', im.size, (20, 26, 60)), 0.12)
        if o.get('chop') and int(T * 10) % 40 in (0, 2):
            im = Image.blend(im, Image.new('RGB', im.size, (255, 255, 255)), 0.55)
        return im

    def frame(self, u, dur):
        im = self.world(u, dur)
        cam = self.sh.get('cam')
        k = ease(u / max(dur, 0.1))
        if cam:
            z0, z1 = cam[0], cam[1]
            cx0, cy0 = cam[2] if len(cam) > 2 else (540, 960)
            cx1, cy1 = cam[3] if len(cam) > 3 else (cx0, cy0)
        else:
            dflt = {0: (1.0, 1.06), 1: (1.06, 1.0), 2: (1.02, 1.08)}[self.idx % 3]
            z0, z1 = dflt
            cx0, cy0, cx1, cy1 = 540, 1000, 540 + (20 if self.idx % 2 else -20), 1000
        if self.sh['bg'] in ('giay',):
            return im
        z = z0 + (z1 - z0) * k
        cx = cx0 + (cx1 - cx0) * k
        cy = cy0 + (cy1 - cy0) * k
        if abs(z - 1.0) < 1e-3 and abs(cx - 540) < 1 and abs(cy - 960) < 1:
            return im
        z = max(z, 1.0)
        w, h = W / z, H / z
        x0 = min(max(cx - w / 2, 0), W - w)
        y0 = min(max(cy - h / 2, 0), H - h)
        return im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h))


# ------------------------------------------------------------------ âm thanh
def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    for k in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r, open(path, 'wb') as f:
                f.write(r.read())
            return path
        except Exception as e:
            err = e
    raise err


def decode(path, sr=44100):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, dtype=np.float32).copy()
    # cắt lặng đầu/cuối
    thr = 0.01
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx):
        a = a[max(0, idx[0] - 600): idx[-1] + 2200]
    return a


def build_audio(chunks, total, rain_spans, path, sr=44100):
    N = int(total * sr) + sr
    voice = np.zeros(N, np.float32)
    act = np.zeros(N, np.float32)
    for c in chunks:
        i0 = int(c['t'] * sr)
        a = c.get('a')
        if a is not None:
            seg = a[: N - i0]
            voice[i0:i0 + len(seg)] += seg
        act[i0:i0 + int(c['d'] * sr)] = 1.0
    t = np.arange(N) / sr
    # nền nhạc nhẹ: pad Đô trưởng + đàn gảy thưa
    pad = np.zeros(N, np.float32)
    for f, g in ((130.81, 0.45), (196.0, 0.3), (261.63, 0.22), (329.63, 0.12)):
        pad += g * np.sin(2 * np.pi * f * t + f) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.06 * t + f))
    pad *= np.minimum(1.0, t / 2.0)
    notes = [523.25, 659.25, 783.99, 659.25, 587.33, 698.46, 880.0, 698.46]
    pl = np.zeros(N, np.float32)
    k, tn = 0, 0.8
    while tn < total - 1:
        f = notes[k % len(notes)]
        i0 = int(tn * sr); L = min(int(1.6 * sr), N - i0)
        tt = np.arange(L) / sr
        pl[i0:i0 + L] += (0.12 * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 3.2) * np.minimum(1, tt / 0.004)).astype(np.float32)
        tn += 0.9 if k % 4 != 3 else 1.8
        k += 1
    rain = np.zeros(N, np.float32)
    if rain_spans:
        rng = np.random.default_rng(7)
        nz = rng.standard_normal(N).astype(np.float32)
        nz = np.convolve(nz, np.ones(6, np.float32) / 6, mode='same')
        env = np.zeros(N, np.float32)
        for a0, a1, lv in rain_spans:
            env[int(a0 * sr):int(a1 * sr)] = lv
        env = np.convolve(env, np.ones(int(0.5 * sr), np.float32) / int(0.5 * sr), mode='same')
        rain = nz * env * 0.09
    music = 0.05 * pad + 0.35 * pl
    kern = np.ones(int(0.25 * sr), np.float32) / int(0.25 * sr)
    duck = 1.0 - 0.55 * np.clip(np.convolve(act, kern, mode='same'), 0, 1)
    fade = np.clip((total - t) / 1.2, 0, 1)
    mixd = (voice + (music + rain) * duck) * fade
    vpk = float(np.percentile(np.abs(voice[voice != 0]), 99.5)) if np.any(voice) else 1.0
    mixd = mixd / max(vpk, 1e-3) * 0.6
    mixd = np.clip(mixd, -0.98, 0.98)[: int(total * sr)]
    pcm = (np.stack([mixd, mixd], 1) * 32767).astype('<i2').tobytes()
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm)


# ------------------------------------------------------------------ chính
def load(v):
    if not v:
        return None
    if os.path.exists(v):
        v = open(v, encoding='utf-8').read()
    x = json.loads(v)
    return json.loads(x) if isinstance(x, str) else x


def main():
    dry = os.environ.get('DRY') == '1'
    os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    kb = load(os.environ.get('KB'))
    voice = load(os.environ.get('VOICE_JSON')) or {}
    shots = kb['shots']
    label = f"LIÊN THIÊN · {kb.get('work', 'Lão Hạc')} (Tập {kb['ep']})"
    # cụm đọc
    if voice.get('texts'):
        texts, sents = voice['texts'], voice.get('sents') or list(range(len(voice['texts'])))
        pauses, urls = voice.get('pauses') or [0.45] * len(texts), voice.get('voice_urls') or []
    else:
        texts, sents, pauses, urls = [], [], [], []
        for i, sh in enumerate(shots):
            parts = [p.strip() for p in re.split(r'(?<=[,;:])\s+', sh['say']) if p.strip()]
            for j, p in enumerate(parts):
                texts.append(p); sents.append(i); pauses.append(0.25 if j < len(parts) - 1 else 0.45); urls.append(None)
    if max(sents) + 1 != len(shots):
        sys.exit(f'so cau W87 ({max(sents) + 1}) khac so shot ({len(shots)})')
    chunks, t = [], 0.25
    for i, tx in enumerate(texts):
        a = None
        if not dry and i < len(urls) and urls[i]:
            a = decode(fetch(urls[i], os.path.join(WORK, f'v{i:03d}.mp3')))
            d = len(a) / 44100
        else:
            d = max(0.9, len(tx.split()) * 0.31)
        p = pauses[i] if i < len(pauses) else 0.45
        chunks.append(dict(t=t, d=d, a=a, text=tx, sent=sents[i]))
        t += d + max(0.12, min(p, 0.9)) * 0.85
    end_at = t + 0.2
    total = end_at + 2.6
    sh_start = {}
    for c in chunks:
        sh_start.setdefault(c['sent'], c['t'] - (0.15 if c['sent'] else 0.25))
    starts = [sh_start[i] for i in range(len(shots))] + [end_at]
    if os.environ.get('SHOW_STARTS'):
        print(json.dumps([round(x, 1) for x in starts]))
    print(json.dumps({'shots': len(shots), 'chunks': len(chunks), 'duration': round(total, 2)}))
    if total > 170.0:
        print('CANH BAO: qua 170 giay', file=sys.stderr)
        if not dry:
            sys.exit('qua 170 giay – cat bot cau')
    objs = {}

    def shot_obj(i):
        if i not in objs:
            if len(objs) > 3:
                objs.clear()
            objs[i] = Shot(shots[i], i)
        return objs[i]

    hook = kb.get('hook_text', '')

    def frame(tt):
        if tt >= end_at:
            return end_card(label, tt - end_at)
        i = 0
        for k in range(len(shots)):
            if tt >= starts[k]:
                i = k
        dur = starts[i + 1] - starts[i]
        u = tt - starts[i]
        S = shot_obj(i)
        im = S.frame(u, dur)
        sh = shots[i]
        if sh.get('paper'):
            im = im.convert('RGBA')
            im.alpha_composite(paper_overlay(sh['paper'], u))
            im = im.convert('RGB')
        # chuyển cảnh mượt 0.2 s
        if i > 0 and u < 0.2 and shots[i - 1]['bg'] != sh['bg']:
            P = shot_obj(i - 1)
            pd = starts[i] - starts[i - 1]
            prev = P.frame(pd + u, pd)
            im = Image.blend(prev, im, ease(u / 0.2))
        im.paste(label_pill(label), (0, 240), label_pill(label))
        if i == 0 and hook:
            hb = hook_band(hook)
            im.paste(hb, (0, 370), hb)
        c = None
        for cc in chunks:
            if tt >= cc['t'] - 0.08:
                c = cc
        if c is not None and tt < c['t'] + c['d'] + 0.9:
            sl = subtitle(c['text'])
            im.paste(sl, (0, 1390 - 110), sl)
        return im

    at = os.environ.get('FRAMES_AT')
    if dry or at:
        pts = [float(x) for x in (at or '0.5,5,15,30').split(',')]
        for p in pts:
            frame(min(p, total - 0.05)).save(os.path.join(OUT, f'at_{p:g}.png'))
        if dry:
            return
    rain_spans = []
    for i, sh in enumerate(shots):
        lv = sh.get('o', {}).get('mua', 0)
        if lv:
            rain_spans.append((starts[i], starts[i + 1], 0.5 + 0.4 * lv))
    wav = os.path.join(WORK, 'mix.wav')
    build_audio(chunks, total, rain_spans, wav)
    nfr = int(total * FPS)
    dst = os.path.join(OUT, 'out.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', os.environ.get('X264_PRESET', 'veryfast'),
           '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', dst]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    qc_at = set(int(nfr * k / 12) + 15 for k in range(12))
    qc = []
    for fi in range(nfr):
        im = frame(fi / FPS)
        p.stdin.write(im.tobytes())
        if fi in qc_at:
            qc.append(im.resize((270, 480)))
        if fi % 300 == 0:
            print(f'frame {fi}/{nfr}', flush=True)
    p.stdin.close()
    if p.wait() != 0:
        sys.exit('ffmpeg loi')
    sheet = Image.new('RGB', (270 * 6, 480 * 2))
    for k, q in enumerate(qc[:12]):
        sheet.paste(q, ((k % 6) * 270, (k // 6) * 480))
    sheet.save(os.path.join(OUT, 'qc.jpg'), quality=85)
    print(json.dumps({'ok': True, 'duration': round(total, 2)}))


if __name__ == '__main__':
    main()

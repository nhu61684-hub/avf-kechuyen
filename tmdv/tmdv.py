#!/usr/bin/env python3
"""Thiên Mệnh Đại Việt – máy dựng phim (viết lại 05/12/2026 sau khi mất repo cũ).

Giữ đúng diện mạo các tập 1–9: băng tiêu đề trắng y 256–404, nền vẽ phẳng tông sepia,
đèn rọi, nhân vật chibi có bảng tên gỗ, bảng biểu, phụ đề Bitter viền đậm đáy 1530,
đổi khung ~1 giây (mỗi cụm phụ đề một khung máy), màn kết THEO DÕI CHIẾN SỬ KÝ.

Spec (JSON) – xem tmdv/t10.py:
  ep_label, tag_label, hook_box, end_next, end_follow, end_note
  sents[i]          chữ phụ đề câu i
  shots[i]          {bg, label?, cast:[...], card?, fg_bars?, rain?, lantern?}
  voice_urls[i], pauses[i]   (từ W87, mỗi câu 1 file)  – thiếu thì ước lượng (DRY)
  mood[i]           nhạc: mo | lang | cang | buon | ket
Dùng: SPEC_JSON=<file|chuỗi> python3 tmdv/tmdv.py  → out/out.mp4, out/qc.jpg
Soát: DRY=1 FRAMES_AT="0.5,4,9" … → out/at_*.png ;  DRY=1 SHEET=1 → out/sheet.jpg (1 khung/câu)
"""
import json, math, os, re, subprocess, sys, time, urllib.request, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get('FONT', os.path.join(HERE, 'fonts', 'Bitter.ttf'))
OUT = os.environ.get('OUT_DIR', 'out')
WORK = os.environ.get('WORK_DIR', 'work')
FLOOR = 1380          # mép sàn
FOOT = 1368           # chân nhân vật
INK = (38, 28, 20)
_FC = {}


def font(size, weight='Bold'):
    k = (int(size), weight)
    if k not in _FC:
        f = ImageFont.truetype(FONT, int(size))
        try:
            f.set_variation_by_name(weight)
        except Exception:
            pass
        _FC[k] = f
    return _FC[k]


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


# =================================================================== NỀN
def noise_strokes(d, rng, box, col, n, lmin=20, lmax=80, w=3, vert=False):
    x0, y0, x1, y1 = box
    for _ in range(n):
        x = rng.uniform(x0, x1); y = rng.uniform(y0, y1); L = rng.uniform(lmin, lmax)
        if vert:
            d.line([(x, y), (x + rng.uniform(-2, 2), y + L)], fill=col, width=w)
        else:
            d.line([(x, y), (x + L, y + rng.uniform(-3, 3))], fill=col, width=w)


def floor_straw(d, rng, y0, base, n=140):
    for _ in range(n):
        x = rng.uniform(0, W); y = rng.uniform(y0 + 15, H - 20); L = rng.uniform(14, 40)
        a = rng.uniform(-0.6, 0.6)
        c = mix(base, (200, 160, 90), rng.uniform(0.25, 0.55))
        d.line([(x, y), (x + L * math.cos(a), y + L * math.sin(a))], fill=c, width=3)


def bg_nguc(night=False, window=True):
    rng = np.random.default_rng(7)
    wall = (118, 88, 56) if not night else (76, 66, 58)
    im = Image.new('RGB', (W, H), wall)
    d = ImageDraw.Draw(im)
    noise_strokes(d, rng, (0, 230, W, FLOOR - 20), mix(wall, (40, 28, 18), .35), 70, 30, 110, 4)
    # xà trên
    d.rectangle([0, 0, W, 170], fill=mix(wall, (30, 20, 12), .55))
    d.rectangle([0, 170, W, 196], fill=mix(wall, (30, 20, 12), .35))
    d.line([(0, 196), (W, 196)], fill=mix(wall, (20, 14, 8), .6), width=4)
    # cột hai bên
    for x in (0, W - 26):
        d.rectangle([x, 196, x + 26, FLOOR], fill=mix(wall, (30, 20, 12), .45))
    # sàn
    fl = (96, 70, 42) if not night else (60, 50, 42)
    d.rectangle([0, FLOOR, W, H], fill=fl)
    d.line([(0, FLOOR), (W, FLOOR)], fill=mix(fl, (20, 14, 8), .5), width=5)
    floor_straw(d, rng, FLOOR, fl, 160)
    if window:
        wx0, wx1, wy0, wy1 = 452, 628, 470, 582
        lightc = (246, 226, 168) if not night else (70, 78, 104)
        # quầng đèn rọi
        cone = Image.new('L', (W, H), 0)
        cd = ImageDraw.Draw(cone)
        cd.polygon([(wx0 + 10, wy1), (wx1 - 10, wy1), (880, FLOOR + 20), (200, FLOOR + 20)], fill=70 if not night else 40)
        cd.ellipse([150, FLOOR - 50, 930, FLOOR + 110], fill=60 if not night else 30)
        cone = cone.filter(ImageFilter.GaussianBlur(26))
        im = Image.composite(Image.new('RGB', (W, H), (255, 236, 186) if not night else (120, 130, 160)), im, cone)
        d = ImageDraw.Draw(im)
        d.rectangle([wx0 - 8, wy0 - 8, wx1 + 8, wy1 + 8], fill=mix(wall, (20, 12, 6), .6))
        d.rectangle([wx0, wy0, wx1, wy1], fill=lightc)
        if night:
            d.ellipse([wx1 - 54, wy0 + 16, wx1 - 26, wy0 + 44], fill=(220, 222, 210))
        for k in range(7):
            x = wx0 + 8 + k * (wx1 - wx0 - 16) / 6
            d.rectangle([x - 7, wy0, x + 7, wy1], fill=mix(wall, (30, 20, 12), .6))
    return im


def bars_layer(x0=560, x1=W, night=False):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    c = (78, 54, 32, 255) if not night else (40, 40, 46, 255)
    hi = (120, 88, 54, 255) if not night else (70, 70, 78, 255)
    d.rectangle([x0 - 10, 640, x1, 668], fill=c)
    d.rectangle([x0 - 10, 1180, x1, 1204], fill=c)
    x = x0
    while x < x1:
        d.rectangle([x, 560, x + 22, FLOOR + 30], fill=c)
        d.rectangle([x + 3, 560, x + 8, FLOOR + 30], fill=hi)
        x += 64
    return lay


def bg_song_mua():
    rng = np.random.default_rng(3)
    im = Image.new('RGB', (W, H), (118, 126, 140))
    a = np.array(im).astype(np.float32)
    yy = np.arange(H)[:, None]
    a *= (0.82 + 0.18 * np.clip(yy / 900, 0, 1))[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    for cx, cy, r in ((160, 500, 120), (420, 460, 150), (760, 520, 140), (980, 470, 110)):
        d.ellipse([cx - r * 1.6, cy - r * .55, cx + r * 1.6, cy + r * .55], fill=(92, 98, 112))
    # cầu + cột điện (mốc 2026)
    d.rectangle([0, 860, W, 884], fill=(196, 196, 188))
    for x in range(0, W, 46):
        d.rectangle([x, 884, x + 10, 940], fill=(176, 176, 170))
    d.rectangle([0, 936, W, 948], fill=(168, 168, 160))
    for x in (90, 330, 600, 860):
        d.rectangle([x, 690, x + 8, 880], fill=(60, 56, 52))
        d.rectangle([x - 34, 706, x + 42, 714], fill=(60, 56, 52))
    for k in range(3):
        d.line([(0, 712 + k * 14), (W, 712 + k * 14 + 6)], fill=(50, 48, 46), width=2)
    # sông
    d.rectangle([0, 948, W, 1150], fill=(40, 92, 140))
    for _ in range(70):
        x = rng.uniform(-40, W); y = rng.uniform(960, 1140)
        d.arc([x, y, x + 50, y + 18], 200, 340, fill=(140, 186, 214), width=3)
    # bờ cỏ
    d.rectangle([0, 1150, W, H], fill=(112, 128, 78))
    d.line([(0, 1150), (W, 1150)], fill=(70, 84, 48), width=5)
    for _ in range(90):
        x = rng.uniform(0, W); y = rng.uniform(1170, H)
        d.line([(x, y), (x - 6, y - 16)], fill=(80, 98, 52), width=3)
        d.line([(x, y), (x + 6, y - 16)], fill=(80, 98, 52), width=3)
    for x in (24, 60, 96, 1000, 1040):
        d.line([(x, 1960), (x + 6, 1560)], fill=(70, 84, 48), width=5)
        d.ellipse([x - 2, 1540, x + 14, 1600], fill=(110, 86, 52))
    # bia di tích
    d.rounded_rectangle([740, 1100, 900, 1320], radius=14, fill=(176, 172, 162), outline=INK, width=4)
    d.rectangle([716, 1316, 924, 1346], fill=(150, 146, 136), outline=INK, width=4)
    for k, t in enumerate(('DI TÍCH', 'PHÒNG TUYẾN', 'NHƯ NGUYỆT')):
        f = font(20 if k else 22, 'ExtraBold')
        tw = d.textlength(t, font=f)
        d.text((820 - tw / 2, 1150 + k * 28), t, font=f, fill=(70, 66, 60))
    for k in range(4):
        d.line([(768, 1250 + k * 14), (872, 1250 + k * 14)], fill=(130, 126, 118), width=3)
    return im


def bg_lang_song():
    rng = np.random.default_rng(5)
    im = Image.new('RGB', (W, H), (226, 220, 196))
    d = ImageDraw.Draw(im)
    for x0, h in ((-120, 300), (160, 380), (480, 300), (760, 400), (1000, 280)):
        d.polygon([(x0, 900), (x0 + 220, 900 - h), (x0 + 440, 900)], fill=(160, 166, 160), outline=(120, 124, 118))
    d.rectangle([0, 880, W, 1120], fill=(46, 96, 140))
    for _ in range(60):
        x = rng.uniform(-40, W); y = rng.uniform(890, 1110)
        d.arc([x, y, x + 50, y + 18], 200, 340, fill=(150, 190, 214), width=3)
    for x in (560, 700, 840, 960):
        d.rectangle([x, 820, x + 100, 880], fill=(170, 120, 60), outline=INK, width=3)
        d.polygon([(x - 18, 826), (x + 50, 770), (x + 118, 826)], fill=(206, 154, 72), outline=INK)
        d.rectangle([x + 38, 840, x + 62, 880], fill=(70, 46, 24))
    d.rectangle([0, 1120, W, H], fill=(150, 120, 74))
    d.line([(0, 1120), (W, 1120)], fill=(90, 70, 40), width=5)
    for _ in range(9):
        x = rng.uniform(0, W); y = rng.uniform(1180, 1500)
        d.ellipse([x, y, x + rng.uniform(120, 260), y + 30], fill=(170, 176, 170), outline=(110, 100, 80), width=2)
    for x in (30, 70, 110):
        d.line([(x, 1960), (x + 6, 1540)], fill=(70, 84, 48), width=5)
    return im


def bg_truong_thi(night=False):
    rng = np.random.default_rng(11)
    sky = (232, 214, 170) if not night else (52, 60, 88)
    im = Image.new('RGB', (W, H), sky)
    d = ImageDraw.Draw(im)
    if not night:
        for cx, cy in ((180, 560), (860, 620)):
            d.ellipse([cx - 60, cy - 18, cx + 60, cy + 18], fill=(246, 238, 214), outline=(150, 130, 100), width=2)
    brick = (160, 82, 58) if not night else (84, 52, 48)
    d.rectangle([0, 930, W, 1200], fill=brick)
    for y in range(942, 1200, 26):
        off = 0 if (y // 26) % 2 else 30
        for x in range(-30 + off, W, 60):
            d.rectangle([x, y, x + 56, y + 22], outline=mix(brick, (60, 30, 20), .4), width=2)
    for x in range(0, W, 70):
        d.rectangle([x, 900, x + 40, 930], fill=brick, outline=mix(brick, (60, 30, 20), .4), width=2)
    # lầu cổng
    red = (176, 48, 36) if not night else (92, 36, 34)
    d.rectangle([300, 860, 780, 1200], fill=red, outline=INK, width=4)
    for k in range(3):
        cx = 380 + k * 160
        d.rounded_rectangle([cx - 58, 1010, cx + 58, 1200], radius=50, fill=(46, 22, 18))
    d.polygon([(240, 870), (540, 770), (840, 870)], fill=(140, 36, 28), outline=INK)
    d.rectangle([370, 700, 710, 780], fill=red, outline=INK, width=4)
    for x in range(390, 700, 40):
        d.rectangle([x, 712, x + 16, 770], fill=(232, 196, 120))
    d.polygon([(320, 712), (540, 630), (760, 712)], fill=(140, 36, 28), outline=INK)
    d.rectangle([505, 724, 575, 770], fill=(40, 20, 16))
    for x, c in ((70, (214, 170, 60)), (190, (190, 50, 40)), (880, (190, 50, 40)), (1000, (214, 170, 60))):
        d.line([(x, 700), (x, 940)], fill=(80, 56, 32), width=6)
        d.polygon([(x, 700), (x + 70, 718), (x, 760)], fill=c, outline=INK)
    gr = (214, 184, 124) if not night else (70, 72, 84)
    d.rectangle([0, 1200, W, H], fill=gr)
    d.line([(0, 1200), (W, 1200)], fill=mix(gr, (60, 40, 20), .4), width=4)
    for _ in range(40):
        x = rng.uniform(0, W); y = rng.uniform(1230, H)
        d.line([(x, y), (x + 4, y - 10)], fill=mix(gr, (90, 120, 60), .5), width=2)
    if night:
        for x in (290, 790):
            d.ellipse([x - 22, 1150, x + 22, 1200], fill=(230, 140, 50))
    return im


def notice_board(d, x0=700, y0=1020, w=300, h=300):
    d.rectangle([x0 + 20, y0 + h, x0 + 30, y0 + h + 120], fill=(80, 56, 32))
    d.rectangle([x0 + w - 30, y0 + h, x0 + w - 20, y0 + h + 120], fill=(80, 56, 32))
    d.polygon([(x0 - 24, y0 + 10), (x0 + w / 2, y0 - 50), (x0 + w + 24, y0 + 10)], fill=(170, 50, 36), outline=INK)
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(240, 232, 210), outline=INK, width=4)
    for k in range(6):
        x = x0 + 30 + k * (w - 60) / 5
        for j in range(7):
            y = y0 + 26 + j * 38
            d.line([(x - 9, y), (x + 9, y)], fill=(60, 50, 40), width=3)
            d.line([(x, y - 9), (x, y + 13)], fill=(60, 50, 40), width=3)


def bg_cung():
    im = Image.new('RGB', (W, H), (196, 150, 86))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 240], fill=(120, 40, 30))
    for x in range(0, W, 120):
        d.rectangle([x, 240, x + 120, 300], fill=(150, 56, 40), outline=INK, width=3)
    d.rectangle([180, 300, 900, 1100], fill=(214, 176, 90), outline=INK, width=4)
    for x in range(200, 900, 60):
        d.line([(x, 310), (x, 1090)], fill=(196, 156, 74), width=4)
    for x in (80, 940):
        d.rectangle([x, 240, x + 60, FLOOR], fill=(160, 44, 32), outline=INK, width=4)
    fl = (130, 86, 48)
    d.rectangle([0, FLOOR, W, H], fill=fl)
    d.line([(0, FLOOR), (W, FLOOR)], fill=(70, 46, 26), width=5)
    for y in range(FLOOR + 60, H, 80):
        d.line([(0, y), (W, y)], fill=mix(fl, (70, 46, 26), .4), width=3)
    # án thư thấp
    d.rectangle([380, 1230, 700, 1262], fill=(110, 40, 26), outline=INK, width=4)
    for x in (396, 668):
        d.rectangle([x, 1262, x + 16, FLOOR], fill=(110, 40, 26), outline=INK, width=3)
    d.rectangle([430, 1206, 520, 1230], fill=(236, 226, 196), outline=INK, width=3)
    d.rectangle([560, 1210, 650, 1230], fill=(236, 226, 196), outline=INK, width=3)
    return im


def bg_kho():
    rng = np.random.default_rng(13)
    wall = (126, 92, 56)
    im = Image.new('RGB', (W, H), wall)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 54):
        d.line([(x, 200), (x, FLOOR)], fill=mix(wall, (60, 40, 24), .35), width=4)
    d.rectangle([0, 0, W, 200], fill=(70, 48, 28))
    d.rectangle([720, 640, 980, FLOOR], fill=(246, 232, 190), outline=INK, width=5)
    fl = (98, 72, 44)
    d.rectangle([0, FLOOR, W, H], fill=fl)
    d.line([(0, FLOOR), (W, FLOOR)], fill=(60, 40, 22), width=5)
    floor_straw(d, rng, FLOOR, fl, 100)
    return im


BG_MAKERS = {
    'nguc': lambda: bg_nguc(False), 'nguc_dem': lambda: bg_nguc(True), 'nguc_sang': lambda: bg_nguc(False),
    'song_mua': bg_song_mua, 'lang_song': bg_lang_song, 'truong_thi': lambda: bg_truong_thi(False),
    'truong_thi_dem': lambda: bg_truong_thi(True), 'cung': bg_cung, 'kho': bg_kho,
}
_BG = {}


# ---------------------------------------------------------------- NỀN 3D (Blender, mv3d) – người vẫn là 2D
# shot bg='3d:<bối cảnh trong mv3d.sets.BUILDERS>' (vd 3d:bo_song, 3d:bo_song_ngay, 3d:leu_chi_huy, 3d:trai_tong, 3d:dien),
# cam3d='pan:x0>x1' (toạ độ 2D, mặc định lia nhẹ ±PAN3D). Nền dựng 10 khung/giây, người trượt theo máy quay.
BG3D = os.environ.get('BG3D', os.path.join(WORK, 'bg3d'))
PAN3D = 30
PXU3D = 26 / 36 * 1920 / 5.2       # px 2D cho 1 đơn vị 3D ở tầm đứng (ống 26 mm, cách 5,2)
STEP3D = int(os.environ.get('STEP3D', '3'))
_B3 = {}


def cam3d_of(shots, i):
    c = shots[i].get('cam3d')
    if c:
        return c
    d = PAN3D if i % 2 == 0 else -PAN3D
    return f'pan:{540 - d}>{540 + d}'


def bg3d_night(name):
    nm = name[3:]
    return nm in ('bo_song', 'trai_tong', 'pho_kinh_dem', 'ben_dem', 'de_song_dem')


def bg3d_at(shots, starts, end_at, i, tt):
    fi = int(round(tt * 30))
    fi -= fi % STEP3D
    t3 = fi / 30
    c = cam3d_of(shots, i)
    slide = 0.0
    if c.startswith('pan:'):
        a, b = [float(v) for v in c[4:].split('>')]
        dur = (starts[i + 1] if i + 1 < len(starts) else end_at) - starts[i]
        u = min(1.0, max(0.0, (t3 - starts[i]) / max(dur, 1.0)))
        k = u * u * (3 - 2 * u)
        slide = -(b - a) / 105.0 * k * PXU3D
    return fi, slide


BG3D_2D = {'bo_song': 'lang_song', 'bo_song_ngay': 'lang_song', 'trai_tong': 'lang_song', 'trai_tong_ngay': 'lang_song',
           'leu_chi_huy': 'kho', 'dien': 'cung', 'pho_kinh': 'cung', 'pho_kinh_dem': 'cung', 'ben_dem': 'lang_song', 'kho_go': 'kho', 'de_song': 'lang_song', 'de_song_dem': 'lang_song'}


def get_bg3d(fi, name=''):
    if not os.path.exists(os.path.join(BG3D, 'f_00000.jpg')):  # soát nháp (DRY): chưa có nền 3D → nền 2D gần giống
        return get_bg(BG3D_2D.get(name[3:], 'lang_song')).copy()
    while fi > 0 and not os.path.exists(os.path.join(BG3D, f'f_{fi:05d}.jpg')):
        fi -= 1
    if fi not in _B3:
        if len(_B3) > 6:
            _B3.clear()
        _B3[fi] = Image.open(os.path.join(BG3D, f'f_{fi:05d}.jpg')).convert('RGB').resize((W, H), Image.BICUBIC)
    return _B3[fi].copy()


def render_bg3d(spec, shots, starts, end_at):
    import subprocess
    root = os.path.dirname(HERE)
    os.makedirs(BG3D, exist_ok=True)
    beats = []
    for i, sh in enumerate(shots):
        bg = str(sh.get('bg', ''))
        beats.append(dict(bg=bg[3:] if bg.startswith('3d:') else 'bo_song', cast=[], cam=cam3d_of(shots, i)))
    bspec = dict(sents=spec['sents'], beats=beats, cast_only=True)
    sp = os.path.join(WORK, 'bg3d_spec.json'); tp = os.path.join(WORK, 'bg3d_tl.json')
    json.dump(bspec, open(sp, 'w'), ensure_ascii=False)
    json.dump(dict(beat_start=starts, end_at=end_at, fps=30), open(tp, 'w'))
    # chỉ dựng khung của các câu nền 3D
    rngs = []
    for i, sh in enumerate(shots):
        if str(sh.get('bg', '')).startswith('3d:'):
            f0 = int(starts[i] * 30) - (int(starts[i] * 30) % STEP3D)
            f1 = int(((starts[i + 1] if i + 1 < len(starts) else end_at) + 0.1) * 30)
            if rngs and f0 <= rngs[-1][1]:
                rngs[-1][1] = max(rngs[-1][1], f1)
            else:
                rngs.append([f0, f1])
    if rngs and str(shots[-1].get('bg', '')).startswith('3d:'):
        rngs[-1][1] = int(end_at * 30) + STEP3D
    if rngs and rngs[0][0] <= 20:
        rngs[0][0] = 0
    frames = [f for a, b in rngs for f in range(a, b, STEP3D)]
    nproc = int(os.environ.get('NPROC3D', str(os.cpu_count() or 2)))
    per = (len(frames) + nproc - 1) // nproc
    procs = []
    env0 = dict(os.environ, RW=os.environ.get('RW3D', '720'), RH=os.environ.get('RH3D', '1280'), FONT_DIR=os.path.join(HERE, 'fonts'))
    for p in range(nproc):
        part = frames[p * per:(p + 1) * per]
        if not part:
            continue
        # gom thành các đoạn liền nhau
        segs, a = [], part[0]
        for x, y in zip(part, part[1:] + [None]):
            if y is None or y != x + STEP3D:
                segs.append((a, x + 1)); a = y
        env = dict(env0, TEX_DIR=os.path.join(WORK, f'tex3d_{p}'))
        cmd = ' && '.join(f'{sys.executable} -m mv3d.render3d {sp} {tp} {BG3D} {a} {b} {STEP3D} > {WORK}/r3d_{p}_{a}.log 2>&1' for a, b in segs)
        procs.append(subprocess.Popen(['bash', '-c', cmd], cwd=root, env=env))
    t0 = time.time()
    for pr in procs:
        pr.wait()
    got = len([x for x in os.listdir(BG3D) if x.startswith('f_')])
    print(json.dumps({'bg3d_frames': got, 'need': len(frames), 'sec': round(time.time() - t0)}), flush=True)
    if got < len(frames) * 0.95:
        raise SystemExit('thieu khung nen 3D')


def get_bg(name):
    if name not in _BG:
        im = BG_MAKERS.get(name, BG_MAKERS['nguc'])()
        if name == 'truong_thi':
            notice_board(ImageDraw.Draw(im))
        _BG[name] = im
    return _BG[name]


# =================================================================== NHÂN VẬT
LOOKS = {
    'khai':   dict(robe=(124, 84, 44), belt=(214, 170, 70), pants=(52, 44, 36), leg='soc', hair='ngan', skin=(238, 196, 150)),
    'khai2026': dict(robe=(44, 84, 156), belt=(30, 30, 36), pants=(40, 44, 56), leg='soc', hair='ngan', skin=(238, 196, 150)),
    'thinh':  dict(robe=(30, 46, 84), belt=(236, 236, 226), pants=(24, 28, 40), leg='dai', hair='mu', skin=(230, 190, 146), long=True, ria=True, longface=True, tall=1.1),
    'quan':   dict(robe=(38, 58, 98), belt=(214, 170, 70), pants=(30, 34, 46), leg='dai', hair='mu', skin=(226, 184, 140), long=True, ria=True),
    'linh':   dict(robe=(110, 66, 40), belt=(60, 40, 26), pants=(46, 36, 28), leg='soc', hair='do', skin=(224, 176, 128)),
    'ongdo':  dict(robe=(122, 126, 118), belt=(60, 110, 90), pants=(60, 62, 58), leg='dai', hair='mu_xam', skin=(232, 192, 150), beard=True, long=True),
    'tu':     dict(robe=(120, 106, 88), belt=(80, 66, 50), pants=(70, 60, 50), leg='dai', hair='bui', skin=(222, 180, 136)),
    'vua':    dict(robe=(222, 176, 50), belt=(170, 40, 30), pants=(120, 70, 30), leg='dai', hair='mu_vang', skin=(240, 200, 158), long=True),
    'ngocanh': dict(robe=(54, 92, 140), belt=(236, 220, 190), pants=(40, 50, 70), leg='dai', hair='bui', skin=(240, 202, 160), long=True),
    'thiet':  dict(robe=(70, 52, 40), belt=(40, 30, 24), pants=(40, 30, 24), leg='dai', hair='bui', skin=(196, 140, 100), ria=True),
    'tongdan': dict(robe=(44, 46, 70), belt=(176, 44, 40), pants=(30, 30, 40), leg='dai', hair='khan', skin=(206, 160, 116), beard=True, long=True),
    'ltk':    dict(robe=(38, 48, 92), belt=(214, 170, 70), pants=(26, 26, 34), leg='dai', hair='mu', skin=(226, 186, 150), long=True, ria=True),
    'tuc':    dict(robe=(116, 34, 40), belt=(214, 170, 70), pants=(44, 26, 26), leg='dai', hair='mu', skin=(246, 214, 182), long=True, ria=True),
    'haotruong': dict(robe=(90, 50, 34), belt=(200, 150, 60), pants=(40, 30, 24), leg='dai', hair='khan', skin=(214, 168, 120), beard=True, long=True),
}


def ol(d, shape, box, fill, w=4, **kw):
    getattr(d, shape)(box, fill=fill, outline=INK, width=w, **kw)


def limb(d, a, b, w, col):
    d.line([a, b], fill=INK, width=int(w + 8))
    d.line([a, b], fill=col, width=int(w))
    r = w / 2
    for p in (a, b):
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col)


def hand(d, p, s, col):
    r = 16 * s
    d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col, outline=INK, width=max(3, int(4 * s)))
    d.ellipse([p[0] - r * .55, p[1] - r * .55, p[0] + r * .55, p[1] + r * .55], outline=INK, width=max(2, int(3 * s)))


def prop_draw(d, kind, p, s, t):
    x, y = p
    if kind == 'giay':
        pts = [(x - 52 * s, y - 40 * s), (x + 44 * s, y - 60 * s), (x + 60 * s, y + 30 * s), (x - 36 * s, y + 50 * s)]
        d.polygon(pts, fill=(246, 238, 214), outline=INK, width=max(3, int(5 * s)))
        for k in range(4):
            f = .2 + k * .17
            a = (pts[0][0] + (pts[3][0] - pts[0][0]) * f + 16 * s, pts[0][1] + (pts[3][1] - pts[0][1]) * f + 4 * s)
            b = (pts[1][0] + (pts[2][0] - pts[1][0]) * f - 16 * s, pts[1][1] + (pts[2][1] - pts[1][1]) * f + 4 * s)
            d.line([a, b], fill=(110, 96, 76), width=max(2, int(3 * s)))
    elif kind == 'than':
        d.line([(x - 6 * s, y + 10 * s), (x + 34 * s, y - 60 * s)], fill=INK, width=int(20 * s))
        d.line([(x - 6 * s, y + 10 * s), (x + 34 * s, y - 60 * s)], fill=(30, 30, 30), width=int(13 * s))
    elif kind == 'den':
        d.line([(x, y), (x, y + 30 * s)], fill=INK, width=int(4 * s))
        fl = 0.85 + 0.15 * math.sin(t * 13)
        d.rounded_rectangle([x - 28 * s, y + 30 * s, x + 28 * s, y + 96 * s], radius=int(14 * s),
                            fill=(int(236 * fl), int(120 * fl), 40), outline=INK, width=max(3, int(4 * s)))
        d.line([(x - 22 * s, y + 64 * s), (x + 22 * s, y + 64 * s)], fill=(170, 60, 30), width=int(3 * s))
    elif kind == 'giao':
        d.line([(x, y + 170 * s), (x, y - 330 * s)], fill=INK, width=int(14 * s))
        d.line([(x, y + 170 * s), (x, y - 330 * s)], fill=(140, 100, 60), width=int(8 * s))
        d.polygon([(x - 12 * s, y - 330 * s), (x, y - 380 * s), (x + 12 * s, y - 330 * s)], fill=(200, 200, 196), outline=INK)
    elif kind == 'bat':
        d.chord([x - 30 * s, y - 20 * s, x + 30 * s, y + 24 * s], 0, 180, fill=(236, 232, 220), outline=INK, width=max(3, int(4 * s)))
    elif kind == 'dt':
        d.rounded_rectangle([x - 22 * s, y - 40 * s, x + 22 * s, y + 40 * s], radius=int(8 * s), fill=(30, 32, 38), outline=INK, width=max(3, int(4 * s)))
        d.rectangle([x - 16 * s, y - 32 * s, x + 16 * s, y + 26 * s], fill=(90, 130, 170))
    elif kind == 'so':
        d.rectangle([x - 40 * s, y - 52 * s, x + 40 * s, y + 52 * s], fill=(196, 150, 80), outline=INK, width=max(3, int(4 * s)))
        d.rectangle([x - 26 * s, y - 36 * s, x + 26 * s, y - 10 * s], fill=(246, 238, 214), outline=INK, width=2)


def face(d, cx, cy, r, s, expr, mouth_open, blink, look=0):
    ex = 0.36 * r
    eyy = cy + 0.12 * r
    for sx in (-1, 1):
        x = cx + sx * ex + look * 6 * s
        if blink:
            d.line([(x - 10 * s, eyy), (x + 10 * s, eyy)], fill=INK, width=max(3, int(4 * s)))
        else:
            d.ellipse([x - 13 * s, eyy - 6 * s, x + 13 * s, eyy + 6 * s], fill=(250, 248, 240), outline=INK, width=max(2, int(3 * s)))
            d.ellipse([x - 6 * s + look * 5 * s, eyy - 6 * s, x + 6 * s + look * 5 * s, eyy + 6 * s], fill=INK)
        by = eyy - 17 * s
        if expr == 'gian':
            d.line([(x - 13 * s, by - sx * 0 - 6 * s * (1 if sx < 0 else -1) * 0), (x + 13 * s, by + 6 * s * (-sx))], fill=INK, width=max(3, int(5 * s)))
        elif expr in ('ngac', 'so'):
            d.arc([x - 13 * s, by - 12 * s, x + 13 * s, by + 4 * s], 200, 340, fill=INK, width=max(3, int(4 * s)))
        elif expr == 'buon':
            d.line([(x - 13 * s, by + 6 * s * (-sx)), (x + 13 * s, by - 6 * s * (-sx))], fill=INK, width=max(3, int(4 * s)))
        else:
            d.line([(x - 13 * s, by), (x + 13 * s, by - 2 * s)], fill=INK, width=max(3, int(4 * s)))
    for sx in (-1, 1):
        x = cx + sx * 0.56 * r
        d.ellipse([x - 11 * s, cy + 0.26 * r - 5 * s, x + 11 * s, cy + 0.26 * r + 5 * s], fill=(236, 150, 140))
    my = cy + 0.46 * r
    if mouth_open or expr in ('ngac', 'so'):
        h = 9 * s if mouth_open else 7 * s
        d.ellipse([cx - 8 * s, my - h, cx + 8 * s, my + h], fill=(70, 30, 26), outline=INK, width=2)
    elif expr == 'cuoi':
        d.arc([cx - 16 * s, my - 14 * s, cx + 16 * s, my + 6 * s], 20, 160, fill=INK, width=max(3, int(4 * s)))
    elif expr == 'buon':
        d.arc([cx - 13 * s, my - 2 * s, cx + 13 * s, my + 14 * s], 200, 340, fill=INK, width=max(3, int(4 * s)))
    else:
        d.line([(cx - 8 * s, my), (cx + 8 * s, my)], fill=INK, width=max(3, int(4 * s)))


def hair_draw(d, kind, cx, cy, r, s):
    if kind == 'ngan':
        d.chord([cx - r - 2 * s, cy - r - 4 * s, cx + r + 2 * s, cy + r * .55], 180, 360, fill=(24, 22, 22), outline=INK, width=3)
        d.rectangle([cx - r, cy - 24 * s, cx - r + 12 * s, cy + 2 * s], fill=(24, 22, 22))
    elif kind == 'khan':
        d.chord([cx - r - 6 * s, cy - r - 14 * s, cx + r + 6 * s, cy + r * .45], 180, 360, fill=(24, 24, 30), outline=INK, width=3)
        d.rectangle([cx - r - 6 * s, cy - 30 * s, cx + r + 6 * s, cy - 18 * s], fill=(40, 40, 50), outline=INK, width=2)
    elif kind == 'mu':
        d.chord([cx - r - 4 * s, cy - r - 10 * s, cx + r + 4 * s, cy + r * .4], 180, 360, fill=(30, 30, 36), outline=INK, width=3)
        d.ellipse([cx - 16 * s, cy - r - 30 * s, cx + 16 * s, cy - r + 2 * s], fill=(30, 30, 36), outline=INK, width=3)
    elif kind == 'do':
        d.chord([cx - r - 6 * s, cy - r - 12 * s, cx + r + 6 * s, cy + r * .45], 180, 360, fill=(180, 40, 32), outline=INK, width=3)
        d.rectangle([cx - r - 6 * s, cy - 32 * s, cx + r + 6 * s, cy - 20 * s], fill=(140, 30, 26), outline=INK, width=2)
    elif kind == 'mu_xam':
        d.chord([cx - r - 6 * s, cy - r - 12 * s, cx + r + 6 * s, cy + r * .45], 180, 360, fill=(104, 104, 100), outline=INK, width=3)
        for k in range(3):
            y = cy - r + 4 * s + k * 14 * s
            d.line([(cx - r * .9, y), (cx + r * .9, y)], fill=(70, 70, 68), width=max(2, int(3 * s)))
    elif kind == 'mu_vang':
        d.chord([cx - r - 6 * s, cy - r - 12 * s, cx + r + 6 * s, cy + r * .45], 180, 360, fill=(200, 150, 40), outline=INK, width=3)
        d.rectangle([cx - 8 * s, cy - r - 34 * s, cx + 8 * s, cy - r - 4 * s], fill=(200, 150, 40), outline=INK, width=2)
    elif kind == 'bui':
        d.chord([cx - r - 2 * s, cy - r - 4 * s, cx + r + 2 * s, cy + r * .5], 180, 360, fill=(24, 22, 22), outline=INK, width=3)
        d.ellipse([cx - 16 * s, cy - r - 28 * s, cx + 16 * s, cy - r + 4 * s], fill=(24, 22, 22), outline=INK, width=3)


def name_board(d, text, cx, ytop, s=1.0):
    f = font(max(16, int(30 * s)), 'ExtraBold')
    tw = d.textlength(text, font=f)
    pw, ph = tw + 32 * s, 46 * s
    y1 = ytop - 22 * s
    y0 = y1 - ph
    d.line([(cx, y0 - 22 * s), (cx - pw * .32, y0 + 2)], fill=INK, width=max(2, int(3 * s)))
    d.line([(cx, y0 - 22 * s), (cx + pw * .32, y0 + 2)], fill=INK, width=max(2, int(3 * s)))
    d.ellipse([cx - 6 * s, y0 - 28 * s, cx + 6 * s, y0 - 16 * s], fill=(214, 170, 70), outline=INK, width=2)
    d.rounded_rectangle([cx - pw / 2, y0, cx + pw / 2, y1], radius=int(8 * s), fill=(176, 130, 56), outline=INK, width=max(3, int(4 * s)))
    d.rounded_rectangle([cx - pw / 2 + 6 * s, y0 + 6 * s, cx + pw / 2 - 6 * s, y1 - 6 * s], radius=int(5 * s), fill=(250, 246, 236))
    d.text((cx - tw / 2, y0 + (ph - f.size) / 2 - 3 * s), text, font=f, fill=INK)


def draw_char(im, c, t, talking=False):
    """c: {id, x, y?, s, pose, expr, name, prop, flip, arm}"""
    L = LOOKS.get(c.get('id', 'tu'), LOOKS['tu'])
    s = float(c.get('s', 1.0)) * L.get('tall', 1.0)
    x = float(c.get('x', 540)) + float(c.get('dx', 0)) * min(1.0, t / 0.8)
    yf = float(c.get('y', FOOT))
    pose = c.get('pose', 'dung')
    flip = -1 if c.get('flip') else 1
    seed = (hash(c.get('id', '')) % 97) / 97.0
    bob = 2.5 * s * math.sin(t * 2.2 + seed * 6)
    blink = ((t + seed * 3) % 3.4) < 0.12
    mouth = talking and (int(t * 8 + seed * 5) % 2 == 0)
    bow = pose == 'cui'
    lay = None
    d0 = ImageDraw.Draw(im)
    if bow:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
    else:
        d = d0
    sit = pose in ('ngoi', 'ngoi_giay', 'ngoi_than', 'ngoi_tay')
    hr = 54 * s
    if sit:
        hip = yf - 78 * s
        neck = yf - 262 * s + bob
    else:
        hip = yf - 128 * s
        neck = yf - 318 * s + bob
    hc = (x + (6 * s * flip if pose == 'cui' else 0), neck - hr * .92)
    # chân
    leg_col = L['pants']
    if sit:
        ol(d, 'rounded_rectangle', [x - 70 * s, yf - 72 * s, x + 96 * s * flip if flip > 0 else x + 70 * s, yf], leg_col, radius=int(24 * s)) if flip > 0 else \
            ol(d, 'rounded_rectangle', [x - 96 * s, yf - 72 * s, x + 70 * s, yf], leg_col, radius=int(24 * s))
        sx0 = x + 30 * s * flip
        if L['leg'] == 'soc':
            for k in range(3):
                xx = sx0 + k * 18 * s * flip
                d.line([(xx, yf - 64 * s), (xx + 8 * s * flip, yf - 6 * s)], fill=(236, 232, 222), width=max(3, int(7 * s)))
        d.ellipse([x + (70 if flip > 0 else -120) * s, yf - 26 * s, x + (120 if flip > 0 else -70) * s, yf + 6 * s], fill=(26, 24, 22), outline=INK, width=3)
    else:
        step = 0
        if pose == 'di':
            step = math.sin(t * 7) * 24 * s
        for sgn in (-1, 1):
            lx = x + sgn * 22 * s + (step * sgn)
            ol(d, 'rectangle', [lx - 20 * s, hip - 10 * s, lx + 20 * s, yf - 18 * s], leg_col, w=4)
            if L['leg'] == 'soc':
                for k in range(3):
                    yy = yf - 80 * s + k * 20 * s
                    d.line([(lx - 18 * s, yy), (lx + 18 * s, yy + 6 * s)], fill=(236, 232, 222), width=max(3, int(7 * s)))
            d.rounded_rectangle([lx - 28 * s + 8 * s * flip, yf - 22 * s, lx + 28 * s + 8 * s * flip, yf + 4 * s], radius=int(10 * s), fill=(26, 24, 22), outline=INK, width=3)
    # tay sau
    sh_y = neck + 24 * s
    sh_b = (x - 50 * s * flip, sh_y)
    sh_f = (x + 50 * s * flip, sh_y)
    arm = c.get('arm') or {'ngoi_giay': 'giay', 'ngoi_than': 'than', 'giay': 'giay', 'than': 'than', 'chi': 'chi', 'gio': 'gio', 'cam': 'cam', 'ngoi_tay': 'gio'}.get(pose, 'thong')
    if pose == 'chao':
        arm = 'chao'
    robe = L['robe']
    dk = mix(robe, (0, 0, 0), .28)
    eb = (sh_b[0] - 26 * s * flip, sh_y + 86 * s)
    hb = (sh_b[0] - 20 * s * flip, sh_y + 170 * s)
    if arm == 'chao':
        eb = (x - 10 * s * flip, sh_y + 80 * s); hb = (x + 20 * s * flip, sh_y + 110 * s)
    limb(d, sh_b, eb, 30 * s, dk); limb(d, eb, hb, 28 * s, dk)
    hand(d, hb, s, (60, 50, 44) if c.get('ink') else L['skin'])
    # thân
    bot = (yf - 30 * s) if (L.get('long') and not sit) else hip + 10 * s
    if sit:
        bot = yf - 40 * s
    wtop, wbot = 56 * s, (78 if L.get('long') else 66) * s
    ol(d, 'polygon', [(x - wtop, neck), (x + wtop, neck), (x + wbot, bot), (x - wbot, bot)], robe)
    d.line([(x - 22 * s * flip, neck + 4 * s), (x + 30 * s * flip, neck + 120 * s)], fill=mix(robe, (255, 230, 170), .35), width=max(3, int(6 * s)))
    by = (hip - 18 * s) if not sit else (yf - 120 * s)
    d.rectangle([x - wtop - 6 * s, by - 10 * s, x + wtop + 6 * s, by + 10 * s], fill=L['belt'], outline=INK, width=3)
    d.rectangle([x - 12 * s, by - 13 * s, x + 12 * s, by + 13 * s], fill=mix(L['belt'], (60, 40, 20), .3), outline=INK, width=3)
    if L.get('long') and not sit:
        d.line([(x, by + 12 * s), (x, bot)], fill=mix(robe, (0, 0, 0), .2), width=max(2, int(4 * s)))
    # đầu
    d.rectangle([x - 12 * s, neck - 14 * s, x + 12 * s, neck + 6 * s], fill=L['skin'])
    if L.get('longface'):
        ol(d, 'ellipse', [hc[0] - hr * .9, hc[1] - hr, hc[0] + hr * .9, hc[1] + hr * 1.1], L['skin'])
    else:
        ol(d, 'ellipse', [hc[0] - hr, hc[1] - hr, hc[0] + hr, hc[1] + hr], L['skin'])
    hair_draw(d, L['hair'], hc[0], hc[1], hr, s)
    face(d, hc[0], hc[1], hr, s, c.get('expr', 'thuong'), mouth, blink, look=c.get('look', 0))
    if L.get('ria'):
        my = hc[1] + .36 * hr
        d.arc([hc[0] - 24 * s, my - 6 * s, hc[0] - 2 * s, my + 10 * s], 200, 340, fill=INK, width=max(3, int(4 * s)))
        d.arc([hc[0] + 2 * s, my - 6 * s, hc[0] + 24 * s, my + 10 * s], 200, 340, fill=INK, width=max(3, int(4 * s)))
    if L.get('beard'):
        d.polygon([(hc[0] - 18 * s, hc[1] + .62 * hr), (hc[0] + 18 * s, hc[1] + .62 * hr), (hc[0] + 4 * s, hc[1] + hr + 40 * s), (hc[0] - 2 * s, hc[1] + hr + 46 * s)],
                  fill=(244, 244, 240), outline=INK)
    # tay trước
    ef = (sh_f[0] + 26 * s * flip, sh_y + 86 * s)
    hf = (sh_f[0] + 20 * s * flip, sh_y + 170 * s)
    pk = c.get('prop')
    wav = math.sin(t * 3) * 8 * s
    if arm == 'giay':
        ef = (sh_f[0] + 70 * s * flip, sh_y + 20 * s); hf = (sh_f[0] + 120 * s * flip, sh_y - 40 * s + wav)
        pk = pk or 'giay'
    elif arm == 'than':
        ef = (sh_f[0] + 66 * s * flip, sh_y + 30 * s); hf = (sh_f[0] + 110 * s * flip, sh_y - 34 * s + wav)
        pk = pk or 'than'
    elif arm == 'gio':
        ef = (sh_f[0] + 40 * s * flip, sh_y - 50 * s); hf = (sh_f[0] + 64 * s * flip, sh_y - 130 * s + wav)
    elif arm == 'chi':
        ef = (sh_f[0] + 72 * s * flip, sh_y + 16 * s); hf = (sh_f[0] + 148 * s * flip, sh_y - 6 * s + wav * .4)
    elif arm == 'cam':
        ef = (sh_f[0] + 58 * s * flip, sh_y + 70 * s); hf = (sh_f[0] + 96 * s * flip, sh_y + 50 * s)
    elif arm == 'chao':
        ef = (x + 30 * s * flip, sh_y + 80 * s); hf = (x + 8 * s * flip, sh_y + 108 * s)
    limb(d, sh_f, ef, 30 * s, robe); limb(d, ef, hf, 28 * s, robe)
    if pk and pk not in ('giao',):
        prop_draw(d, pk, (hf[0] + 14 * s * flip, hf[1] - 4 * s), s * float(c.get('ps', 1.0)), t)
    hand(d, hf, s, (60, 50, 44) if c.get('ink') else L['skin'])
    if c.get('ganh'):
        y0 = sh_y - 6 * s
        d.line([(x - 150 * s, y0 + 10 * s), (x + 150 * s, y0 - 10 * s)], fill=INK, width=int(14 * s))
        d.line([(x - 150 * s, y0 + 10 * s), (x + 150 * s, y0 - 10 * s)], fill=(150, 110, 60), width=int(8 * s))
        for sx, yy in ((-1, y0 + 10 * s), (1, y0 - 10 * s)):
            bx = x + sx * 140 * s
            d.line([(bx, yy), (bx - 26 * s, yy + 120 * s)], fill=INK, width=3)
            d.line([(bx, yy), (bx + 26 * s, yy + 120 * s)], fill=INK, width=3)
            d.chord([bx - 44 * s, yy + 96 * s, bx + 44 * s, yy + 180 * s], 0, 180, fill=(170, 110, 50), outline=INK, width=4)
            d.chord([bx - 40 * s, yy + 104 * s, bx + 40 * s, yy + 128 * s], 180, 360, fill=(222, 178, 70), outline=INK, width=2)
    if pk == 'giao':
        prop_draw(d, 'giao', hf, s, t)
    if bow:
        lay = lay.rotate(-24 * flip, center=(x, yf), resample=Image.BICUBIC)
        im.paste(lay, (0, 0), lay)
    nm = c.get('name')
    if nm:
        top = hc[1] - hr - (30 * s if L['hair'] in ('mu', 'bui', 'mu_vang') else 14 * s)
        if bow:
            top += 60 * s
        NAMES.append((nm, hc[0] if not bow else hc[0] + 70 * s * flip, top, max(0.62, min(1.0, s))))
    return (hc[0], hc[1])


NAMES = []


# =================================================================== THẺ / BẢNG
def card_draw(im, cd, t):
    if not cd:
        return
    d = ImageDraw.Draw(im)
    k = min(1.0, t / 0.25)
    typ = cd.get('type', 'banner')
    if typ == 'banner':
        txt = cd['text']
        f = font(cd.get('fs', 34), 'ExtraBold')
        tw = d.textlength(txt, font=f)
        y = cd.get('y', 566)
        pw = tw + 60
        d.rounded_rectangle([540 - pw / 2, y, 540 + pw / 2, y + f.size + 26], radius=12, fill=(250, 248, 242), outline=INK, width=4)
        d.text((540 - tw / 2, y + 9), txt, font=f, fill=INK)
    elif typ == 'paper':
        lines = cd.get('lines', [])
        title = cd.get('title', '')
        fs = cd.get('fs', 40)
        f = font(fs, 'ExtraBold'); ft = font(int(fs * .8), 'ExtraBold')
        wmax = max([d.textlength(l, font=f) for l in lines] + [d.textlength(title, font=ft), 300])
        pw = wmax + 90
        ph = (ft.size + 22 if title else 0) + len(lines) * (fs + 18) + 50
        y0 = cd.get('y', 600)
        x0 = 540 - pw / 2
        d.rectangle([x0 + 8, y0 + 10, x0 + pw + 8, y0 + ph + 10], fill=(40, 28, 18))
        d.rectangle([x0, y0, x0 + pw, y0 + ph], fill=(246, 236, 206), outline=INK, width=5)
        y = y0 + 26
        if title:
            tw = d.textlength(title, font=ft)
            d.text((540 - tw / 2, y), title, font=ft, fill=(170, 40, 30))
            y += ft.size + 22
        for i, l in enumerate(lines):
            if t < 0.25 + i * cd.get('stagger', 0.0):
                break
            col = (170, 40, 30) if l.startswith('!') else INK
            l2 = l.lstrip('!')
            tw = d.textlength(l2, font=f)
            d.text((540 - tw / 2, y), l2, font=f, fill=col)
            y += fs + 18
    elif typ == 'table':
        cols = cd['cols']; rows = cd['rows']
        fs = cd.get('fs', 32)
        f = font(fs, 'ExtraBold'); fh = font(int(fs * .78), 'ExtraBold'); ft = font(int(fs * .9), 'ExtraBold')
        cw = cd.get('cw') or [170] * len(cols)
        pw = sum(cw) + 40
        title = cd.get('title', '')
        y0 = cd.get('y', 600)
        rh = fs + 26
        ph = (ft.size + 24 if title else 0) + rh * (len(rows) + 1) + 40
        x0 = 540 - pw / 2
        d.rectangle([x0 + 8, y0 + 10, x0 + pw + 8, y0 + ph + 10], fill=(40, 28, 18))
        d.rectangle([x0, y0, x0 + pw, y0 + ph], fill=(246, 236, 206), outline=INK, width=5)
        y = y0 + 20
        if title:
            tw = d.textlength(title, font=ft)
            d.text((540 - tw / 2, y), title, font=ft, fill=(170, 40, 30))
            y += ft.size + 24
        xs = [x0 + 20]
        for w_ in cw:
            xs.append(xs[-1] + w_)
        for j, cname in enumerate(cols):
            tw = d.textlength(cname, font=fh)
            d.text(((xs[j] + xs[j + 1]) / 2 - tw / 2, y + 6), cname, font=fh, fill=(90, 70, 50))
        y += rh
        d.line([(x0 + 20, y - 6), (x0 + pw - 20, y - 6)], fill=INK, width=3)
        hl = cd.get('hl')
        for i, r in enumerate(rows):
            for j, v in enumerate(r):
                tw = d.textlength(str(v), font=f)
                col = (170, 40, 30) if (hl is not None and i == hl and j > 0) else INK
                d.text(((xs[j] + xs[j + 1]) / 2 - tw / 2, y + 4), str(v), font=f, fill=col)
            if hl is not None and i == hl and t > 0.6:
                d.ellipse([x0 + 10, y - 10, x0 + pw - 10, y + rh - 4], outline=(190, 40, 30), width=5)
            y += rh
    elif typ == 'choice':
        a, b = cd['a'], cd['b']
        f = font(cd.get('fs', 38), 'ExtraBold')
        y = cd.get('y', 600)
        for i, (txt, cx) in enumerate(((a, 290), (b, 790))):
            tw = d.textlength(txt, font=f)
            bw = max(tw + 50, 380)
            col = (250, 246, 232) if i == 0 else (246, 236, 206)
            d.rounded_rectangle([cx - bw / 2, y, cx + bw / 2, y + 96], radius=16, fill=col, outline=INK, width=5)
            d.text((cx - tw / 2, y + 48 - f.size / 2 - 4), txt, font=f, fill=INK)
        fo = font(46, 'Black')
        d.ellipse([500, y + 8, 580, y + 88], fill=(170, 40, 30), outline=INK, width=4)
        tw = d.textlength('?', font=fo)
        d.text((540 - tw / 2, y + 16), '?', font=fo, fill=(255, 255, 255))
    elif typ == 'map':
        y0 = cd.get('y', 580)
        d.rectangle([150, y0, 930, y0 + 420], fill=(236, 224, 188), outline=INK, width=5)
        d.line([(180, y0 + 300), (420, y0 + 240), (700, y0 + 280), (900, y0 + 210)], fill=(60, 110, 150), width=10)
        d.line([(200, y0 + 120), (520, y0 + 160), (880, y0 + 110)], fill=(60, 110, 150), width=8)
        f = font(30, 'ExtraBold')
        for (px, py, nm, col) in cd.get('pts', []):
            d.ellipse([px - 14, y0 + py - 14, px + 14, y0 + py + 14], fill=tuple(col), outline=INK, width=3)
            tw = d.textlength(nm, font=f)
            d.text((px - tw / 2, y0 + py + 20), nm, font=f, fill=INK)
        if cd.get('title'):
            ft = font(30, 'ExtraBold')
            tw = d.textlength(cd['title'], font=ft)
            d.text((540 - tw / 2, y0 + 18), cd['title'], font=ft, fill=(170, 40, 30))


def baskets(d, items):
    """items: [[x, w, nhãn, đầy 0..1]] – thúng/đấu đặt trên sàn."""
    f = font(30, 'ExtraBold')
    for x, w, lab, full in items:
        y1 = FOOT - 4
        h = w * .78
        dong = 'ĐỒNG' in str(lab).upper()
        body = (196, 120, 52) if dong else (150, 92, 40)
        d.polygon([(x - w / 2, y1 - h), (x + w / 2, y1 - h), (x + w / 2 - 14, y1), (x - w / 2 + 14, y1)], fill=body, outline=INK, width=5)
        if dong:
            d.polygon([(x - w / 2 + 20, y1 - h + 10), (x - w / 2 + 44, y1 - h + 10), (x - w / 2 + 50, y1 - 10), (x - w / 2 + 30, y1 - 10)], fill=(240, 190, 120))
            d.rectangle([x - w / 2 - 6, y1 - h - 4, x + w / 2 + 6, y1 - h + 8], fill=(150, 86, 30), outline=INK, width=3)
        else:
            for k in range(1, 4):
                yy = y1 - h + k * h / 4
                d.line([(x - w / 2 + 6, yy), (x + w / 2 - 6, yy)], fill=(110, 66, 30), width=3)
        d.chord([x - w / 2 + 8, y1 - h - 26 * full, x + w / 2 - 8, y1 - h + 18], 180, 360, fill=(222, 178, 70), outline=INK, width=3)
        if lab:
            tw = d.textlength(lab, font=f)
            d.text((x - tw / 2, y1 + 14), lab, font=f, fill=(246, 236, 210), stroke_width=3, stroke_fill=INK)


# =================================================================== CHỮ CỐ ĐỊNH
def header(spec):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rectangle([0, 256, W, 404], fill=(232, 230, 226, 255))
    d.rectangle([0, 404, W, 411], fill=(30, 26, 22, 255))
    f = font(66, 'ExtraBold')
    t = spec.get('series', 'THIÊN MỆNH ĐẠI VIỆT')
    tw = d.textlength(t, font=f)
    d.text((540 - tw / 2, 270), t, font=f, fill=(20, 18, 16))
    f2 = font(31, 'ExtraBold')
    ep = spec.get('ep_label', '')
    tw = d.textlength(ep, font=f2)
    d.rounded_rectangle([246, 350, 834, 393], radius=10, fill=(18, 16, 14))
    d.text((540 - tw / 2, 354), ep, font=f2, fill=(246, 242, 232))
    f3 = font(25, 'ExtraBold')
    tg = spec.get('tag_label', 'TRUYỆN HƯ CẤU – BỐI CẢNH CÓ THẬT')
    tw = d.textlength(tg, font=f3)
    d.rounded_rectangle([540 - tw / 2 - 44, 414, 540 + tw / 2 + 44, 451], radius=9, fill=(236, 232, 224), outline=(60, 54, 46), width=3)
    d.text((540 - tw / 2, 418), tg, font=f3, fill=(40, 34, 28))
    return lay


def label_box(text, big=False, ep=None):
    lay = Image.new('RGBA', (W, 440 if ep else 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if big:
        f = font(58 if ep else 74, 'ExtraBold')
        lim = 940 if ep else 820
        words = text.split()
        lines, cur = [], []
        for w_ in words:
            if cur and d.textlength(' '.join(cur + [w_]), font=f) > lim:
                lines.append(' '.join(cur)); cur = [w_]
            else:
                cur.append(w_)
        lines.append(' '.join(cur))
        # 06/12 chu chot: bia (khung dau) ghi TO chu "TAP N" de nguoi xem biet tap may
        top = 0
        if ep:
            fe = font(118, 'ExtraBold')
            top = 128
        lh = 72 if ep else 88
        bh = len(lines) * lh + 46 + top
        d.rounded_rectangle([46, 20, W - 46, 20 + bh], radius=16, fill=(244, 242, 236, 255), outline=(22, 20, 18, 255), width=6)
        if ep:
            tw = d.textlength(ep, font=fe)
            d.text((540 - tw / 2, 28), ep, font=fe, fill=(178, 34, 28))
        for i, l in enumerate(lines):
            tw = d.textlength(l, font=f)
            d.text((540 - tw / 2, 40 + top + i * lh), l, font=f, fill=(20, 18, 16))
        return lay, 466
    long = len(text) > 16
    f = font(36 if long else 46, 'ExtraBold')
    tw = d.textlength(text, font=f)
    pw = tw + (56 if long else 64)
    ph = f.size + (24 if long else 28)
    d.rounded_rectangle([540 - pw / 2, 10, 540 + pw / 2, 10 + ph], radius=12, fill=(250, 248, 242, 255), outline=(22, 20, 18, 255), width=5)
    d.text((540 - tw / 2, 10 + (ph - f.size) / 2 - 5), text, font=f, fill=(20, 18, 16))
    return lay, 460


class Sub:
    def __init__(self):
        self.cache = {}

    def render(self, text):
        if text in self.cache:
            return self.cache[text]
        f = font(60, 'Bold')
        tmp = ImageDraw.Draw(Image.new('RGB', (4, 4)))
        words = text.split()
        lines, cur = [], []
        for w_ in words:
            if cur and tmp.textlength(' '.join(cur + [w_]), font=f) > 880:
                lines.append(' '.join(cur)); cur = [w_]
            else:
                cur.append(w_)
        if cur:
            lines.append(' '.join(cur))
        if len(lines) == 2 and len(lines[1].split()) == 1 and len(lines[0].split()) > 3:
            a = lines[0].split(); lines = [' '.join(a[:-1]), a[-1] + ' ' + lines[1]]
        lh = 66
        hh = len(lines) * lh + 30
        lay = Image.new('RGBA', (W, hh), (0, 0, 0, 0))
        sh = Image.new('L', (W, hh), 0)
        d = ImageDraw.Draw(lay); ds = ImageDraw.Draw(sh)
        for i, l in enumerate(lines):
            tw = d.textlength(l, font=f)
            x = 540 - tw / 2; y = 8 + i * lh
            ds.text((x + 3, y + 6), l, font=f, fill=200, stroke_width=7, stroke_fill=200)
            d.text((x, y), l, font=f, fill=(250, 246, 236), stroke_width=6, stroke_fill=(24, 18, 12))
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        out = Image.new('RGBA', (W, hh), (0, 0, 0, 0))
        out.paste(Image.new('RGBA', (W, hh), (0, 0, 0, 170)), (0, 0), sh)
        out = Image.alpha_composite(out, lay)
        y = 1530 - hh + 8
        self.cache[text] = (out, y)
        return out, y


def split_chunks(sent):
    """Tách phụ đề theo dấu phẩy/hai chấm, mỗi cụm ≤ ~2 dòng."""
    parts = re.split(r'(?<=[,:;])\s+', sent.strip())
    out = []
    for p in parts:
        if out and (len(p.split()) <= 2 or len(out[-1].split()) <= 2):
            out[-1] = out[-1] + ' ' + p
        else:
            out.append(p)
    res = []
    for p in out:
        ws = p.split()
        while len(ws) > 14:
            res.append(' '.join(ws[:9])); ws = ws[9:]
        res.append(' '.join(ws))
    return res


# =================================================================== ÂM THANH
def fetch(url, path):
    if not str(url).startswith('http'):
        cand = url if os.path.exists(url) else os.path.join(os.path.dirname(HERE), url)
        return cand
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    for k in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r, open(path, 'wb') as f:
                f.write(r.read())
            return path
        except Exception as e:
            if k == 2:
                raise
    return path


def decode(path, sr=44100):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-af',
                          'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,'
                          'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.06,areverse',
                          '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def timeline(spec, dry):
    n = len(spec['sents'])
    urls = spec.get('voice_urls') or []
    groups = spec.get('voice_groups')   # mỗi câu có thể nhiều file (W87 tách)
    voices, durs = [], []
    for i in range(n):
        files = []
        if not dry:
            if groups:
                files = [urls[j] for j in groups[i]]
            elif i < len(urls) and urls[i]:
                files = [urls[i]]
        if not files:
            syl = len(re.findall(r'\w+', spec['sents'][i]))
            durs.append(max(1.4, syl / 4.1)); voices.append(None)
            continue
        segs = []
        for k, u in enumerate(files):
            a = decode(fetch(u, os.path.join(WORK, f'v{i:02d}_{k}.mp3')))
            segs.append(a)
            if k < len(files) - 1:
                segs.append(np.zeros(int(0.22 * 44100), np.float32))
        a = np.concatenate(segs)
        voices.append(a); durs.append(len(a) / 44100)
    pauses = list(spec.get('pauses') or [])
    starts, t = [], 0.55
    for i in range(n):
        starts.append(t)
        p = float(pauses[i]) if i < len(pauses) else 0.4
        t += durs[i] + max(0.18, min(p, 1.4))
    end_at = t + 0.35
    total = end_at + 2.9
    return starts, durs, voices, end_at, total


PENTA = [293.66, 329.63, 392.0, 440.0, 493.88, 587.33, 659.25, 783.99]


def pluck(f, dur, sr, bright=0.5):
    n = int(dur * sr)
    tt = np.arange(n) / sr
    env = np.exp(-tt * (3.2 + f / 400)) * np.minimum(1, tt / 0.004)
    tone = np.sin(2 * np.pi * f * tt) + bright * 0.5 * np.sin(4 * np.pi * f * tt) + 0.18 * np.sin(6 * np.pi * f * tt)
    vib = np.sin(2 * np.pi * f * tt + 0.004 * np.sin(2 * np.pi * 5.5 * tt) * f / 50)
    return ((0.7 * tone + 0.3 * vib) * env).astype(np.float32)


def build_audio(spec, starts, durs, voices, end_at, total, path, sr=44100):
    N = int(total * sr) + sr
    voice = np.zeros(N, np.float32); act = np.zeros(N, np.float32)
    for st, dd, a in zip(starts, durs, voices):
        i0 = int(st * sr)
        if a is not None:
            seg = a[: N - i0]; voice[i0:i0 + len(seg)] += seg
        act[i0:i0 + int(dd * sr)] = 1.0
    t = np.arange(N) / sr
    rng = np.random.default_rng(21)
    moods = spec.get('mood') or []
    n = len(starts)

    def mood_at(sec):
        k = 0
        for i in range(n):
            if sec >= starts[i]:
                k = i
        return moods[k] if k < len(moods) else 'lang'
    # trầm nền (đàn bầu/drone)
    drone = 0.5 * np.sin(2 * np.pi * 73.42 * t) + 0.3 * np.sin(2 * np.pi * 110.0 * t + 1) + 0.15 * np.sin(2 * np.pi * 146.83 * t + 2)
    drone *= (0.7 + 0.3 * np.sin(2 * np.pi * 0.05 * t))
    music = 0.09 * drone.astype(np.float32)
    # đàn tranh rải ngũ cung
    tn, k = 0.8, 0
    while tn < end_at + 1.5:
        m = mood_at(tn)
        gap = {'cang': 0.42, 'mo': 0.6, 'ket': 0.75, 'buon': 0.95}.get(m, 0.8)
        f = PENTA[int(rng.integers(0, 6 if m != 'buon' else 4))] * (0.5 if m in ('buon', 'cang') else 1)
        p = pluck(f, 2.4, sr)
        i0 = int(tn * sr); L = min(len(p), N - i0)
        music[i0:i0 + L] += 0.15 * p[:L]
        if k % 4 == 3:
            p2 = pluck(f * 1.5, 2.0, sr, 0.3); L2 = min(len(p2), N - i0 - int(0.12 * sr))
            if L2 > 0:
                music[i0 + int(.12 * sr): i0 + int(.12 * sr) + L2] += 0.08 * p2[:L2]
        tn += gap * (1 + 0.25 * rng.random()); k += 1
    # trống khi căng
    tn = 0.5
    while tn < end_at:
        if mood_at(tn) == 'cang':
            L = int(0.5 * sr); tt = np.arange(L) / sr
            dr = (np.sin(2 * np.pi * (60 + 40 * np.exp(-tt * 20)) * tt) * np.exp(-tt * 7)).astype(np.float32)
            i0 = int(tn * sr); L = min(L, N - i0)
            music[i0:i0 + L] += 0.35 * dr[:L]
        tn += 1.2
    # tiếng mở đầu
    L = int(1.6 * sr); tt = np.arange(L) / sr
    gong = (np.sin(2 * np.pi * 98 * tt) * 0.6 + np.sin(2 * np.pi * 196.5 * tt) * 0.3) * np.exp(-tt * 2.2)
    music[:L] += 0.45 * gong.astype(np.float32)
    kern = np.ones(int(0.3 * sr), np.float32) / int(0.3 * sr)
    sm = np.convolve(act, kern, mode='same')
    duck = 1.0 - 0.62 * np.clip(sm, 0, 1)
    fade = np.clip((total - t) / 1.8, 0, 1)
    mixv = (voice * 1.0 + music * duck) * fade
    peak = float(np.max(np.abs(mixv))) or 1.0
    mixv = (mixv / peak * 0.9)[: int(total * sr)]
    st = np.stack([mixv, mixv], 1)
    pcm = (np.clip(st, -1, 1) * 32767).astype('<i2').tobytes()
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm)


# =================================================================== DỰNG
def load_spec():
    s = os.environ.get('SPEC_JSON', '')
    if not s:
        sys.exit('thieu SPEC_JSON')
    if os.path.exists(s):
        s = open(s, encoding='utf-8').read()
    spec = json.loads(s)
    if isinstance(spec, str):
        spec = json.loads(spec)
    n = len(spec['sents'])
    shots = spec.get('shots') or []
    last = {'bg': 'nguc', 'cast': []}
    full = []
    for i in range(n):
        sh = shots[i] if i < len(shots) and shots[i] else {'same': True}
        if sh.get('same'):
            sh = dict(last, label=None, card=sh.get('card', last.get('card') if sh.get('keep_card') else None))
        full.append(sh); last = sh
    spec['shots'] = full
    return spec


def make_vignette():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = ((xx - 540) / 760) ** 2 + ((yy - 980) / 1150) ** 2
    m = np.clip(1.12 - 0.62 * v, 0.38, 1.0)
    m *= np.where(yy > FLOOR + 120, 1 - 0.35 * np.clip((yy - FLOOR - 120) / 420, 0, 1), 1)
    arr = np.clip(m * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(np.stack([arr] * 3, -1))


def framing(sh, chunk_k, focus):
    """Khung máy cho cụm phụ đề thứ chunk_k: (zoom, cx, cy)."""
    cams = sh.get('cam')
    if cams:
        c = cams[min(chunk_k, len(cams) - 1)]
        return float(c[0]), float(c[1]), float(c[2])
    fx, fy = focus
    if sh.get('card'):
        cyc = [(1.0, 540, 960), (1.05, fx, 1010), (1.03, (fx + 540) / 2, 990)]
    else:
        cyc = [(1.0, 540, 960), (1.16, fx, fy + 120), (1.07, (fx + 540) / 2, 990)]
    z, cx, cy = cyc[chunk_k % 3]
    return z, cx, cy


def apply_cam(img, z, cx, cy):
    if z <= 1.001:
        return img
    cw, ch = W / z, H / z
    cx = min(max(cx, cw / 2), W - cw / 2); cy = min(max(cy, ch / 2), H - ch / 2)
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    return img.resize((W, H), Image.BILINEAR, box=box)


def main():
    dry = os.environ.get('DRY') == '1'
    os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    spec = load_spec()
    sents, shots = spec['sents'], spec['shots']
    n = len(sents)
    starts, durs, voices, end_at, total = timeline(spec, dry)
    print(json.dumps({'sentences': n, 'duration': round(total, 2)}, ensure_ascii=False), flush=True)
    if os.environ.get('TL_OUT'):
        json.dump(dict(starts=starts, durs=durs, beat_start=starts, end_at=end_at, total=total, fps=30), open(os.environ['TL_OUT'], 'w'))
        return
    if any(str(sh.get('bg', '')).startswith('3d:') for sh in shots) and not dry:
        render_bg3d(spec, shots, starts, end_at)
    chunks = []
    for i, s in enumerate(sents):
        cs = split_chunks(s)
        wts = [max(4, len(c)) for c in cs]
        tot = float(sum(wts)); acc = 0.0; lst = []
        for c, wv in zip(cs, wts):
            lst.append((starts[i] + durs[i] * acc / tot, c)); acc += wv
        chunks.append(lst)
    # cảnh: đoạn câu liên tiếp có cùng label-mở
    scene_start = []
    cur = 0.0
    for i in range(n):
        if i == 0 or shots[i].get('label') or shots[i].get('new_scene'):
            cur = starts[i] - (0 if i == 0 else 0.1)
        scene_start.append(cur)
    head = header(spec)
    vig = make_vignette()
    sub = Sub()
    hook = spec.get('hook_box')
    hook_ep = spec.get('hook_ep')
    if hook_ep is None and spec.get('ep_label', '').upper().startswith('TẬP'):
        hook_ep = spec['ep_label'].split('·')[0].strip()   # 'TẬP 10 · LÊ VĂN THỊNH' -> 'TẬP 10'
    hook_lay = label_box(hook, big=True, ep=hook_ep or None) if hook else None
    hook_until = n
    for i in range(1, n):
        if shots[i].get('label'):
            hook_until = i; break
    labels = {i: label_box(shots[i]['label']) for i in range(n) if shots[i].get('label')}
    rain_rng = np.random.default_rng(1)
    rain = [(rain_rng.uniform(0, W), rain_rng.uniform(0, H), rain_rng.uniform(30, 70)) for _ in range(130)]

    def sent_at(tt):
        i = 0
        for k in range(n):
            if tt >= starts[k] - (0 if k == 0 else 0.08):
                i = k
        return i

    def chunk_at(i, tt):
        k = 0
        for j, (st, _) in enumerate(chunks[i]):
            if tt >= st - 0.05:
                k = j
        return k

    def scene_img(i, tt):
        sh = shots[i]
        bgn = sh.get('bg', 'nguc')
        is3d = bgn.startswith('3d:')
        if is3d:
            bgt, slide = bg3d_at(shots, starts, end_at, i, tt)
            im = get_bg3d(bgt, bgn)
            base3d = im.copy()
        else:
            im = get_bg(bgn).copy()
        if sh.get('night') and not is3d:
            im = Image.blend(im, Image.new('RGB', (W, H), (20, 22, 36)), 0.45)
        lt = tt - starts[i] + 0.3
        d = ImageDraw.Draw(im)
        if sh.get('mat'):
            d.polygon([(150, FOOT + 4), (930, FOOT + 4), (980, FOOT + 70), (100, FOOT + 70)], fill=(196, 164, 96), outline=INK)
            for k in range(1, 14):
                xx = 150 + k * 56
                d.line([(xx, FOOT + 6), (xx + 4 * (k - 7), FOOT + 68)], fill=(160, 126, 66), width=3)
        if sh.get('baskets'):
            baskets(d, sh['baskets'])
        if sh.get('board'):
            notice_board(d, *sh['board'])
        talking = (starts[i] <= tt <= starts[i] + durs[i])
        focus = (540, 1000)
        NAMES.clear()
        for c in sh.get('cast', []):
            if is3d:
                c = dict(c, x=c.get('x', 540) + slide)
            hc = draw_char(im, c, lt + (hash(c.get('id')) % 7) * .3, talking and c.get('talk', False))
            if c.get('focus') or focus == (540, 1000):
                focus = hc
        if is3d and bg3d_night(bgn):  # người 2D tối theo nền đêm 3D
            diff = ImageChops.difference(im, base3d).convert('L').point(lambda v: 255 if v > 6 else 0)
            im = Image.composite(Image.blend(im, Image.new('RGB', (W, H), (24, 30, 58)), 0.3), im, diff)
        if sh.get('lantern'):
            lx, ly = sh['lantern']
            glow = Image.new('L', (W, H), 0)
            ImageDraw.Draw(glow).ellipse([lx - 260, ly - 220, lx + 260, ly + 300], fill=int(90 + 10 * math.sin(tt * 9)))
            glow = glow.filter(ImageFilter.GaussianBlur(70))
            im = Image.composite(Image.new('RGB', (W, H), (255, 170, 80)), im, glow)
        if sh.get('fire'):
            # 06/12: lửa cháy (chỉ là hình, nhấp nháy) – [[x, y_đáy, cỡ], ...]
            glow = Image.new('L', (W, H), 0)
            gd = ImageDraw.Draw(glow)
            for (fx, fy, fs) in sh['fire']:
                gd.ellipse([fx - 300 * fs, fy - 420 * fs, fx + 300 * fs, fy + 120 * fs], fill=int(120 + 25 * math.sin(tt * 13 + fx)))
            glow = glow.filter(ImageFilter.GaussianBlur(80))
            im = Image.composite(Image.new('RGB', (W, H), (255, 120, 40)), im, glow)
            fd = ImageDraw.Draw(im)
            for (fx, fy, fs) in sh['fire']:
                for k2, (col, sc) in enumerate([((214, 60, 24), 1.0), ((246, 140, 36), .7), ((255, 222, 110), .42)]):
                    pts = []
                    for a in range(9):
                        u = a / 8
                        wob = math.sin(tt * 11 + a * 1.7 + fx * .01 + k2) * 18 * fs
                        hh = (230 + 70 * math.sin(tt * 7 + a * 2.3 + fx)) * fs * sc * (1 - abs(u - .5) * 1.6)
                        pts.append((fx + (u - .5) * 220 * fs * sc + wob, fy - max(hh, 20 * fs)))
                    pts += [(fx + 110 * fs * sc, fy), (fx - 110 * fs * sc, fy)]
                    fd.polygon(pts, fill=col)
                for k3 in range(4):
                    sy = (fy - 300 * fs - ((tt * 90 + k3 * 70) % 280) * fs)
                    r = (30 + k3 * 12) * fs
                    fd.ellipse([fx - r + 20 * math.sin(tt + k3), sy - r, fx + r + 20 * math.sin(tt + k3), sy + r], fill=(70, 64, 62))
        if sh.get('fg_bars'):
            b = sh['fg_bars']
            lay = bars_layer(b[0], b[1], bgn.endswith('dem'))
            im.paste(lay, (0, 0), lay)
        dn = ImageDraw.Draw(im)
        for (nm, nx, ny, ns) in NAMES:
            name_board(dn, nm, nx, ny, ns)
        if sh.get('rain'):
            d = ImageDraw.Draw(im)
            for (x, y, L) in rain:
                yy = (y + tt * 1400) % (H + 100) - 100
                xx = (x - tt * 260) % W
                d.line([(xx, yy), (xx - 10, yy + L)], fill=(200, 208, 220), width=2)
        if bgn.endswith('dem'):
            im = Image.blend(im, Image.new('RGB', (W, H), (26, 26, 34)), 0.14)

        elif bgn == 'nguc_sang':
            im = Image.blend(im, Image.new('RGB', (W, H), (255, 236, 200)), 0.08)
        return im, focus

    def shot_frame(i, tt):
        sh = shots[i]
        im, focus = scene_img(i, tt)
        k = chunk_at(i, tt)
        z1, cx1, cy1 = framing(sh, k, focus)
        if k > 0:
            z0, cx0, cy0 = framing(sh, k - 1, focus)
            e = min(1.0, (tt - chunks[i][k][0]) / 0.35)
            e = e * e * (3 - 2 * e)
            z, cx, cy = z0 + (z1 - z0) * e, cx0 + (cx1 - cx0) * e, cy0 + (cy1 - cy0) * e
        else:
            z, cx, cy = z1, cx1, cy1
        # đẩy máy rất chậm
        z *= 1.0 + 0.012 * min(3.0, max(0.0, tt - starts[i]))
        im = apply_cam(im, z, cx, cy)
        im = ImageChops.multiply(im, vig)
        if sh.get('card') and not sh.get('card_in_scene'):
            ct = tt - starts[i] - float(sh['card'].get('delay', 0))
            if ct >= 0:
                card_draw(im, sh['card'], ct)
        return im

    def frame(tt):
        if tt >= end_at:
            base = shot_frame(n - 1, end_at - 0.01)
            a = min(1.0, (tt - end_at) / 0.5)
            im = Image.blend(base, Image.new('RGB', (W, H), (36, 16, 12)), 0.9 * a)
            hd = head.copy(); hd.putalpha(hd.getchannel('A').point(lambda v: int(v * (1 - 0.82 * a))))
            im.paste(hd, (0, 0), hd)
            d = ImageDraw.Draw(im)
            if a > 0.3:
                nx = spec.get('end_next', '')
                if nx:
                    f = font(46, 'ExtraBold'); tw = d.textlength(nx, font=f)
                    d.text((540 - tw / 2, 1010), nx, font=f, fill=(246, 242, 232))
                fo = spec.get('end_follow', 'THEO DÕI CHIẾN SỬ KÝ')
                f = font(38, 'ExtraBold'); tw = d.textlength(fo, font=f)
                d.rounded_rectangle([540 - tw / 2 - 46, 1094, 540 + tw / 2 + 46, 1162], radius=34, fill=(250, 208, 20))
                d.text((540 - tw / 2, 1106), fo, font=f, fill=(24, 18, 10))
                note = spec.get('end_note', 'Hoạt hình minh hoạ, giản lược')
                f = font(27, 'Medium'); tw = d.textlength(note, font=f)
                d.text((540 - tw / 2, 1188), note, font=f, fill=(206, 196, 180))
            return im
        i = sent_at(tt)
        im = shot_frame(i, tt)
        # chuyển cảnh: hoà 0.3 s khi đổi câu có cảnh khác
        if i > 0:
            dt = tt - (starts[i] - 0.08)
            if 0 <= dt < 0.3 and shots[i] is not shots[i - 1]:
                prev = shot_frame(i - 1, tt)
                im = Image.blend(prev, im, dt / 0.3)
                if shots[i].get('label'):
                    im = Image.blend(im, Image.new('RGB', (W, H), (246, 236, 214)), 0.35 * (1 - abs(dt / 0.15 - 1)))
        im.paste(head, (0, 0), head)
        d = ImageDraw.Draw(im)
        if hook_lay and i < hook_until:
            lay, y = hook_lay
            im.paste(lay, (0, y), lay)
        else:
            # nhãn cảnh 2,6 s đầu
            for j in range(i, -1, -1):
                if j in labels:
                    if tt - starts[j] < 2.6:
                        lay, y = labels[j]
                        a = min(1.0, (tt - starts[j] + 0.1) / 0.2, (2.6 - (tt - starts[j])) / 0.3)
                        if a < 1:
                            lay = lay.copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * max(0, a))))
                        im.paste(lay, (0, y), lay)
                    break
        if tt >= starts[i] - 0.08:
            k = chunk_at(i, tt)
            lay, y = sub.render(chunks[i][k][1])
            im.paste(lay, (0, y), lay)
        return im

    at = os.environ.get('FRAMES_AT')
    if os.environ.get('SHEET') == '1':
        pts = []
        for i in range(n):
            for (st, _) in chunks[i]:
                pts.append(st + 0.45)
        pts.append(end_at + 1.2)
        th = []
        for p in pts:
            th.append(frame(min(p, total - 0.05)).resize((216, 384)))
        cols = 10
        rows = (len(th) + cols - 1) // cols
        sheet = Image.new('RGB', (216 * cols, 384 * rows), (0, 0, 0))
        for k, q in enumerate(th):
            sheet.paste(q, ((k % cols) * 216, (k // cols) * 384))
        sheet.save(os.path.join(OUT, 'sheet.jpg'), quality=80)
        print('sheet', len(th))
        if dry:
            return
    if at:
        for p in [float(x) for x in at.split(',')]:
            frame(min(p, total - 0.05)).save(os.path.join(OUT, f'at_{p:g}.png'))
        if dry:
            return
    if dry:
        return
    wav = os.path.join(WORK, 'mix.wav')
    build_audio(spec, starts, durs, voices, end_at, total, wav)
    nfr = int(total * FPS)
    dst = os.path.join(OUT, 'out.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', os.environ.get('X264_PRESET', 'veryfast'),
           '-crf', os.environ.get('CRF', '21'), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', dst]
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
    print(json.dumps({'ok': True, 'duration': round(total, 2), 'file': dst}))


if __name__ == '__main__':
    main()
